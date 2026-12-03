"""Tests for emc.py: LC corner, attenuation slope, margin and distance."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "emc.py"
spec = importlib.util.spec_from_file_location("emc", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class EmcTests(unittest.TestCase):
    def test_corner_frequency(self):
        r = mod.filter_lc(10e-6, 1e-6)
        self.assertAlmostEqual(r["fc"], 1 / (2 * math.pi * math.sqrt(1e-11)))

    def test_no_attenuation_below_corner(self):
        r = mod.filter_lc(10e-6, 1e-6, f=1e3)
        self.assertEqual(r["attenuation_db"], 0.0)

    def test_forty_db_per_decade(self):
        r = mod.filter_lc(10e-6, 1e-6)
        at_ten = mod.filter_lc(10e-6, 1e-6, f=r["fc"] * 10)
        at_hundred = mod.filter_lc(10e-6, 1e-6, f=r["fc"] * 100)
        self.assertAlmostEqual(at_ten["attenuation_db"], 40.0, places=6)
        self.assertAlmostEqual(at_hundred["attenuation_db"], 80.0, places=6)

    def test_margin_pass(self):
        r = mod.margin(40, 35)
        self.assertTrue(r["passes"])
        self.assertAlmostEqual(r["margin"], 5.0)

    def test_margin_fail(self):
        r = mod.margin(40, 45)
        self.assertFalse(r["passes"])
        self.assertAlmostEqual(r["margin"], -5.0)

    def test_margin_at_limit(self):
        self.assertTrue(mod.margin(40, 40)["passes"])

    def test_distance_falls_with_distance(self):
        r = mod.distance(45, 3, 10)
        self.assertAlmostEqual(r["delta_db"], 20 * math.log10(0.3))
        self.assertLess(r["converted"], 45)

    def test_distance_round_trip(self):
        once = mod.distance(45, 3, 10)["converted"]
        back = mod.distance(once, 10, 3)["converted"]
        self.assertAlmostEqual(back, 45.0)

    def test_validation(self):
        with self.assertRaises(mod.EmcError):
            mod.filter_lc(0, 1e-6)
        with self.assertRaises(mod.EmcError):
            mod.filter_lc(1e-6, 0)
        with self.assertRaises(mod.EmcError):
            mod.filter_lc(1e-6, 1e-6, f=0)
        with self.assertRaises(mod.EmcError):
            mod.distance(45, 0, 10)


if __name__ == "__main__":
    unittest.main()
