"""Tests for quantities.py: dimensional identities and conversions."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "quantities.py"
spec = importlib.util.spec_from_file_location("quantities", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DimensionTests(unittest.TestCase):
    def test_force_identity(self):
        self.assertTrue(mod.verify("kg*m/s^2", "N"))

    def test_energy_identity(self):
        self.assertTrue(mod.verify("N*m", "J"))
        self.assertTrue(mod.verify("kg*m^2/s^2", "J"))

    def test_power_identity(self):
        self.assertTrue(mod.verify("J/s", "W"))
        self.assertTrue(mod.verify("V*A", "W"))

    def test_charge_and_capacitance(self):
        self.assertTrue(mod.verify("A*s", "C"))
        self.assertTrue(mod.verify("C/V", "F"))
        self.assertTrue(mod.verify("V/A", "ohm"))

    def test_field_and_flux(self):
        self.assertTrue(mod.verify("Wb/m^2", "T"))
        self.assertTrue(mod.verify("V*s", "Wb"))

    def test_mismatch_detected(self):
        self.assertFalse(mod.verify("J", "W"))
        self.assertFalse(mod.verify("m", "m^2"))

    def test_unknown_unit_rejected(self):
        with self.assertRaises(mod.UnitError):
            mod.parse("furlong/s")

    def test_malformed_expression_rejected(self):
        with self.assertRaises(mod.UnitError):
            mod.parse("/s")

    def test_describe(self):
        self.assertEqual(mod.describe(mod.parse("V")[1]), "kg*m^2*s^-3*A^-1")


class ConversionTests(unittest.TestCase):
    def test_ev_to_joule(self):
        self.assertAlmostEqual(mod.convert(1, "eV", "J"), 1.602176634e-19, places=25)

    def test_kwh_to_joule(self):
        self.assertAlmostEqual(mod.convert(1, "kWh", "J"), 3.6e6)

    def test_hp_to_watt(self):
        self.assertAlmostEqual(mod.convert(1, "hp", "W"), 745.6998715822702)

    def test_mm_to_m(self):
        self.assertAlmostEqual(mod.convert(25.4, "mm", "in"), 1.0)

    def test_incompatible_conversion_rejected(self):
        with self.assertRaises(mod.UnitError):
            mod.convert(1, "J", "W")

    def test_pressure_conversion(self):
        self.assertAlmostEqual(mod.convert(1, "atm", "Pa"), 101325.0)


if __name__ == "__main__":
    unittest.main()
