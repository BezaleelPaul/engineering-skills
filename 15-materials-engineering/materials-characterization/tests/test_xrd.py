"""Tests for xrd.py: Bragg geometry, cubic spacing and refusals."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "xrd.py"
spec = importlib.util.spec_from_file_location("xrd", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

CU_KA = 1.5406


class XrdTests(unittest.TestCase):
    def test_copper_111_peak(self):
        # Cu FCC a=3.615 A, (111): d=2.087 A, 2theta ~ 43.3 deg with Cu Ka
        d = mod.cubic_d(3.615, (1, 1, 1))
        self.assertAlmostEqual(d, 3.615 / math.sqrt(3), places=6)
        two_theta = mod.two_theta_from_d(CU_KA, d)
        self.assertAlmostEqual(two_theta, 43.36, delta=0.1)

    def test_bragg_round_trip(self):
        d = 2.087
        two_theta = mod.two_theta_from_d(CU_KA, d)
        self.assertAlmostEqual(mod.d_from_bragg(CU_KA, two_theta), d, places=9)

    def test_higher_order_smaller_d(self):
        self.assertLess(mod.cubic_d(3.615, (2, 0, 0)), mod.cubic_d(3.615, (1, 1, 1)))

    def test_parse_hkl(self):
        self.assertEqual(mod.parse_hkl("111"), (1, 1, 1))
        self.assertEqual(mod.parse_hkl("2 0 0"), (2, 0, 0))
        with self.assertRaises(mod.XrdError):
            mod.parse_hkl("11")
        with self.assertRaises(mod.XrdError):
            mod.parse_hkl("abc")

    def test_000_rejected(self):
        with self.assertRaises(mod.XrdError):
            mod.cubic_d(3.615, (0, 0, 0))

    def test_impossible_diffraction_rejected(self):
        with self.assertRaises(mod.XrdError):
            mod.two_theta_from_d(10.0, 4.0)

    def test_invalid_angles(self):
        with self.assertRaises(mod.XrdError):
            mod.d_from_bragg(CU_KA, 0)
        with self.assertRaises(mod.XrdError):
            mod.d_from_bragg(CU_KA, 190)

    def test_invalid_inputs(self):
        with self.assertRaises(mod.XrdError):
            mod.d_from_bragg(0, 30)
        with self.assertRaises(mod.XrdError):
            mod.cubic_d(0, (1, 0, 0))


if __name__ == "__main__":
    unittest.main()
