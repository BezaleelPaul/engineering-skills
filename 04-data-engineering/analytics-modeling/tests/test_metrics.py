"""Tests for metrics.py: additivity rules and the ratio recomputation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "metrics.py"
spec = importlib.util.spec_from_file_location("metrics", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class MetricTests(unittest.TestCase):
    def test_additive_any_dimension(self):
        for dim in ("time", "entity", "region"):
            self.assertTrue(mod.check("additive", dim)["valid"])

    def test_semi_additive_over_time_invalid(self):
        r = mod.check("semi-additive", "time")
        self.assertFalse(r["valid"])
        self.assertIn("time", r["reason"])

    def test_semi_additive_over_entity_valid(self):
        self.assertTrue(mod.check("semi-additive", "entity")["valid"])

    def test_non_additive_invalid(self):
        self.assertFalse(mod.check("non-additive", "region")["valid"])

    def test_ratio_invalid(self):
        self.assertFalse(mod.check("ratio", "region")["valid"])

    def test_ratio_equal_denominators(self):
        r = mod.ratio([10, 20, 30], [100, 100, 100])
        self.assertAlmostEqual(r["correct_ratio"], 0.2)
        self.assertAlmostEqual(r["error"], 0.0, places=12)

    def test_ratio_unequal_denominators_diverge(self):
        r = mod.ratio([1, 9], [10, 90])
        self.assertAlmostEqual(r["correct_ratio"], 0.1)
        self.assertAlmostEqual(r["mean_of_ratios"], 0.1)
        r2 = mod.ratio([1, 9], [100, 10])
        self.assertNotAlmostEqual(r2["correct_ratio"], r2["mean_of_ratios"])

    def test_ratio_weights_by_denominator(self):
        # a small group with 100% must not dominate a large group at 0%
        r = mod.ratio([1, 0], [1, 99])
        self.assertAlmostEqual(r["correct_ratio"], 0.01)
        self.assertGreater(r["mean_of_ratios"], 0.4)

    def test_validation(self):
        with self.assertRaises(mod.MetricError):
            mod.check("magic", "time")
        with self.assertRaises(mod.MetricError):
            mod.check("additive", "planet")
        with self.assertRaises(mod.MetricError):
            mod.ratio([1], [0])
        with self.assertRaises(mod.MetricError):
            mod.ratio([1, 2], [1])
        with self.assertRaises(mod.MetricError):
            mod.parse_list("a,b")


if __name__ == "__main__":
    unittest.main()
