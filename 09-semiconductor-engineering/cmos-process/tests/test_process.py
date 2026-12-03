"""Tests for process.py: lithography resolution/DOF and dies per wafer."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "process.py"
spec = importlib.util.spec_from_file_location("process", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ProcessTests(unittest.TestCase):
    def test_resolution(self):
        r = mod.resolution(193, 0.93, 0.35)
        self.assertAlmostEqual(r["resolution_nm"], 0.35 * 193 / 0.93)

    def test_higher_na_better_resolution(self):
        low = mod.resolution(193, 0.8)["resolution_nm"]
        high = mod.resolution(193, 1.35)["resolution_nm"]
        self.assertLess(high, low)

    def test_dof(self):
        r = mod.resolution(193, 0.93, 0.35, 0.5)
        self.assertAlmostEqual(r["dof_nm"], 0.5 * 193 / 0.93 ** 2)

    def test_dies(self):
        r = mod.dies(300, 10, 10, 3)
        radius = 150 - 3
        self.assertAlmostEqual(r["gross_dies"], math.pi * radius ** 2 / 100)

    def test_bigger_die_fewer_dies(self):
        small = mod.dies(300, 5, 5)["gross_dies"]
        large = mod.dies(300, 20, 20)["gross_dies"]
        self.assertGreater(small, large)

    def test_validation(self):
        with self.assertRaises(mod.ProcessError):
            mod.resolution(0, 0.9)
        with self.assertRaises(mod.ProcessError):
            mod.resolution(193, 0)
        with self.assertRaises(mod.ProcessError):
            mod.dies(0, 10, 10)
        with self.assertRaises(mod.ProcessError):
            mod.dies(300, 0, 10)
        with self.assertRaises(mod.ProcessError):
            mod.dies(300, 10, 10, 200)


if __name__ == "__main__":
    unittest.main()
