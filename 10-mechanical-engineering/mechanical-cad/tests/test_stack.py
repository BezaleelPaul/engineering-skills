"""Tests for stack.py: worst case, RSS and verdicts."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "stack.py"
spec = importlib.util.spec_from_file_location("stack", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class StackTests(unittest.TestCase):
    def test_nominal_sum(self):
        r = mod.analyse([(10, 0.1), (-5, 0.05)])
        self.assertAlmostEqual(r["nominal"], 5)

    def test_worst_case_sums_tolerances(self):
        r = mod.analyse([(10, 0.1), (-5, 0.05)])
        self.assertAlmostEqual(r["worst_case_tolerance"], 0.15)
        self.assertAlmostEqual(r["worst_case"][0], 4.85)
        self.assertAlmostEqual(r["worst_case"][1], 5.15)

    def test_rss_is_smaller_than_worst_case(self):
        r = mod.analyse([(10, 0.1), (-5, 0.05)])
        self.assertAlmostEqual(r["rss_tolerance"], math.sqrt(0.1 ** 2 + 0.05 ** 2))
        self.assertLess(r["rss_tolerance"], r["worst_case_tolerance"])

    def test_verdict_pass(self):
        r = mod.analyse([(10, 0.1), (-5, 0.05)], target=0)
        self.assertEqual(r["worst_case_verdict"], "PASS")

    def test_verdict_fail(self):
        r = mod.analyse([(10, 0.1), (-10.02, 0.05)], target=0)
        self.assertEqual(r["worst_case_verdict"], "FAIL")

    def test_statistical_can_pass_where_worst_case_fails(self):
        r = mod.analyse([(10, 0.3), (-9.5, 0.3)], target=0)
        self.assertEqual(r["worst_case_verdict"], "FAIL")
        self.assertEqual(r["statistical_verdict"], "PASS")

    def test_parse_dim(self):
        self.assertEqual(mod.parse_dim("10:-0.1"), (10.0, 0.1))
        with self.assertRaises(mod.StackError):
            mod.parse_dim("10")

    def test_empty_rejected(self):
        with self.assertRaises(mod.StackError):
            mod.analyse([])


if __name__ == "__main__":
    unittest.main()
