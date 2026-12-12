from datetime import date
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from citation_parser import citations
from derived import Source, TargetCatalogue, build_keywords, build_references, build_sources, make_catalogue, revision_identity
from kcsc import Revision
from normalize import md_escape
from ruleunit_lib.code_utils import split_ruleunit_code
from sync import atomic_write, build_revision, plan_derived_outputs, plan_document, verified_archive


SOURCE = Revision("KDS 14 31 10", 5306, date(2024, 5, 3), "Source")
OLD = Revision("KDS 14 31 25", 4001, date(2023, 4, 1), "Other")
NEW = Revision("KDS 14 31 25", 5901, date(2026, 4, 1), "Other")
SOURCE_CODE = "KDS143110_040205_02"
BODY = Source(SOURCE_CODE, "", "", "body", 0)


def make_sources(*suffixes, book="KDS143110"):
    return [Source(book + "_" + suffix, "", "", "body", i) for i, suffix in enumerate(suffixes)]


class CitationTests(unittest.TestCase):
    def test_book_only_is_not_a_citation_but_unparenthesized_foreign_section_is(self):
        for phrase in ("KDS 14 31 25", "KDS 14 31 25(\ucc45\uc790\uba85)\uc5d0 \ub530\ub978\ub2e4.",
                       "<KDS 14 31 25>\uc5d0 \ub530\ub978\ub2e4."):
            self.assertEqual(citations(phrase), [])
        for phrase in ("KDS 14 31 25 4.1~4.3", "KDS 14 31 25(4.1~4.3)",
                       "KDS 14 31 25(\ucc45\uc790\uba85) 4.1~4.3"):
            found, = citations(phrase)
            self.assertEqual((found.first.book, found.last.book), ("KDS143125", "KDS143125"))
        chapter, = citations("KDS 14 31 25(4)")
        self.assertEqual(chapter.first.sections, ("04",))

    def test_viewer_key_preserves_qualified_object_and_section(self):
        table, = citations("\ud45c 4.1-1<key KDS 14 31 25 4.1-1>\uc744 \ub530\ub978\ub2e4.")
        self.assertEqual((table.first.book, table.first.kind, table.first.number),
                         ("KDS143125", "table", "4.1-1"))
        section, = citations("<KCS 11 20 25> (3.2.2)<key KCS 11 20 25 3.2.2>\ub97c \ub530\ub978\ub2e4.")
        self.assertEqual((section.first.book, section.first.sections), ("KCS112025", ("03", "02", "02")))

    def test_units_and_opening_item_markers_are_not_citations(self):
        self.assertFalse(citations("1.6~2.3 mm\ub97c \uc801\uc6a9\ud55c\ub2e4."))
        self.assertFalse(citations("0.53\u223c0.60\uc744 \uc801\uc6a9\ud55c\ub2e4."))
        self.assertFalse(citations("\u2460 \uc5d0\ub108\uc9c0 \uc18c\ube44 \uc800\uac10 \uacc4\ud68d"))
        self.assertFalse(citations("(2) \uacf5\uc0ac\ub294 \uaddc\uc815\uc5d0 \ub530\ub978\ub2e4."))

    def test_korean_locative_is_not_always_a_range(self):
        first, = citations("\ud45c 4.2-3\uc5d0\uc11c \uac12\uc744 \ud655\uc778\ud55c\ub2e4.")
        self.assertEqual(first.first.number, "4.2-3")
        self.assertIsNone(first.last)
        self.assertIsNone(first.parse_issue)
        ranged, = citations("\ud45c 4.2-3\uc5d0\uc11c 4.2-5\uae4c\uc9c0")
        self.assertEqual(ranged.last.number, "4.2-5")

    def test_mixed_list_and_range_and_literal_markdown(self):
        text = "4.1, 4.5, 4.6\ubd80\ud130 4.9\uae4c\uc9c0\uc5d0 \ub530\ub978\ub2e4."
        found = citations(text)
        self.assertEqual([r.first.sections for r in found], [("04", "01"), ("04", "05"), ("04", "06")])
        self.assertEqual(found[2].last.sections, ("04", "09"))
        self.assertEqual(md_escape("4.1~4.5"), "4.1~4.5")


class ResolutionTests(unittest.TestCase):
    def resolve(self, expression, *catalogues):
        mention, = citations(expression)
        return TargetCatalogue(catalogues).resolve(mention, revision_identity(SOURCE), split_ruleunit_code(SOURCE_CODE))

    def test_cross_parent_range_follows_source_order_and_real_sections(self):
        cat = make_catalogue(SOURCE, make_sources("040109", "040111", "040110", "04011001", "040202"))
        targets, error = self.resolve("4.1.9~4.2.2", cat)
        self.assertIsNone(error)
        self.assertEqual([x["code"] for x in targets],
                         ["KDS143110_040109", "KDS143110_040111", "KDS143110_040110", "KDS143110_040202"])

    def test_scopes_item_ranges_to_direct_parent(self):
        cat = make_catalogue(SOURCE, make_sources("040205_02_01", "040205_02_03", "040205_02_03_01",
                                                  "040205_02_05", "040205_03_05"))
        for phrase in ("4.2.5(2)\uc758 \u2460~\u2464", "\uc774 \uacbd\uc6b0 \u2460~\u2464\ub97c \ub530\ub978\ub2e4."):
            targets, error = self.resolve(phrase, cat)
            self.assertIsNone(error)
            self.assertEqual([t["code"][-2:] for t in targets], ["01", "03", "05"])

    def test_scope_requires_appendix_and_unambiguous_label(self):
        cat = make_catalogue(SOURCE, make_sources("0101", "0103", "AA0101", "AA0103",
                                                  "AB0101", "AB0102", "AB0103"))
        targets, error = self.resolve("(\ubd80\ub85d2) 1.1~1.3", cat)
        self.assertIsNone(error)
        self.assertEqual([t["appendix"] for t in targets], ["AB"] * 3)
        self.assertEqual(self.resolve("A.1~A.3", cat), ([], "appendix_not_specified"))
        dup = make_catalogue(SOURCE, make_sources("0401", "0401Z", "0402"))
        self.assertEqual(self.resolve("4.1~4.2", dup), ([], "ambiguous_target"))

    def test_foreign_object_range_uses_target_revision_and_never_current_book(self):
        def table(n):
            return f"<table><caption>\ud45c 4.1-{n} test</caption><tr><td>A</td></tr></table>"
        old = make_catalogue(OLD, [Source(f"KDS143125_04010{n}", "", table(n), "body", n) for n in (1, 3)])
        new = make_catalogue(NEW, [Source("KDS143125_040102", "", table(2), "body", 0)])
        local = make_catalogue(SOURCE, [Source("KDS143110_040102", "", table(1)+table(3), "body", 1)])
        targets, error = self.resolve("KDS 14 31 25 \ud45c 4.1-1~4.1-3", old, new, local)
        self.assertIsNone(error)
        self.assertEqual([t["number"] for t in targets], ["4.1-1", "4.1-3"])
        self.assertEqual({(t["book"], t["revision"]) for t in targets}, {("KDS143125", OLD.key)})
        self.assertEqual(self.resolve("KDS 14 31 25 \ud45c 4.1-1~4.1-3", new, local),
                         ([], "target_revision_not_available"))

    def test_missing_range_end_is_reviewed_not_partially_linked(self):
        cat = make_catalogue(SOURCE, make_sources("0401", "0402"))
        self.assertEqual(self.resolve("4.1~4.3", cat), ([], "target_not_found"))
        self.assertEqual(self.resolve("4.1~\uae30\ud0c0 \uaddc\uc815", cat), ([], "range_end_not_parsed"))

    def test_title_only_keywords_and_duplicate_self_reference_prevention(self):
        row = Source("KDS143110_0401", "4.1 \ud50c\ub79c\uc9c0", "", "heading_only", 0)
        keywords = build_keywords(SOURCE, [row])
        self.assertEqual(keywords["sections"][0]["keywords"], ["\ud50c\ub79c\uc9c0"])
        source = Source("KDS143110_0401", "", "4.1\uc5d0 \ub530\ub978\ub2e4.", "body", 0)
        refs = build_references(SOURCE, [source], TargetCatalogue([make_catalogue(SOURCE, [source])]))
        self.assertFalse(refs["references"])
        self.assertFalse(refs["unresolved"])

    def test_graph_edges_are_deduplicated_but_keep_evidence(self):
        other = Source("KDS143110_0402", "4.2 Heading", "", "heading_only", 1)
        content = "4.2\uc5d0 \ub530\ub978\ub2e4. KDS 14 31 10(4.2)\ub97c \ucc38\uc870\ud55c\ub2e4."
        source = Source("KDS143110_0401", "", content, "body", 0)
        refs = build_references(SOURCE, [source, other], TargetCatalogue([make_catalogue(SOURCE, [source, other])]))
        self.assertEqual(len(refs["edges"]), 1)
        self.assertEqual(len(refs["edges"][0]["evidence"]), 2)

    def test_existing_parent_body_is_not_assigned_again_to_child(self):
        parent = "(1) \ud45c 4.1-1\uc744 \ucc38\uc870\ud55c\ub2e4."
        child = "\u2460 \uc801\uc6a9 \uc870\uac74"
        rows = pd.DataFrame([
            {"Depth 1": "4. Design", "Depth 2": "4.1 Heading", "Depth 3": parent, "code": "KDS143110_0401_01"},
            {"Depth 1": "4. Design", "Depth 2": "4.1 Heading", "Depth 3": parent, "Depth 4": child,
             "code": "KDS143110_0401_01_01"},
        ])
        sources = build_sources(rows, pd.DataFrame(), ["KDS143110_0401"])
        self.assertEqual([row.content for row in sources], [parent, child])

    def test_figure_caption_can_follow_more_than_one_image(self):
        content = '<img src="a"> <img src="b">\n\uadf8\ub9bc 4.5-7 Caption'
        catalogue = make_catalogue(SOURCE, [Source(SOURCE_CODE, "", content, "body", 0)])
        self.assertIn(("figure", "4.5-7"), [(x["kind"], x.get("number")) for x in catalogue["targets"]])


class ArchiveIntegrationTest(unittest.TestCase):
    def test_markdown_and_sidecars_publish_together_and_are_verified(self):
        def block(depth, text, title):
            return {"id": None, "part": 1, "depth": str(depth), "title": str(title).lower(),
                    "html": f"<p>{text}</p>", "tag": "p", "markers": []}

        original = "4.1~4.3\uc5d0 \ub530\ub978\ub2e4."
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            output, changes, pending = root / "published", {}, []
            raws = {
                SOURCE: [block(1, "1. General", True),
                         block(2, "KDS 14 31 25 " + original, False)],
                OLD: [block(1, "4. Design", True),
                      block(2, "4.1 First", True), block(3, "(1) Body first", False),
                      block(2, "4.3 Last", True), block(3, "(1) Body last", False)],
            }
            for revision, raw in raws.items():
                book = revision.code.replace(" ", "")
                folder = output / "KDS" / book
                location = root / f"work-{book}"
                changes.update(plan_document(folder, [revision],
                                             lambda r, p: build_revision(r, p, {}, location, raw)))
                pending.append((revision, folder, location))
            counts = plan_derived_outputs(changes, pending, output)
            self.assertEqual(counts["references"], 2)
            for path, text in changes.items():
                atomic_write(path, text)
            source = output / "KDS" / "KDS143110"
            self.assertIn(original, (source / "latest.md").read_text(encoding="utf-8"))
            mentions = source / "revisions" / f"{SOURCE.key}.references.json"
            edges = json.loads(mentions.read_text(encoding="utf-8"))["edges"]
            self.assertEqual([e["target"]["code"] for e in edges], ["KDS143125_0401", "KDS143125_0403"])
            self.assertTrue(verified_archive(source, [SOURCE]))
            atomic_write(mentions, "{}")
            with self.assertRaisesRegex(ValueError, "references hash mismatch"):
                verified_archive(source, [SOURCE])


if __name__ == "__main__":
    unittest.main()
