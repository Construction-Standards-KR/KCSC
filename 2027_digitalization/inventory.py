"""Official KDS/KCS listing and published revision discovery."""

from collections import defaultdict
from datetime import date
import os
from pathlib import Path
import re

from dotenv import dotenv_values
import requests

from kcsc import API, Revision, parse_date, parse_revisions, standard_code


CODE_LIST_URL = "https://kcsc.re.kr/OpenApi/CodeList"
HERE = Path(__file__).resolve().parent


def api_key():
    key = os.environ.get("KCSC_API_KEY") or dotenv_values(HERE.parent / ".env", interpolate=False).get("kcsc_api_key")
    if not key:
        raise ValueError("Set the KCSC_API_KEY environment variable or kcsc_api_key in the project .env")
    return key


def parse_books(payload):
    if not isinstance(payload, list):
        raise ValueError("CodeList did not return a document list")
    books = {}
    for row in payload:
        if not isinstance(row, dict):
            raise ValueError("Unexpected entry in CodeList")
        kind = row.get("codeType")
        if kind not in {"KDS", "KCS"}:
            continue
        short = str(row.get("code", ""))
        if not re.fullmatch(r"[0-9]{6}", short) or kind + short in books:
            raise ValueError("Invalid or duplicate KDS/KCS code in CodeList")
        source_id = int(row["no"])
        if source_id <= 0:
            raise ValueError("Invalid document ID in CodeList")
        books[kind + short] = {
            "code": standard_code(kind + short), "source_id": source_id,
            "name": row.get("name"), "version": row.get("version"), "updated": row.get("updateDate"),
        }
    if not any(code.startswith("KDS") for code in books) or not any(code.startswith("KCS") for code in books):
        raise ValueError("CodeList is missing one or both KDS/KCS collections")
    return dict(sorted(books.items()))


def list_books(session):
    try:
        response = session.get(CODE_LIST_URL, params={"key": api_key()}, timeout=(10, 60), allow_redirects=False)
        if response.status_code != 200:
            raise ValueError(f"CodeList returned HTTP {response.status_code}")
        payload = response.json()
    except requests.RequestException as exc:
        # Do not echo requests' URL, which can contain the authentication key.
        raise ValueError(f"CodeList request failed: {type(exc).__name__}") from None
    return parse_books(payload)


def parse_history(book, payload):
    entries = payload.get("result", {}).get("docInfo") if isinstance(payload, dict) else None
    if not isinstance(entries, list) or not entries:
        raise ValueError(f"No online revision list for {book['code']}")
    by_date = defaultdict(list)
    dates_by_id = defaultdict(set)
    for row in entries:
        day = parse_date(row["rvsn_ymd"]).isoformat()
        source_id = int(row["doc_info_seq"])
        by_date[day].append(row)
        dates_by_id[source_id].add(day)
    if book["source_id"] not in dates_by_id:
        raise ValueError(f"CodeList current ID is missing from the revision index: {book['code']}")
    revisions, ambiguous = [], []
    for day, rows in sorted(by_date.items()):
        ids = sorted({int(row["doc_info_seq"]) for row in rows})
        if len(ids) != 1 or len(dates_by_id[ids[0]]) != 1:
            ambiguous.append({"revision_date": day, "source_ids": ids, "reason": "date_url_is_ambiguous"})
            continue
        revisions.extend(parse_revisions(book["code"], {"result": {"docInfo": rows}}, date.min))
    return {"listing": book, "revisions": [rev.metadata() for rev in revisions], "ambiguous": ambiguous}


def get_history(session, book):
    response = session.get(API, params={"docCode": book["code"]}, timeout=(8, 30))
    response.raise_for_status()
    return parse_history(book, response.json())


def stored_revision(entry):
    effective_date = entry.get("effective_date")
    return Revision(entry["code"], int(entry["source_id"]), parse_date(entry["revision_date"]),
                    entry["name"], parse_date(effective_date) if effective_date else None)
