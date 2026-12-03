"""Tests for carbon.py: emissions, comparison and payback."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "carbon.py"
spec = importlib.util.spec_from_file_location("carbon", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CarbonTests(unittest.TestCase):
    def test_emissions(self):
        self.assertAlmostEqual(mod.emissions(1200, 0.71)["kg_co2e"], 852.0)

    def test_compare(self):
        r = mod.compare(1200, 800, 0.71)
        self.assertAlmostEqual(r["saved"], 400 * 0.71)
        self.assertEqual(r["better"], "b")
        self.assertAlmostEqual(r["percent_saved"], 100 * 400 / 1200)

    def test_equal(self):
        self.assertEqual(mod.compare(100, 100, 0.5)["better"], "equal")

    def test_payback(self):
        self.assertAlmostEqual(mod.payback(500, 180)["payback_years"], 500 / 180)

    def test_validation(self):
        with self.assertRaises(mod.CarbonError):
            mod.emissions(-1, 0.5)
        with self.assertRaises(mod.CarbonError):
            mod.emissions(1, -0.5)
        with self.assertRaises(mod.CarbonError):
            mod.payback(100, 0)
        with self.assertRaises(mod.CarbonError):
            mod.payback(-1, 10)


if __name__ == "__main__":
    unittest.main()
