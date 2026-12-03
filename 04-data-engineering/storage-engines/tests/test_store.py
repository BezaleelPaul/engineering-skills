"""Tests for store.py: B-tree levels, LSM amplification, Bloom false positives."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "store.py"
spec = importlib.util.spec_from_file_location("store", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class StoreTests(unittest.TestCase):
    def test_btree_height(self):
        r = mod.btree(1_000_000_000, 100)
        self.assertEqual(r["levels"], 5)
        self.assertEqual(r["reads"], 6)

    def test_btree_single_row(self):
        r = mod.btree(1, 100)
        self.assertEqual(r["levels"], 0)
        self.assertEqual(r["reads"], 1)

    def test_btree_fanout_reduces_height(self):
        low = mod.btree(10**9, 10)["levels"]
        high = mod.btree(10**9, 100)["levels"]
        self.assertGreater(low, high)

    def test_lsm_levels(self):
        r = mod.lsm(10**9, 10**6, 10)
        self.assertEqual(r["levels"], 4)

    def test_lsm_single_level(self):
        r = mod.lsm(1000, 1000, 10)
        self.assertEqual(r["levels"], 1)

    def test_lsm_write_amplification(self):
        r = mod.lsm(10**9, 10**6, 10)
        self.assertAlmostEqual(r["write_amplification"], 10 * 4 / 2)
        self.assertEqual(r["read_amplification"], 4)

    def test_bloom_ten_bits(self):
        r = mod.bloom(1_000_000, bits_per_item=10)
        self.assertAlmostEqual(r["false_positive_rate"], 0.00819, places=5)
        self.assertAlmostEqual(r["optimal_hashes"], 10 * math.log(2))

    def test_bloom_more_bits_fewer_false_positives(self):
        low = mod.bloom(1000, bits_per_item=4)["false_positive_rate"]
        high = mod.bloom(1000, bits_per_item=16)["false_positive_rate"]
        self.assertLess(high, low)

    def test_bloom_explicit_hashes(self):
        auto = mod.bloom(1000, bits_per_item=10)["false_positive_rate"]
        one = mod.bloom(1000, bits_per_item=10, hashes=1)["false_positive_rate"]
        self.assertNotAlmostEqual(auto, one)

    def test_validation(self):
        with self.assertRaises(mod.StoreError):
            mod.btree(0, 100)
        with self.assertRaises(mod.StoreError):
            mod.btree(100, 1)
        with self.assertRaises(mod.StoreError):
            mod.lsm(100, 0, 10)
        with self.assertRaises(mod.StoreError):
            mod.bloom(0)
        with self.assertRaises(mod.StoreError):
            mod.bloom(10, bits=0)


if __name__ == "__main__":
    unittest.main()
