"""Tests for opamp.py: gains, bandwidth, slew and parsing."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "opamp.py"
spec = importlib.util.spec_from_file_location("opamp", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class OpampTests(unittest.TestCase):
    def test_inverting_gain(self):
        r = mod.gain(10e3, 100e3, "inverting")
        self.assertAlmostEqual(r["gain"], -10.0)

    def test_noninverting_gain(self):
        r = mod.gain(10e3, 100e3, "noninverting")
        self.assertAlmostEqual(r["gain"], 11.0)

    def test_gain_db(self):
        r = mod.gain(10e3, 100e3, "noninverting")
        self.assertAlmostEqual(r["gain_db"], 20.8279, places=3)

    def test_bandwidth_shrinks_with_gain(self):
        r = mod.bandwidth(1e6, 10)
        self.assertAlmostEqual(r["closed_loop_bandwidth"], 1e5)

    def test_slew_limited(self):
        r = mod.slew_check(0.5e6, 3.3, 200e3)
        self.assertFalse(r["ok"])

    def test_slew_ok(self):
        r = mod.slew_check(1e7, 1.0, 100e3)
        self.assertTrue(r["ok"])

    def test_parse_suffixes(self):
        self.assertAlmostEqual(mod.parse_value("10k"), 10e3)
        self.assertAlmostEqual(mod.parse_value("4.7k"), 4700)
        self.assertAlmostEqual(mod.parse_value("1M"), 1e6)
        self.assertAlmostEqual(mod.parse_value("100"), 100)
        with self.assertRaises(mod.OpampError):
            mod.parse_value("10x")

    def test_invalid_inputs(self):
        with self.assertRaises(mod.OpampError):
            mod.gain(0, 1000, "inverting")
        with self.assertRaises(mod.OpampError):
            mod.gain(1000, 1000, "buffer")
        with self.assertRaises(mod.OpampError):
            mod.bandwidth(1e6, 0)
        with self.assertRaises(mod.OpampError):
            mod.slew_check(0, 1, 1)


if __name__ == "__main__":
    unittest.main()
