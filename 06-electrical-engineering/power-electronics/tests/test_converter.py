"""Tests for converter.py: duty, losses and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "converter.py"
spec = importlib.util.spec_from_file_location("converter", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ConverterTests(unittest.TestCase):
    def test_buck_duty(self):
        self.assertAlmostEqual(mod.buck(24, 12, 2)["duty"], 0.5)

    def test_buck_efficiency(self):
        r = mod.buck(24, 12, 2, eff=0.9)
        self.assertAlmostEqual(r["pout"], 24)
        self.assertAlmostEqual(r["pin"], 24 / 0.9)
        self.assertAlmostEqual(r["losses"], 24 / 0.9 - 24)
        self.assertAlmostEqual(r["iin"], (24 / 0.9) / 24)

    def test_boost_duty(self):
        self.assertAlmostEqual(mod.boost(12, 24, 1)["duty"], 0.5)

    def test_boost_direction_enforced(self):
        with self.assertRaises(mod.ConverterError):
            mod.boost(24, 12, 1)
        with self.assertRaises(mod.ConverterError):
            mod.buck(12, 24, 1)

    def test_efficiency_bounds(self):
        with self.assertRaises(mod.ConverterError):
            mod.buck(24, 12, 1, eff=0)
        with self.assertRaises(mod.ConverterError):
            mod.buck(24, 12, 1, eff=1.1)

    def test_loss_components(self):
        r = mod.switching_loss(24, 2, 0.5, 100e3, 20e-9, 20e-9, 0.05)
        self.assertAlmostEqual(r["conduction"], 4 * 0.05 * 0.5)
        self.assertAlmostEqual(r["switching"], 0.5 * 24 * 2 * 40e-9 * 100e3)
        self.assertAlmostEqual(r["total"], r["conduction"] + r["switching"])

    def test_loss_validation(self):
        with self.assertRaises(mod.ConverterError):
            mod.switching_loss(24, 2, 1.5, 100e3, 0, 0, 0.05)
        with self.assertRaises(mod.ConverterError):
            mod.switching_loss(24, 2, 0.5, 0, 0, 0, 0.05)

    def test_positive_inputs(self):
        with self.assertRaises(mod.ConverterError):
            mod.buck(0, 12, 1)
        with self.assertRaises(mod.ConverterError):
            mod.buck(24, 12, 0)


if __name__ == "__main__":
    unittest.main()
