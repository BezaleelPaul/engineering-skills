"""Tests for lattice.py: packing factors, lattice relations and density."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "lattice.py"
spec = importlib.util.spec_from_file_location("lattice", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class LatticeTests(unittest.TestCase):
    def test_packing_factors(self):
        self.assertAlmostEqual(mod.analyse("sc", 0.1, 50)["packing_factor"], 0.5236, places=4)
        self.assertAlmostEqual(mod.analyse("bcc", 0.1, 50)["packing_factor"], 0.6802, places=4)
        self.assertAlmostEqual(mod.analyse("fcc", 0.1, 50)["packing_factor"], 0.7405, places=4)
        self.assertAlmostEqual(mod.analyse("hcp", 0.1, 50)["packing_factor"], 0.7405, places=4)

    def test_lattice_relations(self):
        self.assertAlmostEqual(mod.lattice_parameter("sc", 0.1), 0.2)
        self.assertAlmostEqual(mod.lattice_parameter("bcc", 0.1), 0.4 / math.sqrt(3))
        self.assertAlmostEqual(mod.lattice_parameter("fcc", 0.1), 0.4 / math.sqrt(2))

    def test_copper_density(self):
        # Cu: FCC, r = 0.128 nm, A = 63.55 -> a = 0.362 nm, rho ~ 8.9 g/cm3
        r = mod.analyse("fcc", 0.128, 63.55)
        self.assertAlmostEqual(r["lattice_parameter_nm"], 0.3620, places=3)
        self.assertGreater(r["density_g_cm3"], 8.5)
        self.assertLess(r["density_g_cm3"], 9.3)

    def test_iron_density(self):
        # Fe: BCC, r = 0.124 nm, A = 55.85 -> ~7.9 g/cm3
        r = mod.analyse("bcc", 0.124, 55.85)
        self.assertGreater(r["density_g_cm3"], 7.5)
        self.assertLess(r["density_g_cm3"], 8.3)

    def test_coordination_numbers(self):
        self.assertEqual(mod.analyse("fcc", 0.1, 50)["coordination_number"], 12)
        self.assertEqual(mod.analyse("bcc", 0.1, 50)["coordination_number"], 8)

    def test_invalid_inputs(self):
        with self.assertRaises(mod.LatticeError):
            mod.analyse("diamond", 0.1, 50)
        with self.assertRaises(mod.LatticeError):
            mod.analyse("fcc", 0, 50)
        with self.assertRaises(mod.LatticeError):
            mod.analyse("fcc", 0.1, 0)

    def test_hcp_reports_c_over_a(self):
        self.assertAlmostEqual(mod.analyse("hcp", 0.1, 50)["c_over_a"], 1.633)


if __name__ == "__main__":
    unittest.main()
