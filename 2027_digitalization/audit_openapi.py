"""Compare authenticated KCSC OpenAPI results against the same viewer revision."""

import argparse
from base64 import b64decode
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from unicodedata import normalize

from bs4 import BeautifulSoup
from dotenv import dotenv_values
from PIL import Image
import requests

from kcsc import capture, chrome, get_revisions, http_session, standard_code


HERE = Path(__file__).resolve().parent
OPEN_API = "https://kcsc.re.kr/OpenApi/CodeViewer"
DEFAULT_CODES = ("KDS313010", "KDS314020", "KDS143110", "KCS142001", "KCS112015")
NUMBER = r"(?:[A-Z]\.)?\d+(?:\.\d+)*\s*[-\u2010-\u2015\u2212]\s*\d+[a-z]?"
FIGURE = re.compile(rf"^\uadf8\ub9bc\s*({NUMBER})(?=\s|$|[(:.])", re.IGNORECASE)
EQUATION = re.compile(rf"\(\s*({NUMBER})\s*\)\s*[.;]?\s*$", re.IGNORECASE)
DATA_IMAGE = re.compile(r"data:image/[a-z0-9.+-]+;base64,(.*)", re.I | re.S)
IMAGE_EXT = {"BMP": "bmp", "GIF": "gif", "JPEG": "jpg", "PNG": "png", "TIFF": "tiff", "WEBP": "webp"}
INVISIBLE = re.compile(r"[\s\u200b-\u200f\u202a-\u202e\u2060\ufeff]+")


class AuditError(Exception):
    pass


def load_key():
    key = dotenv_values(HERE.parent / ".env", interpolate=False).get("kcsc_api_key")
    if not key:
        raise AuditError("Missing kcsc_api_key in the project .env")
    return key


def get_openapi(code, key):
    compact = code.replace(" ", "")
    try:
        response = requests.get(
            f"{OPEN_API}/{compact[:3]}/{compact[3:]}",
            params={"key": key}, timeout=(8, 60), allow_redirects=False,
        )
        if response.status_code != 200:
            raise AuditError(f"OpenAPI returned HTTP {response.status_code}")
        payload = response.json()
    except (requests.RequestException, ValueError) as exc:
        # Requests errors can contain the full request URL, including its key.
        raise AuditError(f"OpenAPI request failed: {type(exc).__name__}") from None
    if not isinstance(payload, list) or len(payload) != 1 or not isinstance(payload[0], dict):
        raise AuditError("OpenAPI returned an unexpected or ambiguous document response")
    document = payload[0]
    if document.get("codeType") != compact[:3] or str(document.get("code")) != compact[3:]:
        raise AuditError("OpenAPI did not return the requested document")
    if not isinstance(document.get("list"), list) or not document["list"]:
        raise AuditError("OpenAPI returned no content blocks")
    return document


def norm_text(text):
    return INVISIBLE.sub("", normalize("NFC", text))


def number(text):
    return re.sub(r"[\u2010-\u2015\u2212]", "-", norm_text(text)).upper()


def table_rows(table):
    rows = []
    for tr in table.find_all("tr"):
        if tr.find_parent("table") is not table:
            continue
        cells = []
        for td in tr.find_all(["td", "th"], recursive=False):
            cells.append((td.name, str(td.get("rowspan", 1)), str(td.get("colspan", 1)),
                          norm_text(td.get_text(" ", strip=True))))
        rows.append(cells)
    return rows


def digest(value):
    raw = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return sha256(raw).hexdigest()


class AssetStore:
    def __init__(self, path=None):
        self.path = path
        self.decoded = {}

    def add(self, node):
        src = node.get("src", "")
        data = DATA_IMAGE.fullmatch(src)
        if data is None:
            return ("unverified_reference" if src else "missing_source"), None
        try:
            value = b64decode(re.sub(r"\s+", "", data[1]), validate=True)
            fingerprint = sha256(value).hexdigest()
            if fingerprint not in self.decoded:
                with Image.open(BytesIO(value)) as image:
                    ext = IMAGE_EXT[image.format]
                    image.load()
                    width, height = image.size
                filename = f"{fingerprint}.{ext}"
                if self.path is not None:
                    self.path.mkdir(parents=True, exist_ok=True)
                    self.path.joinpath(filename).write_bytes(value)
                self.decoded[fingerprint] = (filename, width, height)
        except (ValueError, OSError, KeyError, Image.DecompressionBombError):
            return "invalid_or_unsupported_image", None
        return "decoded", fingerprint


@dataclass
class Inventory:
    table_cells: Counter = field(default_factory=Counter)
    pictures: Counter = field(default_factory=Counter)
    picture_status: Counter = field(default_factory=Counter)
    figure_labels: Counter = field(default_factory=Counter)
    equation_labels: Counter = field(default_factory=Counter)
    math: Counter = field(default_factory=Counter)
    equation_images: Counter = field(default_factory=Counter)
    figure_images: Counter = field(default_factory=Counter)

    def summary(self):
        return {
            "tables": self.table_cells.total(),
            "images": self.picture_status.total(),
            "image_status": dict(self.picture_status),
            "unique_decoded_images": len(self.pictures),
            "figure_caption_labels": self.figure_labels.total(),
            "numbered_equation_images": self.equation_labels.total(),
            "explicit_formula_markup": self.math.total(),
        }


def inventory(fragments, assets):
    result = Inventory()
    preceding_image_only = []
    for fragment in fragments:
        dom = BeautifulSoup(fragment, "html.parser")
        for table in dom.find_all("table"):
            result.table_cells[digest(table_rows(table))] += 1
        per_paragraph = {}
        for node in dom.find_all("img"):
            status, fingerprint = assets.add(node)
            result.picture_status[status] += 1
            if fingerprint:
                result.pictures[fingerprint] += 1
                parent = node.find_parent("p")
                if parent is not None:
                    per_paragraph.setdefault(id(parent), []).append(fingerprint)
            if node.get("data-script"):
                result.math[norm_text(node["data-script"])] += 1
        for node in dom.find_all("math"):
            result.math[digest(str(node))] += 1
        for p in dom.find_all(["p", "table"]):
            if p.name == "table":
                preceding_image_only.clear()
                continue
            text = p.get_text(" ", strip=True)
            figure = FIGURE.match(text)
            equation = EQUATION.search(text)
            images = per_paragraph.get(id(p), [])
            outside_table = p.find_parent("table") is None
            if figure:
                caption = number(figure[1])
                result.figure_labels[caption] += 1
                if outside_table:
                    result.figure_images.update((caption, fingerprint) for fingerprint in preceding_image_only)
            if equation and images and not text[:equation.start()].strip():
                reference = number(equation[1])
                result.equation_labels[reference] += 1
                result.equation_images.update((reference, fingerprint) for fingerprint in images)
            if outside_table and not text and images:
                preceding_image_only.extend(images)
            else:
                preceding_image_only.clear()
    return result


def diff_counts(left, right):
    return {"matched": (left & right).total(), "api_only": (left - right).total(),
            "viewer_only": (right - left).total()}


def label_differences(left, right):
    return {"api_only": sorted((left - right).elements()), "viewer_only": sorted((right - left).elements())}


def examples(left, right, assets, name):
    counter = getattr(left, name) & getattr(right, name)
    return [{"label": label, "asset": assets.decoded[fingerprint][0],
             "width": assets.decoded[fingerprint][1], "height": assets.decoded[fingerprint][2]}
            for label, fingerprint in sorted(counter)[:3]]


def html5_fragments(driver, fragments):
    # Template contents are inert. Normalize HTML5 nesting without visiting any asset.
    return driver.execute_script("""
        return arguments[0].map(html => {
            const template = document.createElement("template");
            template.innerHTML = html;
            return template.innerHTML;
        });
    """, fragments)


def inspect_table_differences(api_blocks, fragments, normalized_fragments):
    differences = []

    def measures(html):
        dom = BeautifulSoup(html, "html.parser")
        tables = [table_rows(table) for table in dom.find_all("table")]
        return tables, {
            "rows": [len(table) for table in tables],
            "cells": [sum(len(row) for row in table) for table in tables],
        }

    for entry, raw, fixed in zip(api_blocks, fragments, normalized_fragments, strict=True):
        if "<table" not in raw.lower():
            continue
        before, before_detail = measures(raw)
        after, after_detail = measures(fixed)
        if before != after:
            differences.append({"sort": entry["sort"], "simple_html_parse": before_detail,
                                "html5_parse": after_detail})
    return differences


def compare_book(code, driver, key, session, assets):
    api = get_openapi(code, key)
    revisions = get_revisions(session, code, date.min)
    same_id = [revision for revision in revisions if revision.source_id == api["no"]]
    if len(same_id) != 1:
        raise AuditError("OpenAPI source ID has no matching revision in the KCSC viewer index")
    revision = same_id[0]
    api_blocks = api["list"]
    viewer_blocks = capture(driver, revision)
    api_fragments = [entry.get("contents") or "" for entry in api_blocks]
    normalized = html5_fragments(driver, api_fragments)
    simple = inventory(api_fragments, assets)
    left = inventory(normalized, assets)
    right = inventory((entry["html"] for entry in viewer_blocks), assets)
    attrs = ("table_cells", "pictures", "figure_labels", "equation_labels", "math",
             "figure_images", "equation_images")
    comparison = {name: diff_counts(getattr(left, name), getattr(right, name)) for name in attrs}
    unmatched = any(v["api_only"] or v["viewer_only"] for v in comparison.values())
    not_decoded = any(inv.picture_status.total() != inv.picture_status["decoded"] for inv in (left, right))
    return {
        "code": code, "source_id": revision.source_id, "revision_date": revision.revision_date.isoformat(),
        "source_url": revision.url, "latest_viewer_id": revisions[-1].source_id,
        "api_blocks": len(api_blocks), "viewer_blocks_including_navigation": len(viewer_blocks),
        "api_sort_unique": len({b.get("sort") for b in api_blocks}) == len(api_blocks),
        "api_numbered_group_ids": len({b.get("no") for b in api_blocks}),
        "api_has_title_flag": any("istitle" in b or "isTitle" in b for b in api_blocks),
        "api": left.summary(), "viewer": right.summary(), "comparison": comparison,
        "tables_before_html5_normalization": diff_counts(simple.table_cells, right.table_cells),
        "table_repairs_observed": inspect_table_differences(api_blocks, api_fragments, normalized),
        "figure_caption_differences": label_differences(left.figure_labels, right.figure_labels),
        "equation_label_differences": label_differences(left.equation_labels, right.equation_labels),
        "figure_examples": examples(left, right, assets, "figure_images"),
        "equation_examples": examples(left, right, assets, "equation_images"),
        "media_parity": "different_or_unverified" if unmatched or not_decoded else "matched",
    }


def save_examples(output, results):
    lines = ["# KCSC OpenAPI media examples", "",
             "Each linked asset was read from OpenAPI and matched to the same viewer revision by SHA-256."]
    for book in results:
        if "error" in book:
            continue
        lines.extend(["", f"## {book['code']} ({book['revision_date']})"])
        for key, kind in (("figure_examples", "Figure"), ("equation_examples", "Equation")):
            for example in book[key]:
                label = f"{kind} {example['label']} ({example['width']} x {example['height']})"
                lines.extend(["", label, "", f"![{label}](assets/{example['asset']})"])
    output.joinpath("media_examples.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--code", action="append", help="KDS/KCS code; repeat to compare multiple books")
    parser.add_argument("--output", type=Path, default=HERE / ".work" / "openapi_audit")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    assets = AssetStore(args.output / "assets")
    results = []
    try:
        key = load_key()
        with http_session() as session, chrome() as driver:
            for raw_code in args.code or DEFAULT_CODES:
                code = standard_code(raw_code)
                try:
                    result = compare_book(code, driver, key, session, assets)
                except AuditError as exc:
                    result = {"code": code, "error": str(exc)}
                except Exception as exc:
                    result = {"code": code, "error": type(exc).__name__}
                results.append(result)
                print(json.dumps(result, ensure_ascii=False), flush=True)
    except AuditError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    args.output.joinpath("comparison.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    save_examples(args.output, results)
    return int(any("error" in result or result["media_parity"] != "matched" for result in results))


if __name__ == "__main__":
    sys.exit(main())
