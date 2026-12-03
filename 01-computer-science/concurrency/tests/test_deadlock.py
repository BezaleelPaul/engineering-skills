"""Tests for deadlock.py: inversions detected, consistent order safe."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "deadlock.py"
spec = importlib.util.spec_from_file_location("deadlock", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DeadlockTests(unittest.TestCase):
    def test_two_lock_inversion(self):
        result = mod.check({"A": ["L1", "L2"], "B": ["L2", "L1"]})
        self.assertTrue(result["deadlock"])
        self.assertEqual(len(result["cycles"]), 1)
        self.assertEqual(set(result["cycles"][0][:-1]), {"L1", "L2"})

    def test_consistent_order_is_safe(self):
        result = mod.check({"A": ["L1", "L2"], "B": ["L1", "L2"]})
        self.assertFalse(result["deadlock"])

    def test_three_thread_cycle(self):
        result = mod.check({"A": ["L1", "L2"], "B": ["L2", "L3"], "C": ["L3", "L1"]})
        self.assertTrue(result["deadlock"])
        self.assertEqual(set(result["cycles"][0][:-1]), {"L1", "L2", "L3"})

    def test_single_lock_is_safe(self):
        result = mod.check({"A": ["L1"], "B": ["L1"]})
        self.assertFalse(result["deadlock"])

    def test_empty_thread_rejected(self):
        with self.assertRaises(mod.LockError):
            mod.check({})

    def test_duplicate_locks_ignored(self):
        result = mod.check({"A": ["L1", "L1", "L2"]})
        self.assertEqual(result["edges"]["L1"], ["L2"])
        self.assertFalse(result["deadlock"])

    def test_edges_reported(self):
        result = mod.check({"A": ["L1", "L2"]})
        self.assertEqual(result["edges"], {"L1": ["L2"], "L2": []})


if __name__ == "__main__":
    unittest.main()
