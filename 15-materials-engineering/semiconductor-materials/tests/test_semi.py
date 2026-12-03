"""Tests for semi.py: carrier concentrations, resistivity and depletion width."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "semi.py"
spec = importlib.util.spec_from_file_location("semi", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SemiTests(unittest.TestCase):
    def test_n_type_majority(self):
        r = mod.carriers(1e10, 1e16, "n")
        self.assertAlmostEqual(r["n"], 1e16)
        self.assertAlmostEqual(r["p"], 1e4)

    def test_p_type_majority(self):
        r = mod.carriers(1e10, 1e16, "p")
        self.assertAlmostEqual(r["p"], 1e16)
        self.assertAlmostEqual(r["n"], 1e4)

    def test_mass_action(self):
        r = mod.carriers(1e10, 1e16, "n")
        self.assertAlmostEqual(r["n"] * r["p"], 1e20)

    def test_resistivity_n_type(self):
        r = mod.resistivity(1e16, 1e4, 1350, 480)
        self.assertAlmostEqual(r["conductivity"], mod.Q * (1e16 * 1350 + 1e4 * 480))
        self.assertAlmostEqual(r["resistivity"], 1 / r["conductivity"])

    def test_resistivity_decreases_with_doping(self):
        low = mod.resistivity(1e15, 0, 1350, 480)["resistivity"]
        high = mod.resistivity(1e17, 0, 1350, 480)["resistivity"]
        self.assertGreater(low, high)

    def test_depletion_symmetric(self):
        r = mod.depletion(1e16, 1e16, 0.7)
        self.assertAlmostEqual(r["xn"], r["xp"])

    def test_depletion_order_of_magnitude(self):
        r = mod.depletion(1e16, 1e16, 0.7)
        self.assertAlmostEqual(r["width_um"], 0.4255, places=3)

    def test_depletion_scales_with_voltage(self):
        low = mod.depletion(1e16, 1e16, 0.7)["width"]
        high = mod.depletion(1e16, 1e16, 2.8)["width"]
        self.assertAlmostEqual(high / low, 2.0)

    def test_validation(self):
        with self.assertRaises(mod.SemiError):
            mod.carriers(0, 1e16)
        with self.assertRaises(mod.SemiError):
            mod.carriers(1e10, 1e16, "x")
        with self.assertRaises(mod.SemiError):
            mod.resistivity(0, 0, 1350, 480)
        with self.assertRaises(mod.SemiError):
            mod.depletion(0, 1e16, 0.7)
        with self.assertRaises(mod.SemiError):
            mod.depletion(1e16, 1e16, -1)


if __name__ == "__main__":
    unittest.main()
