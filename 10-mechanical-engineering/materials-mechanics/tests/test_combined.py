"""Tests for combined.py: principal stresses, von Mises and safety factor."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "combined.py"
spec = importlib.util.spec_from_file_location("combined", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CombinedTests(unittest.TestCase):
    def test_pure_axial(self):
        r = mod.analyse(100e6, 0, 0, 250e6)
        self.assertAlmostEqual(r["von_mises"], 100e6)
        self.assertAlmostEqual(r["principal_1"], 100e6)
        self.assertAlmostEqual(r["principal_2"], 0.0)

    def test_pure_torsion_von_mises(self):
        r = mod.analyse(0, 0, 40e6, 250e6)
        self.assertAlmostEqual(r["von_mises"], math.sqrt(3) * 40e6)
        self.assertAlmostEqual(r["max_shear"], 40e6)

    def test_axial_plus_bending(self):
        r = mod.analyse(10e6, 50e6, 0, 250e6)
        self.assertAlmostEqual(r["sigma_x"], 60e6)

    def test_principal_stress_formula(self):
        r = mod.analyse(60e6, 0, 40e6, 250e6)
        c = 30e6
        radius = math.hypot(c, 40e6)
        self.assertAlmostEqual(r["principal_1"], c + radius)
        self.assertAlmostEqual(r["principal_2"], c - radius)

    def test_safety_factor(self):
        r = mod.analyse(100e6, 0, 0, 250e6)
        self.assertAlmostEqual(r["safety_factor"], 2.5)

    def test_yield_detection(self):
        r = mod.analyse(300e6, 0, 0, 250e6)
        self.assertTrue(r["yields"])

    def test_compressive_axial(self):
        r = mod.analyse(-100e6, 0, 0, 250e6)
        self.assertAlmostEqual(r["von_mises"], 100e6)
        self.assertLess(r["principal_2"], 0)

    def test_invalid_yield(self):
        with self.assertRaises(mod.StressError):
            mod.analyse(0, 0, 0, 0)

    def test_zero_stress_infinite_safety(self):
        r = mod.analyse(0, 0, 0, 250e6)
        self.assertEqual(r["safety_factor"], float("inf"))
        self.assertFalse(r["yields"])


if __name__ == "__main__":
    unittest.main()
