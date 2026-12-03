"""Tests for uncertainty.py: RSS combination, distributions and factors."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "uncertainty.py"
spec = importlib.util.spec_from_file_location("uncertainty", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class UncertaintyTests(unittest.TestCase):
    def test_root_sum_square(self):
        r = mod.combine([0.3, 0.4], [], [])
        self.assertAlmostEqual(r["standard_uncertainty"], 0.5)

    def test_expanded_is_k_times_combined(self):
        r = mod.combine([0.3, 0.4], [], [], coverage=2)
        self.assertAlmostEqual(r["expanded_uncertainty"], 1.0)

    def test_rectangular_divisor(self):
        r = mod.combine([], [0.3], [])
        self.assertAlmostEqual(r["standard_uncertainty"], 0.3 / math.sqrt(3))

    def test_triangular_divisor(self):
        r = mod.combine([], [], [0.6])
        self.assertAlmostEqual(r["standard_uncertainty"], 0.6 / math.sqrt(6))

    def test_mixed_components(self):
        r = mod.combine([0.1], [0.3], [0.6])
        expected = math.sqrt(0.01 + 0.03 + 0.06)
        self.assertAlmostEqual(r["standard_uncertainty"], expected)

    def test_relative_percent(self):
        r = mod.report(5.0, mod.combine([0.25], [], []))
        self.assertAlmostEqual(r["relative_percent"], 5.0)

    def test_zero_value_has_no_relative(self):
        r = mod.report(0.0, mod.combine([0.1], [], []))
        self.assertIsNone(r["relative_percent"])

    def test_negative_component_rejected(self):
        with self.assertRaises(mod.UncertaintyError):
            mod.combine([-0.1], [], [])

    def test_empty_rejected(self):
        with self.assertRaises(mod.UncertaintyError):
            mod.combine([], [], [])

    def test_bad_coverage_rejected(self):
        with self.assertRaises(mod.UncertaintyError):
            mod.combine([0.1], [], [], coverage=0)

    def test_parse(self):
        self.assertEqual(mod._parse("0.1, 0.2", "u"), [0.1, 0.2])
        with self.assertRaises(mod.UncertaintyError):
            mod._parse("x", "u")


if __name__ == "__main__":
    unittest.main()
