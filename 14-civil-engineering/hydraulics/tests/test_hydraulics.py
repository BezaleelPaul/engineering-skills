"""Tests for hydraulics.py: Manning flow and rational runoff."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "hydraulics.py"
spec = importlib.util.spec_from_file_location("hydraulics", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class HydraulicsTests(unittest.TestCase):
    def test_manning_flow(self):
        r = mod.manning(0.013, 2, 0.5, 0.001)
        self.assertAlmostEqual(r["flow"], (1 / 0.013) * 2 * 0.5 ** (2 / 3) * 0.001 ** 0.5)

    def test_manning_velocity(self):
        r = mod.manning(0.013, 2, 0.5, 0.001)
        self.assertAlmostEqual(r["velocity"], r["flow"] / 2)

    def test_steeper_slope_more_flow(self):
        low = mod.manning(0.013, 2, 0.5, 0.001)["flow"]
        high = mod.manning(0.013, 2, 0.5, 0.004)["flow"]
        self.assertAlmostEqual(high, 2 * low)

    def test_rational_flow(self):
        r = mod.rational(0.6, 50, 2)
        self.assertAlmostEqual(r["flow"], 0.6 * 50 * 2 / 360)

    def test_higher_c_more_runoff(self):
        low = mod.rational(0.3, 50, 2)["flow"]
        high = mod.rational(0.8, 50, 2)["flow"]
        self.assertGreater(high, low)

    def test_validation(self):
        with self.assertRaises(mod.HydraulicsError):
            mod.manning(0, 2, 0.5, 0.001)
        with self.assertRaises(mod.HydraulicsError):
            mod.manning(0.013, 0, 0.5, 0.001)
        with self.assertRaises(mod.HydraulicsError):
            mod.manning(0.013, 2, 0.5, 0)
        with self.assertRaises(mod.HydraulicsError):
            mod.rational(0, 50, 2)
        with self.assertRaises(mod.HydraulicsError):
            mod.rational(1.2, 50, 2)


if __name__ == "__main__":
    unittest.main()
