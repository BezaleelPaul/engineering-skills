"""Tests for astar.py: shortest paths, detours, blocking and diagonal costs."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "astar.py"
spec = importlib.util.spec_from_file_location("astar", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AstarTests(unittest.TestCase):
    def test_straight_path(self):
        rows = mod.parse_grid("S..\n...\n..G")
        r = mod.plan(rows)
        self.assertTrue(r["found"])
        self.assertAlmostEqual(r["cost"], 4.0)

    def test_detour_around_wall(self):
        rows = mod.parse_grid("S.#\n..#\n..G")
        r = mod.plan(rows)
        self.assertTrue(r["found"])
        self.assertAlmostEqual(r["cost"], 4.0)
        self.assertNotIn((0, 2), r["path"])
        self.assertNotIn((1, 2), r["path"])

    def test_no_path(self):
        rows = mod.parse_grid("S#\n#G")
        r = mod.plan(rows)
        self.assertFalse(r["found"])

    def test_diagonal_is_cheaper(self):
        rows = mod.parse_grid("S.\n.G")
        straight = mod.plan(rows)["cost"]
        diagonal = mod.plan(rows, diagonal=True)["cost"]
        self.assertAlmostEqual(straight, 2.0)
        self.assertAlmostEqual(diagonal, math.sqrt(2))

    def test_diagonal_respects_blocked_corners(self):
        # the only diagonal route squeezes between two blocked cells
        rows = mod.parse_grid("S#\n#G")
        r = mod.plan(rows, diagonal=True)
        self.assertFalse(r["found"])

    def test_start_equal_goal(self):
        rows = mod.parse_grid("S")
        # no goal
        with self.assertRaises(mod.GridError):
            mod.plan(rows)

    def test_missing_marker(self):
        with self.assertRaises(mod.GridError):
            mod.plan(mod.parse_grid("...\n..."))

    def test_ragged_grid(self):
        with self.assertRaises(mod.GridError):
            mod.parse_grid("S..\n.G")

    def test_path_endpoints(self):
        rows = mod.parse_grid("S.\n.G")
        path = mod.plan(rows)["path"]
        self.assertEqual(path[0], (0, 0))
        self.assertEqual(path[-1], (1, 1))


if __name__ == "__main__":
    unittest.main()
