"""Tests for cost.py: join costs, index effect and plan choice."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "cost.py"
spec = importlib.util.spec_from_file_location("cost", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CostTests(unittest.TestCase):
    def test_output_rows(self):
        r = mod.join(1000, 10000, 0.01, "hash")
        self.assertAlmostEqual(r["rows"], 100000.0)

    def test_nested_loop_cost(self):
        r = mod.join(1000, 10000, 0.01, "nested")
        self.assertAlmostEqual(r["cost"], 1000 + 1000 * 10000)

    def test_hash_cost(self):
        self.assertAlmostEqual(mod.join(1000, 10000, 0.01, "hash")["cost"], 11000)

    def test_sort_merge_cost(self):
        left, right = 1000, 10000
        expected = (left * math.log2(left) + right * math.log2(right)
                    + left + right)
        self.assertAlmostEqual(mod.join(left, right, 0.01, "merge")["cost"], expected)

    def test_index_reduces_nested_loop(self):
        plain = mod.join(1000, 10000, 0.001, "nested")["cost"]
        indexed = mod.join(1000, 10000, 0.001, "nested", index=True)["cost"]
        self.assertLess(indexed, plain)

    def test_index_wins_on_selective_probe(self):
        r = mod.compare(10, 1_000_000, 0.001, index=True)
        self.assertEqual(r["cheapest"], "nested")

    def test_hash_wins_on_large_equijoin(self):
        r = mod.compare(1000, 10000, 0.01)
        self.assertEqual(r["cheapest"], "hash")

    def test_savings_at_least_one(self):
        self.assertGreaterEqual(mod.compare(100, 100, 0.5)["savings_vs_worst"], 1.0)

    def test_validation(self):
        with self.assertRaises(mod.CostError):
            mod.join(0, 10, 0.1)
        with self.assertRaises(mod.CostError):
            mod.join(10, 10, 0)
        with self.assertRaises(mod.CostError):
            mod.join(10, 10, 1.1)
        with self.assertRaises(mod.CostError):
            mod.join(10, 10, 0.1, "magic")


if __name__ == "__main__":
    unittest.main()
