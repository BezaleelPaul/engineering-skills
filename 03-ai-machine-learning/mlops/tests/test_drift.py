"""Tests for drift.py: PSI value, verdict bands, counts and edge bins."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "drift.py"
spec = importlib.util.spec_from_file_location("drift", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DriftTests(unittest.TestCase):
    def test_identical_is_zero(self):
        r = mod.psi([0.25] * 4, [0.25] * 4)
        self.assertAlmostEqual(r["psi"], 0.0)
        self.assertEqual(r["verdict"], "stable")

    def test_hand_computed_value(self):
        r = mod.psi([0.25] * 4, [0.4, 0.2, 0.2, 0.2])
        expected = 0.15 * math.log(1.6) + 3 * (-0.05) * math.log(0.8)
        self.assertAlmostEqual(r["psi"], expected, places=9)

    def test_verdict_bands(self):
        self.assertEqual(mod.psi([0.25] * 4, [0.4, 0.2, 0.2, 0.2])["verdict"],
                         "monitor")
        self.assertEqual(mod.psi([0.5, 0.5], [0.9, 0.1])["verdict"], "drift")

    def test_counts_normalise(self):
        by_counts = mod.psi([250] * 4, [400, 200, 200, 200], counts=True)
        by_props = mod.psi([0.25] * 4, [0.4, 0.2, 0.2, 0.2])
        self.assertAlmostEqual(by_counts["psi"], by_props["psi"])

    def test_empty_bin_is_clamped_and_reported(self):
        r = mod.psi([0.5, 0.5], [1.0, 0.0])
        self.assertEqual(r["clamped_bins"], 1)
        self.assertGreater(r["psi"], 0.25)

    def test_symmetric_contributions(self):
        forward = mod.psi([0.5, 0.5], [0.7, 0.3])["psi"]
        backward = mod.psi([0.7, 0.3], [0.5, 0.5])["psi"]
        self.assertGreaterEqual(forward, 0)
        self.assertGreaterEqual(backward, 0)

    def test_validation(self):
        with self.assertRaises(mod.DriftError):
            mod.psi([0.5, 0.5], [1.0])
        with self.assertRaises(mod.DriftError):
            mod.psi([0.5, 0.5], [0.6, 0.6])
        with self.assertRaises(mod.DriftError):
            mod.psi([-0.1, 1.1], [0.5, 0.5])
        with self.assertRaises(mod.DriftError):
            mod.parse_list("a,b")


if __name__ == "__main__":
    unittest.main()
