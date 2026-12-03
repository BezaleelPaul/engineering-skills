"""Tests for memory.py: AMAT and two-level hierarchy."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "memory.py"
spec = importlib.util.spec_from_file_location("memory", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class MemoryTests(unittest.TestCase):
    def test_amat(self):
        r = mod.amat(4, 0.05, 100)
        self.assertAlmostEqual(r["amat"], 9.0)

    def test_perfect_hit(self):
        self.assertAlmostEqual(mod.amat(4, 0, 100)["amat"], 4.0)

    def test_more_misses_worse(self):
        low = mod.amat(4, 0.01, 100)["amat"]
        high = mod.amat(4, 0.10, 100)["amat"]
        self.assertGreater(high, low)

    def test_hierarchy(self):
        r = mod.hierarchy(4, 0.05, 12, 0.2, 200)
        self.assertAlmostEqual(r["amat"], 4 + 0.05 * (12 + 0.2 * 200))
        self.assertAlmostEqual(r["global_miss_rate"], 0.01)

    def test_l2_filters_memory(self):
        with_l2 = mod.hierarchy(4, 0.05, 12, 0.2, 200)["amat"]
        without_l2 = mod.amat(4, 0.05, 200)["amat"]
        self.assertLess(with_l2, without_l2)

    def test_validation(self):
        with self.assertRaises(mod.MemoryError):
            mod.amat(-1, 0.05, 100)
        with self.assertRaises(mod.MemoryError):
            mod.amat(4, 1.5, 100)
        with self.assertRaises(mod.MemoryError):
            mod.hierarchy(4, -0.1, 12, 0.2, 200)
        with self.assertRaises(mod.MemoryError):
            mod.hierarchy(4, 0.05, 12, 2, 200)


if __name__ == "__main__":
    unittest.main()
