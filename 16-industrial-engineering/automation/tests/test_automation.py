"""Tests for automation.py: utilisation, RMS bound and exact RTA."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "automation.py"
spec = importlib.util.spec_from_file_location("automation", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AutomationTests(unittest.TestCase):
    def test_utilisation(self):
        r = mod.analyze([(1, 0.2), (2, 0.4), (4, 0.5)])
        self.assertAlmostEqual(r["utilisation"], 0.525)

    def test_rm_bound(self):
        r = mod.analyze([(1, 0.2), (2, 0.4), (4, 0.5)])
        self.assertAlmostEqual(r["rm_bound"], 3 * (2 ** (1 / 3) - 1))

    def test_schedulable_by_both(self):
        r = mod.analyze([(1, 0.2), (2, 0.4), (4, 0.5)])
        self.assertTrue(r["schedulable"])
        self.assertTrue(r["schedulable_by_bound"])

    def test_overloaded_not_schedulable(self):
        # task 2 needs 0.7, is preempted twice, and misses its 2-unit deadline
        r = mod.analyze([(1, 0.7), (2, 0.7)])
        self.assertFalse(r["schedulable"])

    def test_bound_fails_but_rta_passes(self):
        r = mod.analyze([(2, 1), (5, 1), (10, 1)])
        self.assertGreater(r["utilisation"], r["rm_bound"])
        self.assertFalse(r["schedulable_by_bound"])
        self.assertTrue(r["schedulable"])

    def test_response_times_monotone(self):
        r = mod.analyze([(2, 1), (5, 1), (10, 1)])
        self.assertEqual(r["response_times"][0], 1)
        self.assertLessEqual(r["response_times"][-1], 10)

    def test_validation(self):
        with self.assertRaises(mod.AutomationError):
            mod.parse_tasks("")
        with self.assertRaises(mod.AutomationError):
            mod.parse_tasks("1")
        with self.assertRaises(mod.AutomationError):
            mod.parse_tasks("0:1")
        with self.assertRaises(mod.AutomationError):
            mod.parse_tasks("1:0")


if __name__ == "__main__":
    unittest.main()
