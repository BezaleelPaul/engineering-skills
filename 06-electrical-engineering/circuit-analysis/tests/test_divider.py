"""Tests for divider.py against hand-calculated values."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "divider.py"
spec = importlib.util.spec_from_file_location("divider", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DividerTests(unittest.TestCase):
    def test_equal_resistors_halve_voltage(self):
        d = mod.divider(5.0, 1000, 1000)
        self.assertAlmostEqual(d["vout"], 2.5, places=9)
        self.assertAlmostEqual(d["current"], 2.5e-3, places=9)

    def test_12v_to_3v3_ratio(self):
        d = mod.divider(12.0, 10000, 3750)
        self.assertAlmostEqual(d["vout"], 3.2727, places=3)

    def test_solve_round_trip(self):
        r2 = mod.solve_r2(12.0, 3.3, 10000)
        self.assertAlmostEqual(mod.divider(12.0, 10000, r2)["vout"], 3.3, places=9)

    def test_solve_rejects_impossible_output(self):
        with self.assertRaises(ValueError):
            mod.solve_r2(5.0, 6.0, 1000)

    def test_worst_case_bounds_nominal(self):
        lo, hi = mod.worst_case(12.0, 10000, 2200, 0.01)
        nominal = mod.divider(12.0, 10000, 2200)["vout"]
        self.assertLess(lo, nominal)
        self.assertGreater(hi, nominal)
        self.assertLess(hi - lo, 0.1 * nominal)

    def test_rc_one_tau(self):
        r = mod.rc_step(5.0, 1000, 1e-6, 1e-3)
        self.assertAlmostEqual(r["tau"], 1e-3, places=12)
        self.assertAlmostEqual(r["vc"], 5.0 * (1 - math.exp(-1)), places=9)
        self.assertAlmostEqual(r["percent"], 63.212, places=2)

    def test_rc_rejects_negative_time(self):
        with self.assertRaises(ValueError):
            mod.rc_step(5.0, 1000, 1e-6, -1)


if __name__ == "__main__":
    unittest.main()
