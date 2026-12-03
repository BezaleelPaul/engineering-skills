"""Tests for qlearn.py: convergence, detours, determinism and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "qlearn.py"
spec = importlib.util.spec_from_file_location("qlearn", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class QLearnTests(unittest.TestCase):
    def test_open_grid_converges(self):
        rows = mod.parse_grid("S..\n...\n..G")
        r = mod.train(rows, episodes=500, seed=1)
        self.assertTrue(r["reached_goal"])
        self.assertEqual(r["steps"], 4)

    def test_wall_forces_detour(self):
        # the direct route is blocked, so the shortest path is 5, not 3
        rows = mod.parse_grid(".G.\n##.\nS..")
        r = mod.train(rows, episodes=800, seed=1)
        self.assertTrue(r["reached_goal"])
        self.assertEqual(r["steps"], 5)

    def test_tie_break_does_not_stall(self):
        # seed 0 used to follow the first argmax into a wall forever
        rows = mod.parse_grid("S.#\n..#\n..G")
        r = mod.train(rows, episodes=800, seed=0)
        self.assertTrue(r["reached_goal"])
        self.assertEqual(r["steps"], 4)

    def test_value_is_discounted(self):
        rows = mod.parse_grid("S..\n...\n..G")
        r = mod.train(rows, episodes=500, seed=1)
        # reward arrives on the transition into the goal, so value = gamma^(n-1)
        self.assertAlmostEqual(r["start_value"], 0.9 ** 3, places=2)

    def test_increased_epsilon_still_converges(self):
        rows = mod.parse_grid("S.\n.G")
        r = mod.train(rows, episodes=400, epsilon=0.5, seed=2)
        self.assertTrue(r["reached_goal"])

    def test_deterministic(self):
        rows = mod.parse_grid(".G.\n##.\nS..")
        a = mod.train(rows, episodes=300, seed=7)
        b = mod.train(rows, episodes=300, seed=7)
        self.assertEqual(a["path"], b["path"])

    def test_unreachable_goal(self):
        rows = mod.parse_grid("S#\n#G")
        r = mod.train(rows, episodes=100, seed=1)
        self.assertFalse(r["reached_goal"])
        self.assertEqual(r["path"], [])

    def test_parse_escaped_newlines(self):
        self.assertEqual(mod.parse_grid("S.\\n.G"), ["S.", ".G"])

    def test_validation(self):
        with self.assertRaises(mod.QLearnError):
            mod.parse_grid("")
        with self.assertRaises(mod.QLearnError):
            mod.parse_grid("S..\n.G")
        with self.assertRaises(mod.QLearnError):
            mod.train(mod.parse_grid("S.G"), episodes=0)
        with self.assertRaises(mod.QLearnError):
            mod.train(mod.parse_grid("S.G"), alpha=0)
        with self.assertRaises(mod.QLearnError):
            mod.train(mod.parse_grid("..."), episodes=10)


if __name__ == "__main__":
    unittest.main()
