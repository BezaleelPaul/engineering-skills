"""Tests for or.py: assignment exactness and knapsack DP."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "or.py"
spec = importlib.util.spec_from_file_location("or", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class OrTests(unittest.TestCase):
    def test_assignment_simple(self):
        r = mod.assign(mod.parse_matrix("1,2;3,4"))
        self.assertAlmostEqual(r["total"], 5.0)
        pairs = {(a["row"], a["column"]) for a in r["assignment"]}
        self.assertEqual(pairs, {(1, 1), (2, 2)})

    def test_assignment_three_by_three(self):
        r = mod.assign(mod.parse_matrix("9,2,7;6,4,3;5,8,1"))
        self.assertAlmostEqual(r["total"], 2 + 6 + 1)

    def test_assignment_rectangular(self):
        # 2 rows, 3 columns: choose the best two distinct columns
        r = mod.assign(mod.parse_matrix("1,100,2;100,1,3"))
        self.assertAlmostEqual(r["total"], 2.0)

    def test_knapsack_classic(self):
        items = [(5, 10), (4, 40), (6, 30), (3, 50)]
        r = mod.knapsack(10, items)
        self.assertAlmostEqual(r["value"], 90.0)
        self.assertLessEqual(r["weight"], 10)

    def test_knapsack_zero_capacity(self):
        r = mod.knapsack(0, [(1, 5)])
        self.assertEqual(r["value"], 0)
        self.assertEqual(r["items"], [])

    def test_knapsack_negative_values_not_chosen(self):
        r = mod.knapsack(5, [(5, -1), (2, 3)])
        self.assertAlmostEqual(r["value"], 3.0)

    def test_parse_items(self):
        self.assertEqual(mod.parse_items("5:10,4:40"), [(5, 10.0), (4, 40.0)])

    def test_validation(self):
        with self.assertRaises(mod.OrError):
            mod.parse_matrix("")
        with self.assertRaises(mod.OrError):
            mod.parse_matrix("1,2;3")
        with self.assertRaises(mod.OrError):
            mod.assign(mod.parse_matrix("1,2;3,4;5,6;7,8;9,10;11,12;13,14;15,16;17,18"))
        with self.assertRaises(mod.OrError):
            mod.parse_items("x")
        with self.assertRaises(mod.OrError):
            mod.knapsack(5, [(0, 1)])
        with self.assertRaises(mod.OrError):
            mod.knapsack(-1, [(1, 1)])


if __name__ == "__main__":
    unittest.main()
