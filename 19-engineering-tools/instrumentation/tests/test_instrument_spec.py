"""Tests for instrument_spec.py: error terms, tolerance and validation."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "instrument_spec.py"
spec = importlib.util.spec_from_file_location("instrument_spec", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class InstrumentTests(unittest.TestCase):
    def test_error_terms(self):
        r = mod.budget(reading=4.98, range_=10, accuracy_pct=0.05, counts=3,
                       resolution=0.01)
        self.assertAlmostEqual(r["accuracy_component"], 0.00249)
        self.assertAlmostEqual(r["counts_component"], 0.03)
        expected = math.sqrt(0.00249 ** 2 + 0.03 ** 2 + (0.005 / math.sqrt(3)) ** 2)
        self.assertAlmostEqual(r["total_error"], expected)

    def test_percent_of_reading(self):
        r = mod.budget(5.0, 10, 0.1, 0, 0.01)
        self.assertAlmostEqual(r["error_percent"], 100 * r["total_error"] / 5.0)

    def test_tolerance_pass(self):
        r = mod.budget(5.0, 10, 0.1, 1, 0.01, tolerance_pct=1.0)
        self.assertEqual(r["verdict"], "PASS")

    def test_tolerance_fail(self):
        r = mod.budget(5.0, 10, 0.1, 1, 0.01, tolerance_pct=0.01)
        self.assertEqual(r["verdict"], "FAIL")

    def test_reading_above_range_rejected(self):
        with self.assertRaises(mod.InstrumentError):
            mod.budget(11, 10, 0.1, 1, 0.01)

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(mod.InstrumentError):
            mod.budget(5, 0, 0.1, 1, 0.01)
        with self.assertRaises(mod.InstrumentError):
            mod.budget(5, 10, -0.1, 1, 0.01)

    def test_zero_reading_has_no_percent(self):
        r = mod.budget(0, 10, 0.1, 1, 0.01)
        self.assertIsNone(r["error_percent"])

    def test_compare_picks_lower_error(self):
        a = mod.budget(5, 10, 0.5, 3, 0.01)
        b = mod.budget(5, 10, 0.05, 1, 0.001)
        self.assertEqual(mod.compare(a, b)["better"], "b")


if __name__ == "__main__":
    unittest.main()
