"""Tests for bringup.py: cumulative coverage, DPPM and residual defects."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "bringup.py"
spec = importlib.util.spec_from_file_location("bringup", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BringupTests(unittest.TestCase):
    def test_cumulative_coverage(self):
        r = mod.coverage([(0.5, 10), (0.8, 20), (0.9, 30)])
        self.assertAlmostEqual(r["coverage"], 0.99)
        self.assertAlmostEqual(r["escape_rate"], 0.01)

    def test_total_time(self):
        r = mod.coverage([(0.5, 10), (0.8, 20), (0.9, 30)])
        self.assertAlmostEqual(r["total_minutes"], 60)

    def test_single_stage(self):
        self.assertAlmostEqual(mod.coverage([(0.9, 5)])["coverage"], 0.9)

    def test_perfect_stage(self):
        self.assertAlmostEqual(mod.coverage([(1.0, 5)])["coverage"], 1.0)

    def test_dppm(self):
        self.assertAlmostEqual(mod.dppm(2, 1_000_000)["dppm"], 2.0)

    def test_residual(self):
        r = mod.residual(10000, 0.01, 0.99)
        self.assertAlmostEqual(r["residual_units"], 1.0)
        self.assertAlmostEqual(r["residual_dppm"], 100.0)

    def test_validation(self):
        with self.assertRaises(mod.BringupError):
            mod.parse_stages("")
        with self.assertRaises(mod.BringupError):
            mod.parse_stages("0.9")
        with self.assertRaises(mod.BringupError):
            mod.parse_stages("1.2:5")
        with self.assertRaises(mod.BringupError):
            mod.parse_stages("0.9:-1")
        with self.assertRaises(mod.BringupError):
            mod.dppm(-1, 100)
        with self.assertRaises(mod.BringupError):
            mod.residual(100, 1.5, 0.9)
        with self.assertRaises(mod.BringupError):
            mod.residual(100, 0.01, 1.5)


if __name__ == "__main__":
    unittest.main()
