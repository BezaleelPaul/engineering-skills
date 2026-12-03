"""Tests for thermo.py: Gibbs, equilibrium constant and van't Hoff."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "thermo.py"
spec = importlib.util.spec_from_file_location("thermo", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ThermoTests(unittest.TestCase):
    def test_gibbs_definition(self):
        r = mod.gibbs(-100, 0.2, 300)
        self.assertAlmostEqual(r["delta_g_kj"], -100 - 300 * 0.2)

    def test_spontaneity(self):
        self.assertTrue(mod.gibbs(-100, 0.1, 298)["spontaneous"])
        self.assertFalse(mod.gibbs(100, 0.1, 298)["spontaneous"])

    def test_equilibrium_constant_formula(self):
        r = mod.equilibrium_constant(-20, 298.15)
        expected = math.exp(20000 / (mod.R * 298.15))
        self.assertAlmostEqual(r["k"], expected, places=6)

    def test_negative_dg_favours_products(self):
        self.assertEqual(mod.equilibrium_constant(-10, 298)["favoured"], "products")
        self.assertEqual(mod.equilibrium_constant(10, 298)["favoured"], "reactants")

    def test_vant_hoff_endothermic_increases(self):
        r = mod.vant_hoff(1e-3, 50, 298, 350)
        self.assertGreater(r["k2"], r["k1"])
        self.assertTrue(r["increases"])

    def test_vant_hoff_exothermic_decreases(self):
        r = mod.vant_hoff(1e-3, -50, 298, 350)
        self.assertLess(r["k2"], r["k1"])
        self.assertFalse(r["increases"])

    def test_temperature_validation(self):
        with self.assertRaises(mod.ThermoError):
            mod.gibbs(0, 0, 0)
        with self.assertRaises(mod.ThermoError):
            mod.equilibrium_constant(0, -5)

    def test_overflow_rejected(self):
        with self.assertRaises(mod.ThermoError):
            mod.equilibrium_constant(-1000, 100)

    def test_vant_hoff_validation(self):
        with self.assertRaises(mod.ThermoError):
            mod.vant_hoff(0, 10, 300, 350)
        with self.assertRaises(mod.ThermoError):
            mod.vant_hoff(1e-3, 10, 0, 350)


if __name__ == "__main__":
    unittest.main()
