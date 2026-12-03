"""Tests for polymer.py: DP, Fox equation and crystallinity."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "polymer.py"
spec = importlib.util.spec_from_file_location("polymer", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PolymerTests(unittest.TestCase):
    def test_degree_of_polymerisation(self):
        self.assertAlmostEqual(mod.degree_of_polymerisation(100000, 104)["dp"],
                               100000 / 104)

    def test_fox_equal_tgs(self):
        r = mod.fox(0.5, 300, 0.5, 300)
        self.assertAlmostEqual(r["tg_k"], 300.0)

    def test_fox_weighted(self):
        r = mod.fox(0.4, 373, 0.6, 243)
        self.assertAlmostEqual(r["tg_k"], 1 / (0.4 / 373 + 0.6 / 243))

    def test_fox_between_limits(self):
        r = mod.fox(0.3, 400, 0.7, 200)["tg_k"]
        self.assertGreater(r, 200)
        self.assertLess(r, 400)

    def test_crystallinity_endpoints(self):
        self.assertAlmostEqual(mod.crystallinity(0.85, 0.85, 1.0)["crystallinity"], 0.0)
        self.assertAlmostEqual(mod.crystallinity(1.0, 0.85, 1.0)["crystallinity"], 1.0)

    def test_crystallinity_midpoint(self):
        r = mod.crystallinity(0.95, 0.85, 1.0)["crystallinity"]
        self.assertAlmostEqual(r, 0.701754, places=5)

    def test_validation(self):
        with self.assertRaises(mod.PolymerError):
            mod.degree_of_polymerisation(0, 104)
        with self.assertRaises(mod.PolymerError):
            mod.fox(0.4, 373, 0.5, 243)
        with self.assertRaises(mod.PolymerError):
            mod.fox(0.4, 0, 0.6, 243)
        with self.assertRaises(mod.PolymerError):
            mod.crystallinity(0.5, 0.85, 1.0)
        with self.assertRaises(mod.PolymerError):
            mod.crystallinity(0.95, 1.0, 0.85)


if __name__ == "__main__":
    unittest.main()
