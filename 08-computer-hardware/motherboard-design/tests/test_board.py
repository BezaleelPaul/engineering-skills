"""Tests for board.py: VRM phase load and rail budget."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "board.py"
spec = importlib.util.spec_from_file_location("board", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BoardTests(unittest.TestCase):
    def test_phase_current(self):
        r = mod.vrm(1.0, 120, 6, 30, 0.9)
        self.assertAlmostEqual(r["per_phase_current"], 20.0)
        self.assertAlmostEqual(r["margin_per_phase"], 10.0)
        self.assertTrue(r["ok"])

    def test_over_rating(self):
        r = mod.vrm(1.0, 240, 6, 30, 0.9)
        self.assertFalse(r["ok"])
        self.assertLess(r["margin_per_phase"], 0)

    def test_output_and_loss(self):
        r = mod.vrm(1.2, 100, 4, 30, 0.9)
        self.assertAlmostEqual(r["output_watts"], 120.0)
        self.assertAlmostEqual(r["input_watts"], 120 / 0.9)
        self.assertAlmostEqual(r["loss_watts"], 120 * (1 / 0.9 - 1))

    def test_rails_total(self):
        r = mod.rails([(3.3, 2), (5, 3), (12, 10)])
        self.assertAlmostEqual(r["total_watts"], 6.6 + 15 + 120)

    def test_rails_count(self):
        self.assertEqual(mod.rails([(12, 1), (5, 1)])["count"], 2)

    def test_validation(self):
        with self.assertRaises(mod.BoardError):
            mod.vrm(0, 10, 4, 30, 0.9)
        with self.assertRaises(mod.BoardError):
            mod.vrm(1, 10, 0, 30, 0.9)
        with self.assertRaises(mod.BoardError):
            mod.vrm(1, 10, 4, 30, 0)
        with self.assertRaises(mod.BoardError):
            mod.parse_rails("")
        with self.assertRaises(mod.BoardError):
            mod.parse_rails("12")
        with self.assertRaises(mod.BoardError):
            mod.parse_rails("0:5")


if __name__ == "__main__":
    unittest.main()
