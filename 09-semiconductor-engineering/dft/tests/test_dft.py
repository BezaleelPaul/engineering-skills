"""Tests for dft.py: scan test time and fault coverage."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "dft.py"
spec = importlib.util.spec_from_file_location("dft", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DftTests(unittest.TestCase):
    def test_cycles_per_pattern(self):
        r = mod.scan(10000, 100, 50e6, 1000)
        self.assertEqual(r["cycles_per_pattern"], 101)

    def test_test_time(self):
        r = mod.scan(10000, 100, 50e6, 1000)
        self.assertAlmostEqual(r["seconds"], 1000 * 101 / 50e6)

    def test_more_chains_less_time(self):
        few = mod.scan(10000, 10, 50e6, 100)["seconds"]
        many = mod.scan(10000, 100, 50e6, 100)["seconds"]
        self.assertLess(many, few)

    def test_ragged_chain_rounds_up(self):
        r = mod.scan(1001, 10, 50e6, 1)
        self.assertEqual(r["cycles_per_pattern"], 102)

    def test_coverage(self):
        r = mod.coverage(9800, 10000)
        self.assertAlmostEqual(r["coverage"], 0.98)
        self.assertEqual(r["undetected"], 200)

    def test_validation(self):
        with self.assertRaises(mod.DftError):
            mod.scan(0, 10, 50e6, 1)
        with self.assertRaises(mod.DftError):
            mod.scan(10, 0, 50e6, 1)
        with self.assertRaises(mod.DftError):
            mod.scan(10, 20, 50e6, 1)
        with self.assertRaises(mod.DftError):
            mod.coverage(-1, 10)
        with self.assertRaises(mod.DftError):
            mod.coverage(11, 10)


if __name__ == "__main__":
    unittest.main()
