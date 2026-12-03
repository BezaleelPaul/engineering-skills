"""Tests for timing.py: setup/hold slack, skew signs and fmax."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "timing.py"
spec = importlib.util.spec_from_file_location("timing", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TimingTests(unittest.TestCase):
    def test_setup_slack(self):
        r = mod.analyze(10, 1, 4, 1)
        self.assertAlmostEqual(r["setup_slack"], 4.0)
        self.assertTrue(r["meets_setup"])

    def test_setup_violation(self):
        r = mod.analyze(5, 1, 4, 1)
        self.assertLess(r["setup_slack"], 0)
        self.assertFalse(r["meets_setup"])

    def test_hold_slack_uses_min_path(self):
        r = mod.analyze(10, 1, 4, 1, thold=0.5, tcomb_min=2)
        self.assertAlmostEqual(r["hold_slack"], 2.5)

    def test_hold_violation(self):
        r = mod.analyze(10, 1, 4, 1, thold=2, tcomb_min=0.5)
        self.assertLess(r["hold_slack"], 0)
        self.assertFalse(r["meets_hold"])

    def test_positive_skew_helps_setup_hurts_hold(self):
        base = mod.analyze(10, 1, 4, 1, thold=0.5, tcomb_min=2)
        skewed = mod.analyze(10, 1, 4, 1, thold=0.5, tcomb_min=2, skew=0.5)
        self.assertGreater(skewed["setup_slack"], base["setup_slack"])
        self.assertLess(skewed["hold_slack"], base["hold_slack"])

    def test_jitter_costs_setup(self):
        base = mod.analyze(10, 1, 4, 1)
        jittered = mod.analyze(10, 1, 4, 1, jitter=0.5)
        self.assertAlmostEqual(jittered["setup_slack"], base["setup_slack"] - 0.5)

    def test_fmax(self):
        r = mod.analyze(10, 1, 4, 1)
        self.assertAlmostEqual(r["fmax_ghz"], 1 / 6)

    def test_validation(self):
        with self.assertRaises(mod.TimingError):
            mod.analyze(0, 1, 4, 1)
        with self.assertRaises(mod.TimingError):
            mod.analyze(10, -1, 4, 1)
        with self.assertRaises(mod.TimingError):
            mod.analyze(10, 1, 4, 1, jitter=-1)


if __name__ == "__main__":
    unittest.main()
