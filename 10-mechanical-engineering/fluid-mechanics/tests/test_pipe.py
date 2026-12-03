"""Tests for pipe.py: Reynolds regimes, friction factors and pressure drop."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "pipe.py"
spec = importlib.util.spec_from_file_location("pipe", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PipeTests(unittest.TestCase):
    def test_reynolds_value(self):
        r = mod.reynolds(1000, 2, 0.05, 0.001)
        self.assertAlmostEqual(r["re"], 100000.0)
        self.assertEqual(r["regime"], "turbulent")

    def test_laminar_regime(self):
        r = mod.reynolds(1000, 0.01, 0.05, 0.001)
        self.assertEqual(r["regime"], "laminar")

    def test_laminar_friction_is_64_over_re(self):
        r = mod.friction(1000)
        self.assertAlmostEqual(r["friction_factor"], 0.064)
        self.assertEqual(r["regime"], "laminar")

    def test_turbulent_friction_known_value(self):
        # smooth pipe, Re = 1e5 -> Blasius ~0.0184, Swamee-Jain ~0.0180
        r = mod.friction(1e5, 0.0, 0.05)
        self.assertAlmostEqual(r["friction_factor"], 0.0180, places=3)

    def test_roughness_increases_friction(self):
        smooth = mod.friction(1e5, 0.0, 0.05)["friction_factor"]
        rough = mod.friction(1e5, 0.005, 0.05)["friction_factor"]
        self.assertGreater(rough, smooth)

    def test_pressure_drop(self):
        r = mod.drop(0.02, 10, 0.05, 1000, 2)
        self.assertAlmostEqual(r["pressure_drop"], 0.02 * 200 * 1000 * 4 / 2)

    def test_head_loss(self):
        r = mod.drop(0.02, 10, 0.05, 1000, 2)
        self.assertAlmostEqual(r["head_loss"], r["pressure_drop"] / (1000 * 9.81))

    def test_pump_power(self):
        r = mod.power(0.004, 18000, 0.7)
        self.assertAlmostEqual(r["hydraulic_power"], 72.0)
        self.assertAlmostEqual(r["shaft_power"], 72.0 / 0.7)

    def test_validation(self):
        with self.assertRaises(mod.PipeError):
            mod.reynolds(0, 1, 0.05, 0.001)
        with self.assertRaises(mod.PipeError):
            mod.reynolds(1000, -1, 0.05, 0.001)
        with self.assertRaises(mod.PipeError):
            mod.friction(0)
        with self.assertRaises(mod.PipeError):
            mod.drop(0.02, 10, 0, 1000, 2)
        with self.assertRaises(mod.PipeError):
            mod.power(0.004, 18000, 0)


if __name__ == "__main__":
    unittest.main()
