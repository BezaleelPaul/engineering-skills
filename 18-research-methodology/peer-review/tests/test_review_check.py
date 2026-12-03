"""Tests for review_check.py: structure, recommendation and tone flags."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "review_check.py"
spec = importlib.util.spec_from_file_location("review_check", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

GOOD = """
# Summary
The paper proposes a cache-coherent accelerator and evaluates it on three
benchmarks. The contribution is plausible but the evaluation needs work.

# Strengths
The design is described clearly and Section 3 gives enough detail to reproduce
the pipeline. Figure 2 is a useful comparison.

# Weaknesses
The baseline in Section 4 is not tuned, which likely inflates the speedup.
Line 210 should report variance across runs.

# Recommendation
Major revision.
"""


class ReviewTests(unittest.TestCase):
    def test_valid_review(self):
        r = mod.audit(GOOD)
        self.assertEqual(r["errors"], 0)
        self.assertEqual(r["recommendation"], "major revision")
        self.assertGreater(r["locations"], 0)

    def test_missing_summary_is_error(self):
        text = GOOD.replace("# Summary", "# Overview")
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "summary" and f["level"] == "error"
                            for f in r["findings"]))

    def test_missing_recommendation_is_error(self):
        text = GOOD.split("# Recommendation")[0]
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "recommendation" for f in r["findings"]))

    def test_unrecognised_recommendation(self):
        text = GOOD.replace("Major revision.", "Looks fine to me.")
        r = mod.audit(text)
        self.assertTrue(any("no recognised recommendation" in f["message"]
                            for f in r["findings"]))

    def test_missing_locations_warns(self):
        text = GOOD.replace("Section 3", "the paper").replace("Figure 2", "a figure")
        text = text.replace("Section 4", "the paper").replace("Line 210", "a line")
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "evidence" for f in r["findings"]))

    def test_absolute_language_warns(self):
        text = GOOD + "\nThe authors are wrong about everything.\n"
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "tone" for f in r["findings"]))

    def test_short_section_warns(self):
        text = GOOD.replace(
            "The design is described clearly and Section 3 gives enough detail to reproduce\n"
            "the pipeline. Figure 2 is a useful comparison.", "Good.")
        r = mod.audit(text)
        self.assertTrue(any(f["where"] == "strengths" for f in r["findings"]))

    def test_empty_review_rejected(self):
        with self.assertRaises(mod.ReviewError):
            mod.audit("   ")


if __name__ == "__main__":
    unittest.main()
