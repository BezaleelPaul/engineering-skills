"""Tests for bar.py: exact 1D solution, stress, reaction and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "bar.py"
spec = importlib.util.spec_from_file_location("bar", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BarTests(unittest.TestCase):
    def test_tip_displacement_exact(self):
        r = mod.solve(1.0, 1e-4, 200e9, 1000, 4)
        self.assertAlmostEqual(r["tip_displacement"], 1000 * 1.0 / (1e-4 * 200e9))

    def test_mesh_independent(self):
        exact = mod.solve(2, 5e-4, 70e9, 500, 1)["tip_displacement"]
        for n in (2, 4, 16):
            r = mod.solve(2, 5e-4, 70e9, 500, n)
            self.assertAlmostEqual(r["tip_displacement"], exact)
            self.assertLess(r["relative_error"], 1e-12)

    def test_constant_stress(self):
        r = mod.solve(1, 1e-4, 200e9, 1000, 4)
        self.assertEqual(len(set(round(s, 6) for s in r["stress"])), 1)

    def test_stress_value(self):
        r = mod.solve(1, 1e-4, 200e9, 1000, 4)
        self.assertAlmostEqual(r["stress"][0], 1000 / 1e-4)

    def test_reaction_balances_load(self):
        r = mod.solve(1, 1e-4, 200e9, 1000, 4)
        self.assertAlmostEqual(r["reaction"], -1000.0)

    def test_displacement_increases_linearly(self):
        r = mod.solve(1, 1e-4, 200e9, 1000, 4)
        self.assertAlmostEqual(r["displacement"][2], r["displacement"][4] / 2)

    def test_node_count(self):
        r = mod.solve(1, 1e-4, 200e9, 1000, 4)
        self.assertEqual(r["nodes"], 5)
        self.assertEqual(len(r["displacement"]), 5)

    def test_validation(self):
        with self.assertRaises(mod.FeaError):
            mod.solve(0, 1e-4, 200e9, 1000, 4)
        with self.assertRaises(mod.FeaError):
            mod.solve(1, 0, 200e9, 1000, 4)
        with self.assertRaises(mod.FeaError):
            mod.solve(1, 1e-4, 200e9, 1000, 0)


if __name__ == "__main__":
    unittest.main()
