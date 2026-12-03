"""Tests for thermal.py: junction temperature and required heat-sink resistance."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "thermal.py"
spec = importlib.util.spec_from_file_location("thermal", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ThermalTests(unittest.TestCase):
    def test_junction_temperature(self):
        r = mod.junction(50, 30, 0.5, 0.2, 1.0)
        self.assertAlmostEqual(r["total_r"], 1.7)
        self.assertAlmostEqual(r["tj"], 30 + 50 * 1.7)

    def test_zero_power_no_rise(self):
        self.assertAlmostEqual(mod.junction(0, 25, 1, 1, 1)["tj"], 25)

    def test_more_power_hotter(self):
        low = mod.junction(25, 30, 0.5, 0, 1)["tj"]
        high = mod.junction(100, 30, 0.5, 0, 1)["tj"]
        self.assertGreater(high, low)

    def test_required_feasible(self):
        r = mod.required(50, 30, 100, 0.5, 0.2)
        # budget 70/50 = 1.4; minus 0.7 = 0.7
        self.assertAlmostEqual(r["max_r_sa"], 0.7)
        self.assertTrue(r["feasible"])

    def test_required_infeasible(self):
        r = mod.required(100, 40, 90, 0.5, 0.2)
        # budget 50/100 = 0.5; minus 0.7 = -0.2
        self.assertFalse(r["feasible"])
        self.assertLess(r["max_r_sa"], 0)

    def test_validation(self):
        with self.assertRaises(mod.ThermalError):
            mod.junction(-1, 30, 0.5, 0.2, 1)
        with self.assertRaises(mod.ThermalError):
            mod.junction(10, 30, -0.5, 0, 1)
        with self.assertRaises(mod.ThermalError):
            mod.required(0, 30, 100, 0.5, 0.2)
        with self.assertRaises(mod.ThermalError):
            mod.required(10, 30, 100, -1, 0)


if __name__ == "__main__":
    unittest.main()
