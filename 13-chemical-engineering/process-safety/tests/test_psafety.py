"""Tests for psafety.py: LOPA frequency reduction and SIL bands."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "psafety.py"
spec = importlib.util.spec_from_file_location("psafety", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SafetyTests(unittest.TestCase):
    def test_lopa_product(self):
        r = mod.lopa(0.1, [0.01, 0.1], 1e-5)
        self.assertAlmostEqual(r["mitigated"], 0.1 * 0.01 * 0.1)

    def test_lopa_gap(self):
        r = mod.lopa(0.1, [0.1], 1e-5)
        self.assertFalse(r["meets"])
        self.assertAlmostEqual(r["gap_factor"], 1e-2 / 1e-5)

    def test_lopa_meets(self):
        r = mod.lopa(0.1, [0.01, 0.01], 1e-5)
        self.assertTrue(r["meets"])

    def test_sil_bands(self):
        self.assertEqual(mod.sil(0.05)["sil"], "SIL1")
        self.assertEqual(mod.sil(0.005)["sil"], "SIL2")
        self.assertEqual(mod.sil(0.0005)["sil"], "SIL3")
        self.assertEqual(mod.sil(0.00005)["sil"], "SIL4")

    def test_no_sil(self):
        self.assertEqual(mod.sil(0.5)["sil"], "none")

    def test_beyond(self):
        self.assertEqual(mod.sil(1e-6)["sil"], "beyond SIL4")

    def test_validation(self):
        with self.assertRaises(mod.SafetyError):
            mod.lopa(0, [0.1], 1e-5)
        with self.assertRaises(mod.SafetyError):
            mod.lopa(0.1, [], 1e-5)
        with self.assertRaises(mod.SafetyError):
            mod.lopa(0.1, [1.5], 1e-5)
        with self.assertRaises(mod.SafetyError):
            mod.sil(0)
        with self.assertRaises(mod.SafetyError):
            mod.sil(2)


if __name__ == "__main__":
    unittest.main()
