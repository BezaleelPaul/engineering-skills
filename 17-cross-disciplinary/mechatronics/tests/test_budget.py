"""Tests for budget.py: latency sums, margins and verdicts."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "budget.py"
spec = importlib.util.spec_from_file_location("budget", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BudgetTests(unittest.TestCase):
    def test_pass(self):
        r = mod.check(10, 1, 2, 1)
        self.assertTrue(r["ok"])
        self.assertAlmostEqual(r["total_latency"], 4)

    def test_fail(self):
        r = mod.check(10, 4, 4, 3)
        self.assertFalse(r["ok"])

    def test_margin(self):
        r = mod.check(10, 1, 2, 1)
        self.assertAlmostEqual(r["margin"], 1.0)

    def test_custom_fraction(self):
        r = mod.check(10, 2, 2, 2, max_fraction=0.7)
        self.assertTrue(r["ok"])

    def test_utilization(self):
        r = mod.check(10, 2, 2, 1)
        self.assertAlmostEqual(r["utilization_percent"], 50.0)

    def test_validation(self):
        with self.assertRaises(mod.BudgetError):
            mod.check(0, 1, 1, 1)
        with self.assertRaises(mod.BudgetError):
            mod.check(10, -1, 1, 1)
        with self.assertRaises(mod.BudgetError):
            mod.check(10, 1, 1, 1, max_fraction=0)


if __name__ == "__main__":
    unittest.main()
