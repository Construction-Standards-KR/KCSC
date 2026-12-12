import base64
from datetime import date
import io
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from bs4 import BeautifulSoup
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bulk_sync import discovery_queue, revision_queue
from inventory import parse_books, parse_history
from kcsc import Revision
from media_archive import MediaArchive, latest_document, verified_media
from normalize import as_markdown, parse_blocks
from sync import atomic_write, json_text, plan_document, sha, stage_revision_media, verified_archive


def listing(kind, compact, uid):
    return {"codeType": kind, "code": compact, "no": uid, "name": "Sample", "version": "2026"}


def history(code, uid, stamp):
    return {"kcsc_cd": code, "doc_info_seq": uid, "rvsn_ymd": stamp, "doc_nm": "Sample"}


class InventoryTest(unittest.TestCase):
    def setUp(self):
        self.books = parse_books([listing("KDS", "313010", 7), listing("KCS", "112015", 8),
                                  listing("LHCS", "112015", 9)])

    def test_listing_excludes_agency_code_types(self):
        self.assertEqual(list(self.books), ["KCS112015", "KDS313010"])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse_books([listing("KDS", "313010", 7)] * 2)

    def test_ambiguous_dates_do_not_hide_other_revisions(self):
        book = self.books["KDS313010"]
        code = book["code"]
        parsed = parse_history(book, {"result": {"docInfo": [
            history(code, 1, "2016-01-01"), history(code, 2, "2016-01-01"), history(code, 7, "2026-01-01"),
        ]}})
        self.assertEqual([x["source_id"] for x in parsed["revisions"]], [7])
        self.assertEqual(parsed["ambiguous"][0]["source_ids"], [1, 2])

    def test_discovery_requeues_a_changed_listing_and_prioritizes_current(self):
        kds = self.books["KDS313010"]
        kcs = self.books["KCS112015"]
        records = {}
        for code, book in self.books.items():
            records[code] = parse_history(book, {"result": {"docInfo": [
                history(book["code"], book["source_id"]-5, "2016-01-01"),
                history(book["code"], book["source_id"], "2026-01-01"),
            ]}})
        state = {"history": records, "blocked": {}, "discovery_errors": {}}
        self.assertEqual(discovery_queue(self.books, state), [])
        changed = self.books | {"KDS313010": kds | {"source_id": 11}}
        self.assertEqual(discovery_queue(changed, state), ["KDS313010"])
        with TemporaryDirectory() as tmp:
            planned = revision_queue(self.books, state, Path(tmp), "all")
            self.assertEqual([current for _, current in planned], [True, True, False, False])
            state["blocked"][f"KCS112015/{planned[0][0].key}"] = "review_required"
            self.assertEqual(len(revision_queue(self.books, state, Path(tmp), "all")), 3)
        self.assertEqual(kcs["source_id"], 8)


class MediaPublicationTest(unittest.TestCase):
    def test_markdown_relative_paths_resolve_to_same_asset(self):
        raw = io.BytesIO()
        Image.new("RGB", (2, 3)).save(raw, "PNG")
        img = '<img src="data:image/png;base64,' + base64.b64encode(raw.getvalue()).decode("ascii") + '">'
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            output, work = root / "data", root / "work"
            store = MediaArchive(work / "assets")
            block = {"id": "fixture", "part": 1, "depth": "2", "title": "false", "tag": "p",
                     "markers": [], "html": f"<p>{img}</p>"}
            rev = Revision("KDS 31 30 10", 7, date(2026, 1, 1), "Sample")
            markdown = as_markdown(rev, parse_blocks([
                block | {"depth": "1", "title": "true", "html": "<p>1. General</p>"}, block,
            ]), "hash", store)
            fname, = store.files
            entry = rev.metadata() | {"key": rev.key, "markdown_sha256": sha(markdown),
                                      "latest_markdown_sha256": sha(latest_document(markdown)), "media": [fname]}
            folder = output / "KDS" / "KDS313010"
            files = plan_document(folder, [rev], lambda rev, previous: (entry, markdown))
            stage_revision_media(files, entry, work, output)
            for path, data in files.items():
                atomic_write(path, data)
            for path in (folder / "latest.md", folder / "revisions" / f"{rev.key}.md"):
                src = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser").img["src"]
                self.assertEqual(verified_media((path.parent / src).resolve(), fname), raw.getvalue())
            self.assertTrue(verified_archive(folder, [rev]))
            with self.assertRaisesRegex(ValueError, "not an embedded"):
                store.render(BeautifulSoup('<img src="https://example.com/x.png">', "html.parser").img)


if __name__ == "__main__":
    unittest.main()
