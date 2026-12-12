"""Resumable import of the official KDS/KCS catalogue and its revision history."""

import argparse
from collections import Counter
from contextlib import ExitStack
from datetime import datetime, timezone
from itertools import zip_longest
import json
from pathlib import Path
import sys
import time

import requests

from inventory import get_history, list_books, stored_revision
from kcsc import capture, chrome, http_session
from sync import (
    HERE, atomic_write, build_revision, json_text, load_config, plan_derived_outputs, plan_document,
    stage_revision_media, verified_archive,
)


def read_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def inventory_paths(output):
    return output / "_inventory" / "books.json", output / "_inventory" / "tracking.json"


def load_tracking(work, output):
    _, published = inventory_paths(output)
    base = read_json(published, {"schema": 1, "history": {}, "blocked": {}, "discovery_errors": {}})
    local = read_json(work / "tracking.json", {})
    for field in ("history", "blocked", "discovery_errors", "capture_errors"):
        base.setdefault(field, {}).update(local.get(field, {}))
    if base.get("schema") != 1:
        raise ValueError("Unknown bulk tracking schema")
    return base


def discovery_queue(books, state, refresh_shard=None):
    history = state["history"]
    failures = state["discovery_errors"]
    stale = {code for code, book in books.items() if history.get(code, {}).get("listing") != book}
    if refresh_shard is not None:
        stale.update(code for code in books if int(code[3:]) % 28 == refresh_shard)
    candidates = sorted(stale, key=lambda code: (failures.get(code, 0), code not in history, code))
    by_kind = ([code for code in candidates if code.startswith(kind)] for kind in ("KDS", "KCS"))
    return [code for pair in zip_longest(*by_kind) for code in pair if code is not None]


def revision_queue(books, state, output, mode, retry_blocked=False):
    candidates = []
    for code, record in state["history"].items():
        if code not in books:
            # Keep old coverage even if a code disappears from the live listing.
            continue
        book = output / code[:3] / code
        published = read_json(book / "index.json", {}).get("revisions", [])
        existing = {entry["key"] for entry in published}
        for revision in map(stored_revision, record["revisions"]):
            current = revision.source_id == books[code]["source_id"]
            if mode == "latest" and not current:
                continue
            if revision.key in existing or (f"{code}/{revision.key}" in state["blocked"] and not retry_blocked):
                continue
            candidates.append((revision, current))
    return sorted(candidates, key=lambda pair: (not pair[1], -pair[0].revision_date.toordinal(), pair[0].code))


def raw_capture(driver, revision, location):
    path = location / "source.json"
    cached = read_json(path, {})
    if cached.get("source") == revision.metadata() and cached.get("blocks"):
        return cached["blocks"]
    blocks = capture(driver, revision)
    atomic_write(path, json_text({"source": revision.metadata(), "blocks": blocks}))
    return blocks


def save_if_changed(path, text):
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        atomic_write(path, text)


def build_batch(session_stack, queue, state, rules, work, output, limit, pause):
    grouped = {}
    failures = []
    driver = None
    for revision, _ in queue[:limit]:
        code = revision.code.replace(" ", "")
        directory = output / code[:3] / code
        location = work / code / revision.key
        job = f"{code}/{revision.key}"
        try:
            if code not in grouped:
                known = [stored_revision(entry) for entry in state["history"][code]["revisions"]]
                published = verified_archive(directory, known, allow_missing_metadata=True)
                grouped[code] = (directory, published, {})
            _, published, built = grouped[code]
            prior = [*published, *[result[0] for _, _, result in built.values()]]
            previous = max((e for e in prior if e["key"] < revision.key), key=lambda e: e["key"], default=None)
            location.mkdir(parents=True, exist_ok=True)
            if driver is None:
                driver = session_stack.enter_context(chrome())
            print(f"Capture {code} {revision.key}", flush=True)
            raw = raw_capture(driver, revision, location)
            rule = rules.get((revision.code, revision.source_id, revision.revision_date), {})
            result = build_revision(revision, previous, rule, location, raw, archive_media=True)
            built[revision.key] = (revision, location, result)
            state["blocked"].pop(job, None)
            state["capture_errors"].pop(job, None)
        except ValueError as exc:
            state["blocked"][job] = "review_required"
            failures.append({"revision": job, "reason": str(exc)})
        except Exception as exc:
            # A network/driver failure must not be treated as a reviewed structural exception.
            prior_failures = state.setdefault("capture_errors", {})
            prior_failures[job] = prior_failures.get(job, 0) + 1
            failures.append({"revision": job, "reason": type(exc).__name__})
        finally:
            atomic_write(work / "tracking.json", json_text(state))
            time.sleep(pause)
    changes, pending = {}, []
    for directory, _, built in grouped.values():
        if not built:
            continue
        changes.update(plan_document(directory, [r for r, _, _ in built.values()],
                                     lambda rev, prev: built[rev.key][2], allow_missing_metadata=True))
        for revision, location, (entry, _) in built.values():
            stage_revision_media(changes, entry, location, output)
            pending.append((revision, directory, location))
    counters = plan_derived_outputs(changes, pending, output)
    return changes, failures, counters


def run(args):
    work, output = args.work.resolve(), args.output.resolve()
    if work == output or work.is_relative_to(output) or output.is_relative_to(work):
        raise ValueError("Work files and published files must be in separate directories")
    if min(args.discover_limit, args.capture_limit) < 0 or args.pause < 0.3:
        raise ValueError("Batch limits must be nonnegative and pause must be at least 0.3 seconds")
    state = load_tracking(work, output)
    _, rules = load_config(args.reviewed_rules)
    with ExitStack() as stack:
        session = stack.enter_context(http_session())
        books = list_books(session)
        local_catalogue = {"schema": 1, "source": "KCSC OpenAPI CodeList", "books": list(books.values())}
        atomic_write(work / "books.json", json_text(local_catalogue))
        if args.write_catalogue or args.write:
            path, _ = inventory_paths(output)
            save_if_changed(path, json_text(local_catalogue))
        discovery_failures = []
        shard = datetime.now(timezone.utc).date().toordinal() % 28 if args.reconcile else None
        discover = discovery_queue(books, state, shard)
        for code in discover[:args.discover_limit]:
            try:
                state["history"][code] = get_history(session, books[code])
                state["discovery_errors"].pop(code, None)
            except requests.RequestException as exc:
                state["discovery_errors"][code] = state["discovery_errors"].get(code, 0) + 1
                discovery_failures.append({"code": code, "reason": type(exc).__name__})
            except (KeyError, TypeError, ValueError) as exc:
                state["discovery_errors"][code] = state["discovery_errors"].get(code, 0) + 1
                discovery_failures.append({"code": code, "reason": str(exc)[:200]})
            finally:
                atomic_write(work / "tracking.json", json_text(state))
                time.sleep(args.pause)
        queue = revision_queue(books, state, output, args.mode, args.retry_blocked)
        errors = state.get("capture_errors", {})
        queue.sort(key=lambda pair: errors.get(f"{pair[0].code.replace(' ', '')}/{pair[0].key}", 0))
        changes, failures, counters = build_batch(stack, queue, state, rules, work, output,
                                                   args.capture_limit, args.pause)
    if args.write:
        for path, content in sorted(changes.items(), key=lambda item: item[0].name == "index.json"):
            atomic_write(path, content)
        _, tracking = inventory_paths(output)
        save_if_changed(tracking, json_text(state))
    remaining = revision_queue(books, state, output, "all")
    coverage = {
        "listed": dict(Counter(code[:3] for code in books)),
        "up_to_date_history": sum(record["listing"] == books.get(code)
                                  for code, record in state["history"].items()),
        "history_revisions_discovered": sum(len(record["revisions"]) for record in state["history"].values()),
        "dates_requiring_source_review": sum(len(record["ambiguous"]) for record in state["history"].values()),
        "history_checks_remaining": len(discovery_queue(books, state)),
        "ready_revisions": len(remaining), "blocked_revisions": len(state["blocked"]),
        "removed_from_live_listing": sorted(set(state["history"]) - set(books)),
        "files_planned": len(changes), "files_written": len(changes) if args.write else 0,
        "discovery_failures": discovery_failures, "capture_failures": failures, "derived": counters,
    }
    atomic_write(work / "coverage.json", json_text(coverage))
    print(json_text(coverage), end="")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, default=HERE / ".work" / "bulk")
    parser.add_argument("--output", type=Path, default=HERE / "data")
    parser.add_argument("--reviewed-rules", type=Path, default=HERE / "pilot.json")
    parser.add_argument("--discover-limit", type=int, default=36)
    parser.add_argument("--capture-limit", type=int, default=12)
    parser.add_argument("--pause", type=float, default=0.65)
    parser.add_argument("--mode", choices=("all", "latest"), default="all")
    parser.add_argument("--retry-blocked", action="store_true")
    parser.add_argument("--reconcile", action="store_true", help="Recheck a rotating shard of histories")
    parser.add_argument("--write-catalogue", action="store_true", help="Write only the official book listing")
    parser.add_argument("--write", action="store_true", help="Write validated revision artifacts to the local archive")
    args = parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        print(f"Bulk archive stopped: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
