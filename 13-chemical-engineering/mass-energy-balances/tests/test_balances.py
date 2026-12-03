"""Tests for balances.py: mixing, splitting and recycle conversion."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "balances.py"
spec = importlib.util.spec_from_file_location("balances", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BalanceTests(unittest.TestCase):
    def test_mix_mass(self):
        r = mod.mix([(100, 0.2), (50, 0.5)])
        self.assertAlmostEqual(r["total_mass"], 150)

    def test_mix_component(self):
        r = mod.mix([(100, 0.2), (50, 0.5)])
        self.assertAlmostEqual(r["component_mass"], 20 + 25)
        self.assertAlmostEqual(r["fraction"], 45 / 150)

    def test_split_conserves_mass(self):
        r = mod.split(100, 0.3, 0.2)
        self.assertAlmostEqual(r["first_mass"] + r["second_mass"], 100)

    def test_split_component(self):
        r = mod.split(100, 0.3, 0.2)
        self.assertAlmostEqual(r["first_component"], 6)
        self.assertAlmostEqual(r["second_component"], 14)

    def test_recycle_overall_conversion(self):
        r = mod.recycle(0.6, 0.3)
        self.assertAlmostEqual(r["overall_conversion"], 0.6 / 0.7)

    def test_recycle_feed_factor(self):
        self.assertAlmostEqual(mod.recycle(0.6, 0.4)["reactor_feed_factor"], 1 / 0.6)

    def test_impossible_recycle(self):
        with self.assertRaises(mod.BalanceError):
            mod.recycle(0.6, 0.5)

    def test_validation(self):
        with self.assertRaises(mod.BalanceError):
            mod.parse_streams("")
        with self.assertRaises(mod.BalanceError):
            mod.parse_streams("100")
        with self.assertRaises(mod.BalanceError):
            mod.mix([(0, 0.5)])
        with self.assertRaises(mod.BalanceError):
            mod.split(0, 0.5, 0.1)
        with self.assertRaises(mod.BalanceError):
            mod.recycle(0, 0.1)


if __name__ == "__main__":
    unittest.main()
