"""Tests for stack.py: worst case, RSS and specification fit."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "stack.py"
spec = importlib.util.spec_from_file_location("stack", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class StackTests(unittest.TestCase):
    def test_nominal_sum(self):
        r = mod.check([10, 5, 2], [0.1, 0.05, 0.02])
        self.assertAlmostEqual(r["nominal"], 17.0)

    def test_worst_case(self):
        r = mod.check([10, 5, 2], [0.1, 0.05, 0.02])
        self.assertAlmostEqual(r["worst_tol"], 0.17)
        self.assertAlmostEqual(r["worst_plus"], 17.17)
        self.assertAlmostEqual(r["worst_minus"], 16.83)

    def test_rss(self):
        r = mod.check([10, 5, 2], [0.1, 0.05, 0.02])
        self.assertAlmostEqual(r["rss_tol"], (0.1 ** 2 + 0.05 ** 2 + 0.02 ** 2) ** 0.5)

    def test_rss_is_smaller_than_worst(self):
        r = mod.check([1, 1, 1], [0.1, 0.1, 0.1])
        self.assertLess(r["rss_tol"], r["worst_tol"])

    def test_worst_fits_rss_fits(self):
        r = mod.check([10, 5, 2], [0.1, 0.05, 0.02], 16.8, 17.2)
        self.assertTrue(r["worst_fits"])
        self.assertTrue(r["rss_fits"])

    def test_worst_fails_rss_fits(self):
        # tolerance 0.1 each: worst +/-0.3 -> 16.7..17.3, RSS +/-0.173
        r = mod.check([10, 5, 2], [0.1, 0.1, 0.1], 16.8, 17.2)
        self.assertFalse(r["worst_fits"])
        self.assertTrue(r["rss_fits"])

    def test_margin_negative_on_failure(self):
        r = mod.check([10, 5, 2], [0.1, 0.1, 0.1], 16.8, 17.2)
        self.assertLess(r["margin_worst"], 0)

    def test_sigma_equivalent(self):
        r = mod.check([1, 1], [0.3, 0.4])
        self.assertAlmostEqual(r["sigma_equivalent"], 0.5 / 3)

    def test_validation(self):
        with self.assertRaises(mod.StackError):
            mod.check([], [])
        with self.assertRaises(mod.StackError):
            mod.check([1, 2], [0.1])
        with self.assertRaises(mod.StackError):
            mod.check([1], [-0.1])
        with self.assertRaises(mod.StackError):
            mod.check([1], [0.1], 5, 4)
        with self.assertRaises(mod.StackError):
            mod.parse_list("a,b")


if __name__ == "__main__":
    unittest.main()
