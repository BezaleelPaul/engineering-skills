"""Tests for transport.py: Dittus-Boelter heat and mass transfer."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "transport.py"
spec = importlib.util.spec_from_file_location("transport", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TransportTests(unittest.TestCase):
    def test_heat_nusselt(self):
        r = mod.heat(10000, 7, 0.6, 0.05)
        self.assertAlmostEqual(r["nusselt"], 0.023 * 10000 ** 0.8 * 7 ** 0.4)

    def test_heat_coefficient(self):
        r = mod.heat(10000, 7, 0.6, 0.05)
        self.assertAlmostEqual(r["h"], r["nusselt"] * 0.6 / 0.05)

    def test_more_re_more_heat_transfer(self):
        low = mod.heat(10000, 7, 0.6, 0.05)["h"]
        high = mod.heat(20000, 7, 0.6, 0.05)["h"]
        self.assertGreater(high, low)

    def test_mass_sherwood(self):
        r = mod.mass(10000, 1000, 0.05, 1e-9)
        self.assertAlmostEqual(r["sherwood"], 0.023 * 10000 ** 0.8 * 1000 ** 0.4)

    def test_mass_coefficient(self):
        r = mod.mass(10000, 1000, 0.05, 1e-9)
        self.assertAlmostEqual(r["kc"], r["sherwood"] * 1e-9 / 0.05)

    def test_validation(self):
        with self.assertRaises(mod.TransportError):
            mod.heat(0, 7, 0.6, 0.05)
        with self.assertRaises(mod.TransportError):
            mod.heat(10000, 0, 0.6, 0.05)
        with self.assertRaises(mod.TransportError):
            mod.heat(10000, 7, 0, 0.05)
        with self.assertRaises(mod.TransportError):
            mod.heat(10000, 7, 0.6, 0)
        with self.assertRaises(mod.TransportError):
            mod.mass(10000, 0, 0.05, 1e-9)
        with self.assertRaises(mod.TransportError):
            mod.mass(10000, 1000, 0.05, 0)


if __name__ == "__main__":
    unittest.main()
