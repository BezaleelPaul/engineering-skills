"""Tests for alloy.py: carbon equivalent verdicts and mixture density."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "alloy.py"
spec = importlib.util.spec_from_file_location("alloy", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AlloyTests(unittest.TestCase):
    def test_plain_carbon_steel(self):
        r = mod.carbon_equivalent(0.2, 1.0)
        self.assertAlmostEqual(r["ce"], 0.2 + 1.0 / 6)

    def test_low_ce_is_weldable(self):
        self.assertEqual(mod.carbon_equivalent(0.15, 0.8)["verdict"],
                         "readily weldable")

    def test_medium_ce_needs_care(self):
        r = mod.carbon_equivalent(0.25, 1.2)
        self.assertGreater(r["ce"], 0.40)
        self.assertLessEqual(r["ce"], 0.45)
        self.assertEqual(r["verdict"], "care required")

    def test_high_ce_needs_preheat(self):
        self.assertEqual(mod.carbon_equivalent(0.35, 1.5)["verdict"],
                         "preheat and qualified procedure")

    def test_all_elements_contribute(self):
        base = mod.carbon_equivalent(0.2)["ce"]
        alloyed = mod.carbon_equivalent(0.2, 0.6, 0.5, 0.1, 0.05, 0.6, 0.3)["ce"]
        self.assertGreater(alloyed, base)

    def test_density_mixture(self):
        r = mod.mix([(0.5, 8.0), (0.5, 2.0)])
        self.assertAlmostEqual(r["density"], 5.0)

    def test_parse_phases(self):
        self.assertEqual(mod.parse_phases("0.7:7.8,0.3:2.7"),
                         [(0.7, 7.8), (0.3, 2.7)])

    def test_validation(self):
        with self.assertRaises(mod.AlloyError):
            mod.carbon_equivalent(-0.1)
        with self.assertRaises(mod.AlloyError):
            mod.mix([(0.5, 8.0), (0.4, 2.0)])
        with self.assertRaises(mod.AlloyError):
            mod.mix([])
        with self.assertRaises(mod.AlloyError):
            mod.parse_phases("0.5")


if __name__ == "__main__":
    unittest.main()
