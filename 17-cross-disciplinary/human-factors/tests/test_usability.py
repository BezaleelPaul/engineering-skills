"""Tests for usability.py: success probability, weakest step and comparison."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "usability.py"
spec = importlib.util.spec_from_file_location("usability", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class UsabilityTests(unittest.TestCase):
    def test_success_product(self):
        r = mod.task_success([0.01, 0.02, 0.005])
        self.assertAlmostEqual(r["success"], 0.99 * 0.98 * 0.995)

    def test_failures_per_1000(self):
        r = mod.task_success([0.1, 0.1])
        self.assertAlmostEqual(r["failures_per_1000"], 190.0, places=1)

    def test_weakest_step(self):
        r = mod.task_success([0.01, 0.2, 0.005])
        self.assertEqual(r["weakest_step"], 2)
        self.assertAlmostEqual(r["weakest_rate"], 0.2)

    def test_compare(self):
        r = mod.compare([0.01, 0.02], [0.005, 0.01])
        self.assertEqual(r["better"], "b")
        self.assertGreater(r["improvement"], 0)

    def test_equal_designs(self):
        self.assertEqual(mod.compare([0.1], [0.1])["better"], "equal")

    def test_validation(self):
        with self.assertRaises(mod.UsabilityError):
            mod.task_success([])
        with self.assertRaises(mod.UsabilityError):
            mod.task_success([1.0])
        with self.assertRaises(mod.UsabilityError):
            mod.task_success([-0.1])
        with self.assertRaises(mod.UsabilityError):
            mod.parse_steps("a,b")


if __name__ == "__main__":
    unittest.main()
