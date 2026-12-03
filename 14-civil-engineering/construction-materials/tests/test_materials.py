"""Tests for materials.py: fineness modulus and mix content."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "materials.py"
spec = importlib.util.spec_from_file_location("materials", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class MaterialsTests(unittest.TestCase):
    def test_fineness_modulus(self):
        r = mod.fm([0, 10, 30, 60, 85, 98])
        self.assertAlmostEqual(r["fineness_modulus"], (0 + 10 + 40 + 100 + 185 + 283) / 100)

    def test_cumulative(self):
        self.assertEqual(mod.fm([0, 10, 30])["cumulative"], [0, 10, 40])

    def test_finer_aggregate_higher_fm_sum(self):
        coarse = mod.fm([20, 40, 60, 80, 95])["fineness_modulus"]
        fine = mod.fm([2, 5, 10, 20, 40])["fineness_modulus"]
        self.assertGreater(coarse, fine)

    def test_cement_content(self):
        r = mod.mix(180, 0.5)
        self.assertAlmostEqual(r["cement"], 360)

    def test_lower_wc_more_cement(self):
        low = mod.mix(180, 0.4)["cement"]
        high = mod.mix(180, 0.6)["cement"]
        self.assertGreater(low, high)

    def test_validation(self):
        with self.assertRaises(mod.MaterialsError):
            mod.parse_retained("")
        with self.assertRaises(mod.MaterialsError):
            mod.parse_retained("1,120")
        with self.assertRaises(mod.MaterialsError):
            mod.parse_retained("a,b")
        with self.assertRaises(mod.MaterialsError):
            mod.mix(0, 0.5)
        with self.assertRaises(mod.MaterialsError):
            mod.mix(180, 0)


if __name__ == "__main__":
    unittest.main()
