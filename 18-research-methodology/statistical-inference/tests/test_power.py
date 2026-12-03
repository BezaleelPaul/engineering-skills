"""Tests for power.py: sample sizes must match published approximations."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "power.py"
spec = importlib.util.spec_from_file_location("power", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PowerTests(unittest.TestCase):
    def test_two_proportions_known_case(self):
        # 10% vs 20%, alpha .05, power .8 -> ~197 per group (normal approximation)
        n = mod.n_two_proportions(0.10, 0.20, 0.05, 0.8)
        self.assertGreaterEqual(n, 190)
        self.assertLessEqual(n, 210)

    def test_smaller_effect_needs_more_samples(self):
        small = mod.n_two_proportions(0.10, 0.12, 0.05, 0.8)
        large = mod.n_two_proportions(0.10, 0.25, 0.05, 0.8)
        self.assertGreater(small, large)

    def test_identical_proportions_rejected(self):
        with self.assertRaises(ValueError):
            mod.n_two_proportions(0.2, 0.2, 0.05, 0.8)

    def test_mde_round_trips(self):
        n = mod.n_two_proportions(0.10, 0.20, 0.05, 0.8)
        mde = mod.mde_two_proportions(0.10, n, 0.05, 0.8)
        self.assertAlmostEqual(mde, 0.10, delta=0.015)

    def test_t_test_matches_cohen(self):
        # d=0.5, alpha .05, power .8 -> ~63-64 per group
        n = mod.n_t_test(0.5, 0.05, 0.8)
        self.assertGreaterEqual(n, 62)
        self.assertLessEqual(n, 66)

    def test_invalid_effect_size_rejected(self):
        with self.assertRaises(ValueError):
            mod.n_t_test(0.0, 0.05, 0.8)


if __name__ == "__main__":
    unittest.main()
