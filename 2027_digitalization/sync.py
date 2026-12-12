"""Revision archive CLI. The default run writes private work files only."""

import argparse
from contextlib import ExitStack
from datetime import date
from functools import partial
from hashlib import sha256
import json
from pathlib import Path
import sys
import time
from uuid import uuid4

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from derived import TargetCatalogue, build_keywords, build_references, build_sources, make_catalogue
from kcsc import capture, chrome, get_revisions, http_session, parse_date, standard_code
from media_archive import MediaArchive, latest_document, verified_media
from normalize import as_markdown, extract_ruleunits, parse_blocks, prepare


DERIVED_FILES = ("catalogue", "keywords", "references")


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def sha(text):
    return sha256(text.encode("utf-8")).hexdigest()


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f".{path.name}.{uuid4().hex}.tmp")
    try:
        if isinstance(content, bytes):
            temp.write_bytes(content)
        else:
            temp.write_text(content, encoding="utf-8", newline="\n")
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def load_config(path):
    config = json.loads(path.read_text(encoding="utf-8"))
    docs = {}
    for entry in config["documents"]:
        code = standard_code(entry["code"])
        if code in docs:
            raise ValueError(f"Repeated document in config: {code}")
        docs[code] = parse_date(entry["from_date"])
    rules = {}
    for entry in config.get("revision_rules", []):
        code = standard_code(entry["code"])
        key = (code, int(entry["source_id"]), parse_date(entry["revision_date"]))
        if code not in docs or key in rules or not entry.get("reason", "").strip():
            raise ValueError(f"Invalid or duplicate revision rule: {key}")
        rules[key] = entry
    if not docs:
        raise ValueError("At least one document must be registered")
    return docs, rules


def verified_archive(directory, revisions, *, allow_missing_metadata=False):
    index_path = directory / "index.json"
    if not index_path.exists():
        if directory.exists() and any(directory.rglob("*.md")):
            raise ValueError(f"Markdown files exist without a revision index: {directory.name}")
        return []
    entries = json.loads(index_path.read_text(encoding="utf-8"))["revisions"]
    available = {revision.key: revision for revision in revisions}
    if not entries or len({entry["key"] for entry in entries}) != len(entries):
        raise ValueError(f"Empty or duplicate archive entries in {directory.name}")
    for entry in entries:
        key = entry["key"]
        if key not in available and not allow_missing_metadata:
            raise ValueError(f"Published revision is missing from current KCSC metadata: {key}")
        stable = available[key].metadata() if key in available else {}
        if any(entry[k] != stable[k] for k in stable):
            raise ValueError(f"Published metadata changed at source for {directory.name} {key}; review before updating")
        path = directory / "revisions" / f"{key}.md"
        if sha(path.read_text(encoding="utf-8")) != entry["markdown_sha256"]:
            raise ValueError(f"Archived Markdown hash mismatch: {path.name}")
        if "derived_sha256" in entry:
            for kind in DERIVED_FILES:
                archive_derived_text(directory / "revisions", entry, kind)
    latest = max(entries, key=lambda e: e["key"])
    latest_hash = latest.get("latest_markdown_sha256", latest["markdown_sha256"])
    if sha((directory / "latest.md").read_text(encoding="utf-8")) != latest_hash:
        raise ValueError(f"Latest Markdown hash mismatch: {directory.name}")
    return entries


def plan_document(directory, revisions, build, *, allow_missing_metadata=False):
    if not revisions:
        raise ValueError("No revision found at or after the configured baseline")
    published = verified_archive(directory, revisions, allow_missing_metadata=allow_missing_metadata)
    old_latest = max(published, key=lambda e: e["key"], default=None)
    entries = {entry["key"]: entry for entry in published}
    changes = {}
    previous = None
    for revision in revisions:
        if revision.key not in entries:
            entry, markdown = build(revision, previous)
            entries[revision.key] = entry
            changes[directory / "revisions" / f"{revision.key}.md"] = markdown
        previous = entries[revision.key]
    if changes:
        ordered = sorted(entries.values(), key=lambda entry: entry["key"])
        latest = ordered[-1]
        if old_latest is None or old_latest["key"] != latest["key"]:
            changes[directory / "latest.md"] = latest_document(changes[directory / "revisions" / f"{latest['key']}.md"])
        changes[directory / "index.json"] = json_text(
            {"schema": 1, "code": latest["code"], "latest_key": latest["key"], "revisions": ordered}
        )
    return changes


def build_revision(revision, previous, rules, work, raw_blocks, *, archive_media=False):
    work.mkdir(parents=True, exist_ok=True)
    raw_text = json_text({"source": revision.metadata(), "blocks": raw_blocks})
    atomic_write(work / "source.json", raw_text)
    audit = []
    try:
        blocks = prepare(parse_blocks(raw_blocks), rules, audit)
        codes = extract_ruleunits(revision, blocks, work, audit, rules.get("required_codes", []))
        if previous:
            old_count = previous["ruleunit_count"]
            if len(codes) * 5 < old_count * 4:
                minimum = rules.get("reviewed_minimum_ruleunits")
                audit.append({"kind": "large_count_drop", "before": old_count, "after": len(codes),
                              "reviewed_minimum_ruleunits": minimum})
                if not isinstance(minimum, int) or minimum <= 0 or len(codes) < minimum:
                    raise ValueError(f"Ruleunit count fell by more than 20%: {old_count} -> {len(codes)}")
        raw_hash = sha(raw_text)
        media = MediaArchive(work / "assets") if archive_media else None
        markdown = as_markdown(revision, blocks, raw_hash, media)
        if len(markdown.encode("utf-8")) > 20_000_000:
            raise ValueError("Markdown exceeds the archive's size limit")
        atomic_write(work / "preview.md", markdown)
        entry = revision.metadata() | {"key": revision.key, "source_sha256": raw_hash,
                                       "markdown_sha256": sha(markdown), "ruleunit_count": len(codes)}
        if media:
            entry.update(media=sorted(media.files), latest_markdown_sha256=sha(latest_document(markdown)))
        return entry, markdown
    except Exception as exc:
        audit.append({"kind": "blocked", "error": str(exc)})
        raise
    finally:
        atomic_write(work / "audit.json", json_text(audit))


def archive_derived_text(revisions, entry, kind):
    path = revisions / f"{entry['key']}.{kind}.json"
    text = path.read_text(encoding="utf-8")
    if sha(text) != entry["derived_sha256"][kind]:
        raise ValueError(f"Archived {kind} hash mismatch: {path.name}")
    return text


def _archived_catalogue(revisions, entry, expected):
    catalogue = json.loads(archive_derived_text(revisions, entry, "catalogue"))
    if catalogue["schema"] != 1 or catalogue["revision"] != expected:
        raise ValueError(f"Archived reference catalogue scope mismatch: {expected['book']} {expected['key']}")
    return catalogue


def catalogue_records(output):
    for index in sorted(output.glob("*/*/index.json")):
        book = index.parent.name
        if index.parent.parent.name not in ("KDS", "KCS") or book[:3] != index.parent.parent.name:
            continue
        data = json.loads(index.read_text(encoding="utf-8"))
        for entry in data["revisions"]:
            key = entry["key"]
            if key != f"{parse_date(entry['revision_date'])}-{int(entry['source_id'])}":
                raise ValueError(f"Invalid archived revision key: {book}")
            if "derived_sha256" not in entry:
                continue
            expected = {
                "book": book, "key": key, "revision_date": entry["revision_date"], "source_id": entry["source_id"]
            }
            yield expected, partial(_archived_catalogue, index.parent / "revisions", entry, expected)


def published_catalogues(output):
    for _, read_catalogue in catalogue_records(output):
        yield read_catalogue()


def plan_derived_outputs(changes, pending, output):
    if not pending:
        return {"sections": 0, "references": 0, "unresolved": 0}
    nodes = {}
    for revision, directory, location in pending:
        sources = build_sources(pd.read_parquet(location / "ruleunits.parquet"),
                                pd.read_parquet(location / "optional_sections.parquet"),
                                json.loads((location / "section_order.json").read_text(encoding="utf-8")))
        book = revision.code.replace(" ", "")
        nodes[(book, revision.key)] = (revision, directory, location, sources, make_catalogue(revision, sources))
    resolver = TargetCatalogue((entry[-1] for entry in nodes.values()), archived=catalogue_records(output))
    indexes = {}
    summary = {"sections": 0, "references": 0, "unresolved": 0}
    for revision, directory, location, sources, catalogue in nodes.values():
        links = build_references(revision, sources, resolver)
        keywords = build_keywords(revision, sources)
        documents = dict(catalogue=catalogue, keywords=keywords, references=links)
        sums = {}
        for kind, content in documents.items():
            text = json_text(content)
            atomic_write(location / f"{kind}.json", text)
            changes[directory / "revisions" / f"{revision.key}.{kind}.json"] = text
            sums[kind] = sha(text)
        index_path = directory / "index.json"
        if index_path not in indexes:
            indexes[index_path] = json.loads(changes[index_path])
        entry = next(row for row in indexes[index_path]["revisions"] if row["key"] == revision.key)
        entry["derived_sha256"] = sums
        summary["sections"] += len(keywords["sections"])
        summary["references"] += len(links["edges"])
        summary["unresolved"] += len(links["unresolved"])
    for path, data in indexes.items():
        changes[path] = json_text(data)
    return summary


def stage_revision_media(changes, entry, location, output):
    for filename in entry.get("media", []):
        target = output / "assets" / filename
        if target.exists():
            verified_media(target, filename)
        elif target not in changes:
            changes[target] = verified_media(location / "assets" / filename, filename)


def sync(args):
    docs, rules = load_config(args.config)
    if args.code:
        selected = {standard_code(code) for code in args.code}
        if selected - docs.keys():
            raise ValueError(f"Document not registered: {sorted(selected - docs.keys())}")
        docs = {code: baseline for code, baseline in docs.items() if code in selected}
    if args.write and args.as_of is not None:
        raise ValueError("A historical cutoff is only available in preview mode")
    work = args.work.resolve()
    output = args.output.resolve()
    if work == output or work.is_relative_to(output) or output.is_relative_to(work):
        raise ValueError("Work files and published files must use separate directories")
    changes = {}
    problems = []
    all_revisions = []
    pending = []
    with ExitStack() as stack:
        session = stack.enter_context(http_session())
        driver = None

        def build(revision, previous, directory):
            nonlocal driver
            location = work / revision.code.replace(" ", "") / revision.key
            location.mkdir(parents=True, exist_ok=True)
            print(f"Capture {revision.code} {revision.key}", flush=True)
            try:
                if driver is None:
                    driver = stack.enter_context(chrome())
                raw = capture(driver, revision)
            except Exception as exc:
                atomic_write(location / "audit.json", json_text([{"kind": "capture_failure", "error": str(exc)}]))
                raise
            finally:
                time.sleep(1)
            rule = rules.get((revision.code, revision.source_id, revision.revision_date), {})
            result = build_revision(revision, previous, rule, location, raw)
            pending.append((revision, directory, location))
            return result

        for code, baseline in docs.items():
            try:
                revisions = get_revisions(session, code, baseline)
                chosen = [rev for rev in revisions if args.as_of is None or rev.revision_date <= args.as_of]
                compact = code.replace(" ", "")
                # A cutoff preview has no effect on the published cursor.
                book = (work / "historical_preview" if args.as_of else output) / compact[:3] / compact
                changes.update(plan_document(book, chosen, lambda revision, previous: build(revision, previous, book)))
                all_revisions.extend(rev.metadata() for rev in chosen)
            except Exception as exc:
                problems.append({"code": code, "error": str(exc)})
                print(f"Blocked: {code}: {exc}", file=sys.stderr, flush=True)
            finally:
                time.sleep(0.5)
    derived = {}
    if pending and not problems:
        try:
            derived = plan_derived_outputs(changes, pending, output)
        except Exception as exc:
            problems.append({"stage": "derived", "error": str(exc)})
            print(f"Blocked: reference or keyword generation: {exc}", file=sys.stderr, flush=True)
    if not problems and args.write:
        for path, content in sorted(changes.items(), key=lambda item: item[0].name == "index.json"):
            atomic_write(path, content)
    report = {"mode": "write" if args.write else "preview", "revisions_checked": len(all_revisions),
              "files_planned": len(changes), "files_written": len(changes) if args.write and not problems else 0,
              "derived": derived, "blocked": problems}
    atomic_write(work / "last_run.json", json_text(report))
    print(json_text(report), end="")
    return int(bool(problems))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=HERE / "pilot.json")
    parser.add_argument("--code", action="append", help="Limit to one registered code (repeatable)")
    parser.add_argument("--as-of", type=parse_date, help="Preview only through this ISO revision date")
    parser.add_argument("--work", type=Path, default=HERE / ".work")
    parser.add_argument("--output", type=Path, default=HERE / "data")
    parser.add_argument("--write", action="store_true", help="Publish validated files locally; does not run Git")
    return sync(parser.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
