"""Tests for structures.py: bending stress and Euler buckling."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "structures.py"
spec = importlib.util.spec_from_file_location("structures", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class StructuresTests(unittest.TestCase):
    def test_bending_stress(self):
        r = mod.beam(1000, 0.05, 1e-6)
        self.assertAlmostEqual(r["stress"], 1000 * 0.05 / 1e-6)

    def test_more_moment_more_stress(self):
        low = mod.beam(1000, 0.05, 1e-6)["stress"]
        high = mod.beam(2000, 0.05, 1e-6)["stress"]
        self.assertGreater(high, low)

    def test_euler_buckling(self):
        r = mod.buckling(70e9, 1e-6, 2, 1)
        self.assertAlmostEqual(r["pcr"], math.pi ** 2 * 70e9 * 1e-6 / 4)

    def test_fixed_fixed_stronger(self):
        pinned = mod.buckling(70e9, 1e-6, 2, 1)["pcr"]
        fixed = mod.buckling(70e9, 1e-6, 2, 0.5)["pcr"]
        self.assertAlmostEqual(fixed, 4 * pinned)

    def test_longer_column_weaker(self):
        short = mod.buckling(70e9, 1e-6, 1)["pcr"]
        long = mod.buckling(70e9, 1e-6, 2)["pcr"]
        self.assertAlmostEqual(long, short / 4)

    def test_validation(self):
        with self.assertRaises(mod.StructuresError):
            mod.beam(1000, 0, 1e-6)
        with self.assertRaises(mod.StructuresError):
            mod.beam(1000, 0.05, 0)
        with self.assertRaises(mod.StructuresError):
            mod.buckling(0, 1e-6, 2)
        with self.assertRaises(mod.StructuresError):
            mod.buckling(70e9, 1e-6, 0)
        with self.assertRaises(mod.StructuresError):
            mod.buckling(70e9, 1e-6, 2, 0)


if __name__ == "__main__":
    unittest.main()
