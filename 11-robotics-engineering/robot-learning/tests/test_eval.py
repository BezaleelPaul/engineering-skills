"""Tests for eval.py: Wilson intervals, edge rates and comparison verdicts."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "eval.py"
spec = importlib.util.spec_from_file_location("eval", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class EvalTests(unittest.TestCase):
    def test_half_success_interval(self):
        r = mod.success(25, 50)
        self.assertAlmostEqual(r["rate"], 0.5)
        self.assertLess(r["low"], 0.5)
        self.assertGreater(r["high"], 0.5)

    def test_interval_narrows_with_n(self):
        small = mod.success(8, 10)
        large = mod.success(800, 1000)
        self.assertLess(large["high"] - large["low"],
                        small["high"] - small["low"])

    def test_bounds_clamped(self):
        r = mod.success(50, 50)
        self.assertEqual(r["high"], 1.0)
        self.assertLess(r["low"], 1.0)

    def test_zero_successes(self):
        r = mod.success(0, 20)
        self.assertEqual(r["low"], 0.0)
        self.assertGreater(r["high"], 0.0)

    def test_compare_separated(self):
        r = mod.compare(30, 50, 42, 50)
        self.assertTrue(r["separated"])
        self.assertEqual(r["better"], "b")

    def test_compare_not_separated(self):
        r = mod.compare(25, 50, 26, 50)
        self.assertFalse(r["separated"])

    def test_compare_picks_a(self):
        r = mod.compare(45, 50, 20, 50)
        self.assertEqual(r["better"], "a")
        self.assertLess(r["difference"], 0)

    def test_parse_fraction(self):
        self.assertEqual(mod.parse_fraction("42/50"), (42, 50))
        with self.assertRaises(mod.EvalError):
            mod.parse_fraction("42")

    def test_validation(self):
        with self.assertRaises(mod.EvalError):
            mod.success(0, 0)
        with self.assertRaises(mod.EvalError):
            mod.success(6, 5)
        with self.assertRaises(mod.EvalError):
            mod.success(-1, 5)


if __name__ == "__main__":
    unittest.main()
