"""Tests for fixed.py: Q-format range, conversion, quantisation and saturation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "fixed.py"
spec = importlib.util.spec_from_file_location("fixed", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class FixedTests(unittest.TestCase):
    def test_q1_15_range(self):
        r = mod.q_format(1, 15)
        self.assertEqual(r["total_bits"], 17)
        self.assertAlmostEqual(r["resolution"], 2 ** -15)
        self.assertAlmostEqual(r["max"], 2 - 2 ** -15)

    def test_convert_half(self):
        r = mod.to_raw(0.5, 1, 15)
        self.assertEqual(r["raw"], 16384)
        self.assertAlmostEqual(r["back"], 0.5)

    def test_convert_one_and_a_half(self):
        r = mod.to_raw(1.5, 1, 15)
        self.assertEqual(r["raw"], 49152)

    def test_quantisation_error_bounded(self):
        r = mod.to_raw(0.1, 1, 15)
        self.assertLessEqual(abs(r["quantisation_error"]), r["resolution"] / 2 + 1e-12)

    def test_overflow_raises(self):
        with self.assertRaises(mod.FixedError):
            mod.to_raw(2.0, 1, 15)
        with self.assertRaises(mod.FixedError):
            mod.to_raw(-2.5, 1, 15)

    def test_saturation(self):
        r = mod.to_raw(3.2, 1, 15, saturate=True)
        self.assertTrue(r["clamped"])
        self.assertAlmostEqual(r["back"], 2 - 2 ** -15)

    def test_raw_to_value(self):
        self.assertAlmostEqual(mod.to_value(49152, 1, 15)["value"], 1.5)

    def test_raw_out_of_range(self):
        with self.assertRaises(mod.FixedError):
            mod.to_value(70000, 1, 15)

    def test_add_overflow_detected(self):
        with self.assertRaises(mod.FixedError):
            mod.add(1.5, 1.0, 1, 15)

    def test_add_in_range(self):
        self.assertAlmostEqual(mod.add(0.5, 0.25, 1, 15)["sum"], 0.75)

    def test_validation(self):
        with self.assertRaises(mod.FixedError):
            mod.q_format(-1, 8)
        with self.assertRaises(mod.FixedError):
            mod.q_format(32, 32)


if __name__ == "__main__":
    unittest.main()
