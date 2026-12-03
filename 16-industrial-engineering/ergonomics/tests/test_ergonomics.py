"""Tests for ergonomics.py: NIOSH multipliers, RWL and the lifting index."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "ergonomics.py"
spec = importlib.util.spec_from_file_location("ergonomics", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ErgonomicsTests(unittest.TestCase):
    def test_ideal_lift_rwl_is_23(self):
        r = mod.lift(20, 25, 75, 25, 0)
        self.assertAlmostEqual(r["rwl"], 23.0)
        self.assertAlmostEqual(r["li"], 20 / 23)

    def test_horizontal_multiplier(self):
        r = mod.lift(10, 50, 75, 25, 0)
        self.assertAlmostEqual(r["hm"], 0.5)
        self.assertAlmostEqual(r["rwl"], 11.5)

    def test_vertical_multiplier(self):
        r = mod.lift(10, 25, 150, 25, 0)
        self.assertAlmostEqual(r["vm"], 1 - 0.003 * 75)

    def test_distance_multiplier(self):
        r = mod.lift(10, 25, 75, 50, 0)
        self.assertAlmostEqual(r["dm"], 0.82 + 4.5 / 50)

    def test_asymmetry_multiplier(self):
        r = mod.lift(10, 25, 75, 25, 45)
        self.assertAlmostEqual(r["am"], 1 - 0.0032 * 45)

    def test_lifting_index_exceeds_one(self):
        r = mod.lift(20, 50, 75, 25, 0)
        self.assertGreater(r["li"], 1)

    def test_frequency_and_coupling_lower_rwl(self):
        full = mod.lift(10, 25, 75, 25, 0)["rwl"]
        reduced = mod.lift(10, 25, 75, 25, 0, fm=0.8, cm=0.9)["rwl"]
        self.assertAlmostEqual(reduced, full * 0.8 * 0.9)

    def test_validation(self):
        with self.assertRaises(mod.ErgonomicsError):
            mod.lift(0, 25, 75, 25, 0)
        with self.assertRaises(mod.ErgonomicsError):
            mod.lift(10, 20, 75, 25, 0)
        with self.assertRaises(mod.ErgonomicsError):
            mod.lift(10, 25, 200, 25, 0)
        with self.assertRaises(mod.ErgonomicsError):
            mod.lift(10, 25, 75, 20, 0)
        with self.assertRaises(mod.ErgonomicsError):
            mod.lift(10, 25, 75, 25, 200)
        with self.assertRaises(mod.ErgonomicsError):
            mod.lift(10, 25, 75, 25, 0, fm=1.2)


if __name__ == "__main__":
    unittest.main()
