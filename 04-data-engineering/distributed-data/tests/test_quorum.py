"""Tests for quorum.py: overlap, consistency and failure tolerance."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "quorum.py"
spec = importlib.util.spec_from_file_location("quorum", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class QuorumTests(unittest.TestCase):
    def test_majority_quorums_are_strong(self):
        r = mod.check(3, 2, 2)
        self.assertTrue(r["strong_consistency"])
        self.assertEqual(r["overlap"], 1)

    def test_single_node_quorums_are_not_strong(self):
        r = mod.check(3, 1, 1)
        self.assertFalse(r["strong_consistency"])
        self.assertEqual(r["overlap"], -1)

    def test_two_of_five_does_not_overlap(self):
        r = mod.check(5, 2, 2)
        self.assertFalse(r["strong_consistency"])
        self.assertEqual(r["overlap"], -1)

    def test_failure_tolerance(self):
        r = mod.check(3, 2, 2)
        self.assertEqual(r["tolerated_failures"], 1)

    def test_write_all_tolerates_no_failure(self):
        r = mod.check(3, 1, 3)
        self.assertEqual(r["write_tolerated"], 0)

    def test_availability_percentage(self):
        self.assertAlmostEqual(mod.check(5, 3, 3)["write_availability_percent"], 60.0)

    def test_validation(self):
        with self.assertRaises(mod.QuorumError):
            mod.check(0, 1, 1)
        with self.assertRaises(mod.QuorumError):
            mod.check(3, 0, 1)
        with self.assertRaises(mod.QuorumError):
            mod.check(3, 4, 1)
        with self.assertRaises(mod.QuorumError):
            mod.check(3, 1, 0)


if __name__ == "__main__":
    unittest.main()
