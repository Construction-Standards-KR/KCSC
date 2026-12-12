from datetime import date
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kcsc import Revision, parse_revisions, verify_viewer
from normalize import as_markdown, parse_blocks, prepare
from sync import atomic_write, build_revision, load_config, plan_document, sha


CODE = "KDS 31 30 10"


def item(day, source_id):
    return {"rvsn_ymd": day, "kcsc_cd": CODE, "doc_info_seq": source_id,
            "doc_nm": "Test", "aplcn_bgng_ymd": day}


def block(depth, text, title=False, block_id=None, tag="p", markers=()):
    return {"id": block_id, "part": 1, "depth": str(depth), "title": str(title).lower(),
            "html": f"<{tag}>{text}</{tag}>", "tag": tag, "markers": markers}


class RevisionTest(unittest.TestCase):
    def test_revision_discovery_filters_baseline_and_keeps_every_new_release(self):
        payload = {"result": {"docInfo": [
            item("2026-03-01", 4), item("2021-02-19", 2),
            item("2016-01-01", 1), item("2026-02-23", 3),
        ]}}
        revisions = parse_revisions(CODE, payload, date(2021, 2, 19))
        self.assertEqual([r.source_id for r in revisions], [2, 3, 4])

    def test_same_day_distinct_ids_cannot_be_selected_safely(self):
        payload = {"result": {"docInfo": [item("2026-02-23", 3), item("2026-02-23", 4)]}}
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            parse_revisions(CODE, payload, date(2021, 2, 19))

    def test_active_date_and_source_id_must_match(self):
        revision = Revision(CODE, 4051, date(2021, 2, 19), "Test")
        verify_viewer(revision, revision.url, [["2021-02-19", None]])
        with self.assertRaisesRegex(ValueError, "wrong or missing"):
            verify_viewer(revision, revision.url, [["2026-02-23", None]])
        with self.assertRaisesRegex(ValueError, "source ID mismatch"):
            verify_viewer(revision, revision.url, [["2021-02-19", "5901"]])
        with self.assertRaisesRegex(ValueError, "requested revision"):
            verify_viewer(revision, revision.url.replace("www.kcsc.re.kr", "example.com"), [["2021-02-19", None]])


class NormalizationTest(unittest.TestCase):
    def setUp(self):
        self.revision = Revision(CODE, 4051, date(2021, 2, 19), "Test")
        self.heading = "1.1\uc124\uce58"
        self.repaired = "1.1 \uc124\uce58"
        self.raw = [block(1, "1. General", True), block(2, self.heading, True, "a"),
                    block(3, "(1) Content with a separate body.")]
        self.rules = {"reason": "Verified fixture", "repairs": [
            {"before": self.heading, "after": self.repaired, "depth": 2, "block_id": "a"},
        ], "required_codes": ["KDS313010_0101_01"]}

    def test_repairs_are_scoped_and_required_ruleunit_is_emitted(self):
        config = Path(__file__).resolve().parents[1] / "pilot.json"
        _, rules = load_config(config)
        self.assertIn((CODE, 4051, date(2021, 2, 19)), rules)
        self.assertNotIn((CODE, 4051, date(2026, 2, 23)), rules)
        with TemporaryDirectory() as tmp:
            work = Path(tmp)
            entry, markdown = build_revision(self.revision, None, self.rules, work, self.raw)
            self.assertIn("### " + self.repaired, markdown)
            self.assertIn("(1) Content with a separate body.", markdown)
            self.assertEqual(entry["ruleunit_count"], 1)
            self.assertIn(self.heading, (work / "source.json").read_text(encoding="utf-8"))
            self.assertIn("reviewed_repair", (work / "audit.json").read_text(encoding="utf-8"))

    def test_unreviewed_heading_and_anchor_count_block(self):
        with self.assertRaisesRegex(ValueError, "unreviewed"):
            prepare(parse_blocks(self.raw), {}, [])
        with self.assertRaisesRegex(ValueError, "matched 2"):
            prepare(parse_blocks(self.raw + [self.raw[1]]), self.rules, [])

    def test_unflagged_sibling_is_not_downgraded_to_content(self):
        raw = [block(1, "3. General", True), block(3, "3.10.4.3 \uc9c0\uc9c0\ub825", True),
               block(3, "3.10.4.4.\uc804\ub3c4", False, "sibling")]
        audit = []
        with self.assertRaisesRegex(ValueError, "unreviewed"):
            prepare(parse_blocks(raw), {}, audit)
        self.assertEqual(audit[0]["kind"], "possible_unflagged_sibling")

    def test_section_citation_is_not_a_missing_title(self):
        raw = [block(1, "4. General", True), block(3, "4.7.1.5 \uc81c\ubaa9", True),
               block(3, "4.7.1.6\uc758 \uaddc\uc815\uc744 \ub530\ub978\ub2e4")]
        audit = []
        self.assertEqual(len(prepare(parse_blocks(raw), {}, audit)), 3)
        self.assertEqual(audit, [])

    def test_explicit_appendices_have_independent_codes(self):
        raw = [
            block(1, "1. \uc77c\ubc18\uc0ac\ud56d", True),
            block(2, "(1) Main body."),
        ]
        for letter in "AB":
            raw += [
                block(1, f"\ubd80\ub85d {letter}. \ubd80\ub85d \uc81c\ubaa9", True),
                block(2, "1. \ubc94\uc704", True),
                block(3, "(1) Appendix body " + letter),
            ]
        rules = {"required_codes": ["KDS313010_AA01_01", "KDS313010_AB01_01"]}
        with TemporaryDirectory() as tmp:
            entry, markdown = build_revision(self.revision, None, rules, Path(tmp), raw)
        self.assertEqual(entry["ruleunit_count"], 3)
        self.assertIn("## \ubd80\ub85d A.", markdown)
        self.assertIn("## \ubd80\ub85d B.", markdown)

    def test_markup_escapes_pseudo_lists_and_preserves_tables(self):
        blocks = parse_blocks([
            block(1, "1. General", True),
            block(2, "Caption <img src='https://example.com/a' alt='Symbol &amp; label'>"),
            block(2, "Content", markers=('"\\2460"',)),
            block(2, '<tr><td colspan="2" onclick="bad()">A&amp;B<script>alert(1)</script></td></tr>', tag="table"),
        ])
        md = as_markdown(self.revision, blocks, "hash")
        self.assertIn("\u2460 Content", md)
        self.assertIn("Symbol &amp; label", md)
        self.assertIn('<td colspan="2">A&amp;B</td>', md)
        self.assertNotIn("onclick", md)
        self.assertNotIn("alert(1)", md)
        self.assertNotIn("https://example.com/a", md)


class ArchiveTest(unittest.TestCase):
    def test_first_publish_followup_and_no_change(self):
        r1 = Revision(CODE, 1, date(2021, 2, 19), "Test")
        r2 = Revision(CODE, 2, date(2026, 2, 23), "Test")
        r3 = Revision(CODE, 3, date(2026, 3, 1), "Test")
        seen = []

        def build(revision, previous):
            seen.append((revision.key, previous["key"] if previous else None))
            markdown = revision.key + "\n"
            return revision.metadata() | {"key": revision.key, "markdown_sha256": sha(markdown)}, markdown

        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "KDS313010"
            changes = plan_document(folder, [r1], build)
            self.assertFalse(folder.exists())
            for path, text in changes.items():
                atomic_write(path, text)
            changes = plan_document(folder, [r1, r2, r3], build)
            self.assertEqual(len(changes), 4)
            self.assertEqual(seen, [(r1.key, None), (r2.key, r1.key), (r3.key, r2.key)])
            for path, text in changes.items():
                atomic_write(path, text)
            self.assertEqual(plan_document(folder, [r1, r2, r3], build), {})
            self.assertEqual((folder / "latest.md").read_text(), r3.key + "\n")
            self.assertEqual((folder / "revisions" / f"{r1.key}.md").read_text(), r1.key + "\n")
            with self.assertRaisesRegex(ValueError, "missing from current"):
                plan_document(folder, [r2, r3], build)
            atomic_write(folder / "latest.md", "tampered")
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                plan_document(folder, [r1, r2, r3], build)


if __name__ == "__main__":
    unittest.main()
