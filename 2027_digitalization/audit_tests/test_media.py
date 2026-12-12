from base64 import b64encode
from io import BytesIO
from pathlib import Path
import sys
import unittest

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from audit_openapi import AssetStore, diff_counts, inspect_table_differences, inventory


class MediaAuditTests(unittest.TestCase):
    def test_table_comparison_rejects_changed_values_and_spans(self):
        first = "<table><tr><td colspan='2'>A B</td></tr></table>"
        browser = "<table><tbody><tr><td colspan='2'>AB</td></tr></tbody></table>"
        changed = browser.replace("colspan='2'", "colspan='1'")
        assets = AssetStore()
        left, right, wrong = [inventory([html], assets).table_cells for html in (first, browser, changed)]
        self.assertEqual(diff_counts(left, right), {"matched": 1, "api_only": 0, "viewer_only": 0})
        self.assertEqual(diff_counts(left, wrong)["viewer_only"], 1)

    def test_real_image_and_label_matching_not_just_img_count(self):
        raw = BytesIO()
        Image.new("RGB", (3, 2), "white").save(raw, "PNG")
        img = '<img src="data:image/png;base64,' + b64encode(raw.getvalue()).decode("ascii") + '">'
        figure = "<p>\uadf8\ub9bc 4.3-1 Caption</p>"
        equation = "<p>" + img + "(4.3-2)</p>"
        assets = AssetStore()
        left = inventory(["<p>" + img + "</p>" + figure, equation], assets)
        right = inventory(["<p>" + img + "</p>", figure, equation], assets)
        self.assertEqual(diff_counts(left.pictures, right.pictures)["matched"], 2)
        self.assertEqual(diff_counts(left.figure_images, right.figure_images)["matched"], 1)
        self.assertEqual(left.equation_labels["4.3-2"], 1)
        bad = inventory(['<p><img src="data:image/png;base64,AAAA"></p>'], assets)
        self.assertEqual(bad.picture_status["invalid_or_unsupported_image"], 1)
        self.assertEqual(bad.pictures.total(), 0)

    def test_detects_a_browser_normalized_table_recovery(self):
        before = "<table></table><tr><td>A</td></tr>"
        after = "<table><tbody><tr><td>A</td></tr></tbody></table>"
        repairs = inspect_table_differences([{"sort": 8}], [before], [after])
        self.assertEqual(repairs[0]["sort"], 8)
        self.assertEqual(repairs[0]["simple_html_parse"]["cells"], [0])
        self.assertEqual(repairs[0]["html5_parse"]["cells"], [1])


if __name__ == "__main__":
    unittest.main()
