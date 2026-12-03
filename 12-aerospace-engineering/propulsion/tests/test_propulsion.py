"""Tests for propulsion.py: thrust, Brayton efficiency and TSFC."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "propulsion.py"
spec = importlib.util.spec_from_file_location("propulsion", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PropulsionTests(unittest.TestCase):
    def test_thrust(self):
        r = mod.thrust(50, 600, 250)
        self.assertAlmostEqual(r["thrust"], 50 * 350)

    def test_static_thrust(self):
        self.assertAlmostEqual(mod.thrust(50, 600)["thrust"], 30000)

    def test_propulsive_efficiency(self):
        r = mod.thrust(10, 500, 250)
        self.assertAlmostEqual(r["propulsive_efficiency"], 2 * 250 / 750)

    def test_brayton(self):
        r = mod.brayton(20, 1.4)
        self.assertAlmostEqual(r["efficiency"], 1 - 20 ** (-0.4 / 1.4))

    def test_higher_ratio_more_efficient(self):
        low = mod.brayton(10)["efficiency"]
        high = mod.brayton(30)["efficiency"]
        self.assertGreater(high, low)

    def test_tsfc(self):
        r = mod.tsfc(20000, 0.5)
        self.assertAlmostEqual(r["tsfc"], 0.5 / 20000)
        self.assertAlmostEqual(r["g_per_kn_s"], 25.0)

    def test_validation(self):
        with self.assertRaises(mod.PropulsionError):
            mod.thrust(0, 600)
        with self.assertRaises(mod.PropulsionError):
            mod.thrust(50, 0)
        with self.assertRaises(mod.PropulsionError):
            mod.brayton(1)
        with self.assertRaises(mod.PropulsionError):
            mod.brayton(20, 2.5)
        with self.assertRaises(mod.PropulsionError):
            mod.tsfc(0, 0.5)


if __name__ == "__main__":
    unittest.main()
