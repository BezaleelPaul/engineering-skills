"""Tests for design.py: load combination and RC section."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "design.py"
spec = importlib.util.spec_from_file_location("design", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DesignTests(unittest.TestCase):
    def test_uls_combination(self):
        r = mod.combo(10, 5)
        self.assertAlmostEqual(r["uls"], 1.4 * 10 + 1.6 * 5)

    def test_sls_combination(self):
        self.assertAlmostEqual(mod.combo(10, 5)["sls"], 15)

    def test_rc_k(self):
        r = mod.rc(150, 300, 500, 30, 500)
        self.assertAlmostEqual(r["k"], 150e6 / (30 * 300 * 500 ** 2))

    def test_rc_area(self):
        r = mod.rc(150, 300, 500, 30, 500)
        self.assertAlmostEqual(r["as"], 150e6 / (0.87 * 500 * 0.95 * 500))

    def test_large_moment_needs_compression_steel(self):
        r = mod.rc(600, 300, 500, 30, 500)
        self.assertTrue(r["needs_compression_steel"])

    def test_validation(self):
        with self.assertRaises(mod.DesignError):
            mod.combo(-1, 5)
        with self.assertRaises(mod.DesignError):
            mod.rc(0, 300, 500, 30, 500)
        with self.assertRaises(mod.DesignError):
            mod.rc(150, 0, 500, 30, 500)
        with self.assertRaises(mod.DesignError):
            mod.rc(150, 300, 0, 30, 500)
        with self.assertRaises(mod.DesignError):
            mod.rc(150, 300, 500, 0, 500)


if __name__ == "__main__":
    unittest.main()
