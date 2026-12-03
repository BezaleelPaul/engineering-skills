"""Tests for fatigue.py: S-N life, Miner damage and refusals."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "fatigue.py"
spec = importlib.util.spec_from_file_location("fatigue", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class FatigueTests(unittest.TestCase):
    def test_sn_formula(self):
        r = mod.cycles_to_failure(200, 900, -0.1)
        expected = 0.5 * (200 / 900) ** (1 / -0.1)
        self.assertAlmostEqual(r["cycles"], expected)

    def test_higher_amplitude_shortens_life(self):
        low = mod.cycles_to_failure(150, 900, -0.1)["cycles"]
        high = mod.cycles_to_failure(300, 900, -0.1)["cycles"]
        self.assertLess(high, low)

    def test_reversals_are_twice_cycles(self):
        r = mod.cycles_to_failure(200, 900, -0.1)
        self.assertAlmostEqual(r["reversals"], 2 * r["cycles"])

    def test_positive_exponent_rejected(self):
        with self.assertRaises(mod.FatigueError):
            mod.cycles_to_failure(200, 900, 0.1)

    def test_miner_sums_damage(self):
        r = mod.miners_rule([(10000, 200000), (5000, 50000)])
        self.assertAlmostEqual(r["damage"], 0.05 + 0.1)

    def test_miner_failure_threshold(self):
        r = mod.miners_rule([(100000, 100000)])
        self.assertTrue(r["failed"])
        self.assertEqual(r["remaining_fraction"], 0.0)

    def test_miner_custom_limit(self):
        r = mod.miners_rule([(50000, 100000)], limit=0.4)
        self.assertTrue(r["failed"])

    def test_invalid_blocks(self):
        with self.assertRaises(mod.FatigueError):
            mod.miners_rule([])
        with self.assertRaises(mod.FatigueError):
            mod.miners_rule([(10, 0)])
        with self.assertRaises(mod.FatigueError):
            mod.miners_rule([(-1, 100)])

    def test_parse_block(self):
        self.assertEqual(mod.parse_block("10:20"), (10.0, 20.0))
        with self.assertRaises(mod.FatigueError):
            mod.parse_block("10")

    def test_zero_amplitude_rejected(self):
        with self.assertRaises(mod.FatigueError):
            mod.cycles_to_failure(0, 900, -0.1)


if __name__ == "__main__":
    unittest.main()
