"""Tests for traj.py: exact match, step F1, loops, budget and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "traj.py"
spec = importlib.util.spec_from_file_location("traj", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TrajTests(unittest.TestCase):
    def test_perfect_trajectory(self):
        r = mod.evaluate(["search", "calc", "answer"], ["search", "calc", "answer"])
        self.assertTrue(r["exact_match"])
        self.assertTrue(r["clean"])
        self.assertAlmostEqual(r["f1"], 1.0)

    def test_duplicate_call_costs_precision(self):
        r = mod.evaluate(["search", "calc", "answer"],
                         ["search", "calc", "calc", "answer"])
        self.assertFalse(r["exact_match"])
        self.assertAlmostEqual(r["precision"], 3 / 4)
        self.assertAlmostEqual(r["recall"], 1.0)
        self.assertEqual(r["loops"], 1)

    def test_missing_step_costs_recall(self):
        r = mod.evaluate(["search", "calc", "answer"], ["search", "answer"])
        self.assertAlmostEqual(r["precision"], 1.0)
        self.assertAlmostEqual(r["recall"], 2 / 3)
        self.assertEqual(r["missing_steps"], 1)

    def test_order_insensitive_f1(self):
        r = mod.evaluate(["search", "calc", "answer"], ["answer", "search", "calc"])
        self.assertFalse(r["exact_match"])
        self.assertAlmostEqual(r["f1"], 1.0)

    def test_unexpected_step(self):
        r = mod.evaluate(["search", "answer"], ["search", "delete", "answer"])
        self.assertEqual(r["unexpected_steps"], ["delete"])
        self.assertLess(r["precision"], 1.0)

    def test_budget(self):
        r = mod.evaluate(["search", "answer"], ["search", "answer", "answer"],
                         budget=2)
        self.assertTrue(r["over_budget"])
        self.assertFalse(r["clean"])

    def test_within_budget(self):
        r = mod.evaluate(["search", "answer"], ["search", "answer"], budget=5)
        self.assertFalse(r["over_budget"])

    def test_parse_steps(self):
        self.assertEqual(mod.parse_steps("search, calc ,answer"),
                         ["search", "calc", "answer"])
        with self.assertRaises(mod.TrajError):
            mod.parse_steps(" , ")

    def test_validation(self):
        with self.assertRaises(mod.TrajError):
            mod.evaluate([], ["a"])
        with self.assertRaises(mod.TrajError):
            mod.evaluate(["a"], [])
        with self.assertRaises(mod.TrajError):
            mod.evaluate(["a"], ["a"], budget=-1)


if __name__ == "__main__":
    unittest.main()
