"""Tests for discrete.py: exact integer results and rejection paths."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "discrete.py"
spec = importlib.util.spec_from_file_location("discrete", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DiscreteTests(unittest.TestCase):
    def test_gcd(self):
        self.assertEqual(mod.gcd(48, 18), 6)
        self.assertEqual(mod.gcd(17, 5), 1)
        self.assertEqual(mod.gcd(0, 9), 9)

    def test_lcm(self):
        self.assertEqual(mod.lcm(4, 6), 12)
        self.assertEqual(mod.lcm(0, 5), 0)

    def test_modpow(self):
        self.assertEqual(mod.modpow(2, 10, 1000), 24)
        self.assertEqual(mod.modpow(3, 0, 7), 1)
        self.assertEqual(mod.modpow(2, 10, 1024), 0)

    def test_modinv(self):
        self.assertEqual(mod.modinv(3, 11), 4)
        self.assertEqual((3 * 4) % 11, 1)
        self.assertEqual(mod.modinv(1, 7), 1)

    def test_modinv_rejects_non_coprime(self):
        with self.assertRaises(mod.DiscreteError):
            mod.modinv(6, 9)

    def test_binom(self):
        self.assertEqual(mod.binom(10, 3), 120)
        self.assertEqual(mod.binom(5, 0), 1)
        self.assertEqual(mod.binom(5, 6), 0)

    def test_binom_rejects_negative(self):
        with self.assertRaises(mod.DiscreteError):
            mod.binom(-1, 2)

    def test_counts(self):
        c = mod.counts(5)
        self.assertEqual(c["subsets"], 32)
        self.assertEqual(c["pairs"], 10)
        self.assertEqual(c["permutations"], 120)

    def test_counts_rejects_large(self):
        with self.assertRaises(mod.DiscreteError):
            mod.counts(65)

    def test_modulus_validation(self):
        with self.assertRaises(mod.DiscreteError):
            mod.modpow(2, 3, 0)
        with self.assertRaises(mod.DiscreteError):
            mod.modinv(2, 1)


if __name__ == "__main__":
    unittest.main()
