"""Tests for aero.py: lift, induced drag and ISA."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "aero.py"
spec = importlib.util.spec_from_file_location("aero", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AeroTests(unittest.TestCase):
    def test_lift(self):
        r = mod.lift(1.225, 50, 16, 1.2)
        self.assertAlmostEqual(r["lift"], 0.5 * 1.225 * 2500 * 16 * 1.2)

    def test_dynamic_pressure(self):
        self.assertAlmostEqual(mod.lift(1.225, 50, 16, 1.2)["dynamic_pressure"],
                               0.5 * 1.225 * 2500)

    def test_induced_drag(self):
        r = mod.drag(0.02, 0.6, 8, 0.8)
        self.assertAlmostEqual(r["cdi"], 0.36 / (3.141592653589793 * 8 * 0.8))

    def test_ld(self):
        r = mod.drag(0.02, 0.6, 8, 0.8)
        self.assertAlmostEqual(r["ld"], 0.6 / r["cd"])

    def test_isa_sea_level(self):
        r = mod.isa(0)
        self.assertAlmostEqual(r["temperature_k"], 288.15)
        self.assertAlmostEqual(r["pressure_pa"], 101325, places=0)
        self.assertAlmostEqual(r["density"], 1.225, places=2)

    def test_isa_altitude_density_falls(self):
        self.assertLess(mod.isa(10000)["density"], mod.isa(0)["density"])

    def test_validation(self):
        with self.assertRaises(mod.AeroError):
            mod.lift(0, 50, 16, 1)
        with self.assertRaises(mod.AeroError):
            mod.lift(1.225, 0, 0, 1)
        with self.assertRaises(mod.AeroError):
            mod.drag(-0.1, 0.5, 8)
        with self.assertRaises(mod.AeroError):
            mod.drag(0.02, 0.5, 0)
        with self.assertRaises(mod.AeroError):
            mod.isa(-1)
        with self.assertRaises(mod.AeroError):
            mod.isa(20000)


if __name__ == "__main__":
    unittest.main()
