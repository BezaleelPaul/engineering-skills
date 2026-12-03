"""Tests for spc.py: limits, Cp/Cpk and validation."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "spc.py"
spec = importlib.util.spec_from_file_location("spc", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SpcTests(unittest.TestCase):
    def test_individual_limits(self):
        r = mod.limits(10, 0.2, 5)
        self.assertAlmostEqual(r["individual"][0], 9.4)
        self.assertAlmostEqual(r["individual"][1], 10.6)

    def test_xbar_limits_shrink(self):
        r = mod.limits(10, 0.2, 4)
        self.assertAlmostEqual(r["xbar"][1], 10 + 3 * 0.2 / 2)

    def test_cp_formula(self):
        r = mod.capability(10, 0.15, 10.5, 9.5)
        self.assertAlmostEqual(r["cp"], 1.0 / (6 * 0.15))

    def test_cpk_off_centre(self):
        r = mod.capability(10.2, 0.1, 10.5, 9.5)
        self.assertAlmostEqual(r["cpk"], min((10.5 - 10.2) / 0.3, (10.2 - 9.5) / 0.3))
        self.assertAlmostEqual(r["cpk"], 1.0)

    def test_verdicts(self):
        self.assertEqual(mod.capability(10, 0.1, 10.5, 9.5)["verdict"], "capable")
        self.assertEqual(mod.capability(10, 0.15, 10.5, 9.5)["verdict"], "marginal")
        self.assertEqual(mod.capability(10, 0.4, 10.5, 9.5)["verdict"], "not capable")

    def test_invalid_inputs(self):
        with self.assertRaises(mod.SpcError):
            mod.limits(10, 0, 5)
        with self.assertRaises(mod.SpcError):
            mod.limits(10, 0.1, 0)
        with self.assertRaises(mod.SpcError):
            mod.capability(10, 0.1, 9.5, 10.5)
        with self.assertRaises(mod.SpcError):
            mod.capability(11, 0.1, 10.5, 9.5)

    def test_zero_sigma_rejected(self):
        with self.assertRaises(mod.SpcError):
            mod.capability(10, 0, 10.5, 9.5)


if __name__ == "__main__":
    unittest.main()
