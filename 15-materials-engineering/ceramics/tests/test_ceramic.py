"""Tests for ceramic.py: Weibull probability, required strength, thermal shock."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "ceramic.py"
spec = importlib.util.spec_from_file_location("ceramic", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CeramicTests(unittest.TestCase):
    def test_probability_at_characteristic_strength(self):
        r = mod.failure_probability(400, 400, 10)
        self.assertAlmostEqual(r["pf"], 1 - math.exp(-1))

    def test_probability_increases_with_stress(self):
        low = mod.failure_probability(200, 400, 10)["pf"]
        high = mod.failure_probability(600, 400, 10)["pf"]
        self.assertLess(low, high)

    def test_higher_modulus_steeper_curve(self):
        low_m = mod.failure_probability(300, 400, 5)["pf"]
        high_m = mod.failure_probability(300, 400, 20)["pf"]
        self.assertGreater(low_m, high_m)

    def test_required_strength_round_trip(self):
        stress = mod.required_strength(0.99, 400, 10)["stress"]
        self.assertAlmostEqual(mod.failure_probability(stress, 400, 10)["pf"],
                               0.01, places=9)

    def test_required_strength_below_sigma0_for_moderate_reliability(self):
        stress = mod.required_strength(0.5, 400, 10)["stress"]
        self.assertLess(stress, 400)

    def test_thermal_shock(self):
        r = mod.thermal_shock(300e6, 0.22, 300e9, 8e-6)
        self.assertAlmostEqual(r["r_kelvin"], 300e6 * 0.78 / (300e9 * 8e-6))

    def test_validation(self):
        with self.assertRaises(mod.CeramicError):
            mod.failure_probability(-1, 400, 10)
        with self.assertRaises(mod.CeramicError):
            mod.failure_probability(300, 0, 10)
        with self.assertRaises(mod.CeramicError):
            mod.required_strength(1.0, 400, 10)
        with self.assertRaises(mod.CeramicError):
            mod.thermal_shock(300e6, 0.6, 300e9, 8e-6)


if __name__ == "__main__":
    unittest.main()
