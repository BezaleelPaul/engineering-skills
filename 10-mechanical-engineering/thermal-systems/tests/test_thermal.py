"""Tests for thermal.py: Carnot limits, sensible heat and LMTD."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "thermal.py"
spec = importlib.util.spec_from_file_location("thermal", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ThermalTests(unittest.TestCase):
    def test_carnot_efficiency(self):
        r = mod.carnot(800, 300)
        self.assertAlmostEqual(r["efficiency"], 1 - 300 / 800)

    def test_cop_relations(self):
        r = mod.carnot(300, 270)
        self.assertAlmostEqual(r["cop_heat"], 10.0)
        self.assertAlmostEqual(r["cop_cool"], 9.0)

    def test_efficiency_below_one(self):
        self.assertLess(mod.carnot(1000, 300)["efficiency"], 1.0)

    def test_sensible_heat(self):
        self.assertAlmostEqual(mod.heat(2, 4180, 20)["q"], 167200.0)

    def test_lmtd_equal_differences(self):
        r = mod.lmtd(90, 60, 20, 50, "counter")
        self.assertAlmostEqual(r["lmtd"], 40.0)

    def test_lmtd_counterflow(self):
        r = mod.lmtd(100, 60, 20, 50, "counter")
        self.assertAlmostEqual(r["d1"], 50.0)
        self.assertAlmostEqual(r["d2"], 40.0)
        self.assertAlmostEqual(r["lmtd"], (50 - 40) / math.log(50 / 40))

    def test_lmtd_parallel_differs(self):
        counter = mod.lmtd(100, 70, 20, 40, "counter")["lmtd"]
        parallel = mod.lmtd(100, 70, 20, 40, "parallel")["lmtd"]
        self.assertNotAlmostEqual(counter, parallel)

    def test_lmtd_log_mean(self):
        r = mod.lmtd(90, 60, 20, 50, "parallel")
        self.assertAlmostEqual(r["d1"], 70.0)
        self.assertAlmostEqual(r["d2"], 10.0)
        self.assertAlmostEqual(r["lmtd"], (70 - 10) / math.log(7))

    def test_validation(self):
        with self.assertRaises(mod.ThermalError):
            mod.carnot(300, 300)
        with self.assertRaises(mod.ThermalError):
            mod.carnot(-1, 300)
        with self.assertRaises(mod.ThermalError):
            mod.lmtd(80, 60, 90, 100)
        with self.assertRaises(mod.ThermalError):
            mod.lmtd(90, 60, 20, 50, "crossflow")
        with self.assertRaises(mod.ThermalError):
            mod.heat(-1, 4180, 20)


if __name__ == "__main__":
    unittest.main()
