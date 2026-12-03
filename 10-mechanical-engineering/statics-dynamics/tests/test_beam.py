"""Tests for beam.py: textbook formulas and validation."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "beam.py"
spec = importlib.util.spec_from_file_location("beam", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

E = 210e9
I = 8e-6


class BeamTests(unittest.TestCase):
    def test_reactions_and_moment(self):
        r = mod.point_load(4, 2000, E, I)
        self.assertAlmostEqual(r["reaction"], 1000)
        self.assertAlmostEqual(r["max_moment"], 2000)

    def test_deflection_formula(self):
        r = mod.point_load(4, 2000, E, I)
        expected = 2000 * 4 ** 3 / (48 * E * I)
        self.assertAlmostEqual(r["max_deflection"], expected)
        self.assertAlmostEqual(r["max_deflection"], 0.0015873, places=6)

    def test_stress_with_c(self):
        r = mod.point_load(4, 2000, E, I, c=0.1)
        self.assertAlmostEqual(r["bending_stress"], 2000 * 0.1 / I)

    def test_no_c_no_stress(self):
        self.assertIsNone(mod.point_load(4, 2000, E, I)["bending_stress"])

    def test_required_inertia_round_trip(self):
        r = mod.required_inertia(4, 2000, E, 0.005)
        back = mod.point_load(4, 2000, E, r["required_inertia"])
        self.assertAlmostEqual(back["max_deflection"], 0.005)

    def test_invalid_inputs(self):
        with self.assertRaises(mod.BeamError):
            mod.point_load(0, 2000, E, I)
        with self.assertRaises(mod.BeamError):
            mod.point_load(4, 2000, E, I, c=-0.1)
        with self.assertRaises(mod.BeamError):
            mod.required_inertia(4, 2000, E, 0)

    def test_longer_span_deflects_more(self):
        short = mod.point_load(2, 2000, E, I)["max_deflection"]
        long = mod.point_load(4, 2000, E, I)["max_deflection"]
        self.assertAlmostEqual(long / short, 8.0)


if __name__ == "__main__":
    unittest.main()
