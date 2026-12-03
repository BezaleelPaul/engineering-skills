"""Tests for yield.py: yield models and Arrhenius acceleration."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "yield.py"
spec = importlib.util.spec_from_file_location("yieldmod", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class YieldTests(unittest.TestCase):
    def test_poisson_yield(self):
        r = mod.wafer(0.5, 1.0)
        self.assertAlmostEqual(r["poisson"], math.exp(-0.5))

    def test_murphy_yield(self):
        r = mod.wafer(0.5, 1.0)
        self.assertAlmostEqual(r["murphy"], ((1 - math.exp(-0.5)) / 0.5) ** 2)

    def test_seeds_yield(self):
        self.assertAlmostEqual(mod.wafer(0.5, 1.0)["seeds"], 1 / 1.5)

    def test_zero_defects(self):
        r = mod.wafer(0, 4)
        self.assertEqual((r["poisson"], r["murphy"], r["seeds"]), (1.0, 1.0, 1.0))

    def test_bigger_die_lower_yield(self):
        small = mod.wafer(0.5, 0.5)["poisson"]
        large = mod.wafer(0.5, 2.0)["poisson"]
        self.assertGreater(small, large)

    def test_arrhenius(self):
        r = mod.arrhenius(0.7, 55, 125)
        expected = math.exp((0.7 / 8.617333262e-5)
                            * (1 / 328.15 - 1 / 398.15))
        self.assertAlmostEqual(r["acceleration_factor"], expected)

    def test_more_stress_faster(self):
        mild = mod.arrhenius(0.7, 55, 85)["acceleration_factor"]
        harsh = mod.arrhenius(0.7, 55, 150)["acceleration_factor"]
        self.assertGreater(harsh, mild)

    def test_validation(self):
        with self.assertRaises(mod.YieldError):
            mod.wafer(-1, 1)
        with self.assertRaises(mod.YieldError):
            mod.wafer(1, 0)
        with self.assertRaises(mod.YieldError):
            mod.arrhenius(0, 25, 125)
        with self.assertRaises(mod.YieldError):
            mod.arrhenius(0.7, 125, 125)
        with self.assertRaises(mod.YieldError):
            mod.arrhenius(0.7, 150, 100)


if __name__ == "__main__":
    unittest.main()
