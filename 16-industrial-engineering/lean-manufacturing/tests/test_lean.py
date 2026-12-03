"""Tests for lean.py: takt, first-fit line balance and OEE."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "lean.py"
spec = importlib.util.spec_from_file_location("lean", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class LeanTests(unittest.TestCase):
    def test_takt(self):
        self.assertAlmostEqual(mod.takt(480, 240)["takt_min"], 2.0)

    def test_takt_more_demand_less_time(self):
        low = mod.takt(480, 240)["takt_min"]
        high = mod.takt(480, 480)["takt_min"]
        self.assertLess(high, low)

    def test_balance_first_fit(self):
        r = mod.balance([5, 3, 4, 2], 6)
        self.assertEqual(r["stations"], 3)
        self.assertEqual(r["assignment"], [[5.0], [3.0], [4.0, 2.0]])

    def test_balance_idle_and_loss(self):
        r = mod.balance([5, 3, 4, 2], 6)
        self.assertAlmostEqual(r["idle_min"], 4.0)
        self.assertAlmostEqual(r["balance_loss"], 4 / 18)

    def test_balance_perfect(self):
        r = mod.balance([3, 3, 3, 3], 6)
        self.assertEqual(r["stations"], 2)
        self.assertAlmostEqual(r["balance_loss"], 0.0)

    def test_task_exceeds_takt(self):
        with self.assertRaises(mod.LeanError):
            mod.balance([7, 2], 6)

    def test_oee(self):
        r = mod.oee(0.9, 0.95, 0.98)
        self.assertAlmostEqual(r["oee"], 0.9 * 0.95 * 0.98)

    def test_oee_perfect(self):
        self.assertAlmostEqual(mod.oee(1, 1, 1)["oee"], 1.0)

    def test_validation(self):
        with self.assertRaises(mod.LeanError):
            mod.takt(0, 10)
        with self.assertRaises(mod.LeanError):
            mod.takt(10, 0)
        with self.assertRaises(mod.LeanError):
            mod.parse_tasks("")
        with self.assertRaises(mod.LeanError):
            mod.parse_tasks("1,0")
        with self.assertRaises(mod.LeanError):
            mod.oee(1.1, 0.9, 0.9)


if __name__ == "__main__":
    unittest.main()
