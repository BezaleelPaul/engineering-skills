"""Tests for reactor.py: CSTR/PFR volumes and conversions."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "reactor.py"
spec = importlib.util.spec_from_file_location("reactor", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ReactorTests(unittest.TestCase):
    def test_cstr_volume(self):
        r = mod.volume(1, 0.5, 0.9)
        self.assertAlmostEqual(r["cstr"], 0.9 / (0.5 * 0.1))

    def test_pfr_volume(self):
        r = mod.volume(1, 0.5, 0.9)
        self.assertAlmostEqual(r["pfr"], -1 / 0.5 * math.log(0.1))

    def test_pfr_smaller_than_cstr(self):
        r = mod.volume(1, 0.5, 0.9)
        self.assertGreater(r["ratio"], 1)

    def test_conversion_cstr(self):
        self.assertAlmostEqual(mod.conversion(2, "cstr")["conversion"], 2 / 3)

    def test_conversion_pfr(self):
        self.assertAlmostEqual(mod.conversion(2, "pfr")["conversion"],
                               1 - math.exp(-2))

    def test_high_da_approaches_one(self):
        self.assertGreater(mod.conversion(100, "pfr")["conversion"], 0.99)

    def test_validation(self):
        with self.assertRaises(mod.ReactorError):
            mod.volume(0, 1, 0.5)
        with self.assertRaises(mod.ReactorError):
            mod.volume(1, 0, 0.5)
        with self.assertRaises(mod.ReactorError):
            mod.volume(1, 1, 1)
        with self.assertRaises(mod.ReactorError):
            mod.conversion(0)
        with self.assertRaises(mod.ReactorError):
            mod.conversion(1, "batch")


if __name__ == "__main__":
    unittest.main()
