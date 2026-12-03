"""Tests for scaleup.py: impeller speed rules and power ratio."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "scaleup.py"
spec = importlib.util.spec_from_file_location("scaleup", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ScaleupTests(unittest.TestCase):
    def test_constant_tip_speed(self):
        r = mod.impeller(0.1, 1.0, 10, "tip")
        self.assertAlmostEqual(r["n2"], 1.0)

    def test_constant_power_per_volume(self):
        r = mod.impeller(0.1, 1.0, 10, "power")
        self.assertAlmostEqual(r["n2"], 10 * 10 ** (-2 / 3))

    def test_constant_reynolds(self):
        r = mod.impeller(0.1, 1.0, 10, "reynolds")
        self.assertAlmostEqual(r["n2"], 0.1)

    def test_power_ratio_power_mode(self):
        r = mod.impeller(0.1, 1.0, 10, "power")
        # constant P/V over 1000x volume -> 1000x power
        self.assertAlmostEqual(r["power_ratio"], 1000.0)

    def test_tip_mode_power_ratio(self):
        r = mod.impeller(0.1, 1.0, 10, "tip")
        # n2/n1 = 0.1, ratio 10 -> 0.001 * 1e5 = 100
        self.assertAlmostEqual(r["power_ratio"], 100.0)

    def test_validation(self):
        with self.assertRaises(mod.ScaleupError):
            mod.impeller(0, 1, 10)
        with self.assertRaises(mod.ScaleupError):
            mod.impeller(1, 0, 10)
        with self.assertRaises(mod.ScaleupError):
            mod.impeller(1, 1, 0)
        with self.assertRaises(mod.ScaleupError):
            mod.impeller(1, 2, 10, "magic")


if __name__ == "__main__":
    unittest.main()
