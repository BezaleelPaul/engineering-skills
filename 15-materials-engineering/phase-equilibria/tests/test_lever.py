"""Tests for lever.py: fractions, boundaries and classification."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "lever.py"
spec = importlib.util.spec_from_file_location("lever", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class LeverTests(unittest.TestCase):
    def test_fractions_sum_to_one(self):
        r = mod.lever_rule(30, 10, 60)
        self.assertAlmostEqual(r["fraction_alpha"] + r["fraction_beta"], 1.0)

    def test_midpoint_is_half_and_half(self):
        r = mod.lever_rule(35, 10, 60)
        self.assertAlmostEqual(r["fraction_alpha"], 0.5)

    def test_composition_mapping(self):
        # alloy 30, alpha 10, beta 60 -> alpha fraction (60-30)/(60-10) = 0.6
        r = mod.lever_rule(30, 10, 60)
        self.assertAlmostEqual(r["fraction_alpha"], 0.6)
        self.assertAlmostEqual(r["fraction_beta"], 0.4)

    def test_alpha_beta_order_does_not_matter(self):
        a = mod.lever_rule(30, 10, 60)
        b = mod.lever_rule(30, 60, 10)
        self.assertAlmostEqual(a["percent_alpha"], b["percent_alpha"])

    def test_outside_region_rejected(self):
        with self.assertRaises(mod.PhaseError):
            mod.lever_rule(5, 10, 60)
        with self.assertRaises(mod.PhaseError):
            mod.lever_rule(70, 10, 60)

    def test_equal_boundaries_rejected(self):
        with self.assertRaises(mod.PhaseError):
            mod.lever_rule(30, 40, 40)

    def test_eutectic_classification(self):
        self.assertEqual(mod.classify(30, 40)["classification"], "hypoeutectic")
        self.assertEqual(mod.classify(50, 40)["classification"], "hypereutectic")
        self.assertEqual(mod.classify(40, 40)["classification"], "eutectic")

    def test_invalid_compositions(self):
        with self.assertRaises(mod.PhaseError):
            mod.classify(0, 40)
        with self.assertRaises(mod.PhaseError):
            mod.classify(30, 0)


if __name__ == "__main__":
    unittest.main()
