"""Tests for trajectory.py: ATE/RPE, offsets and validation."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "trajectory.py"
spec = importlib.util.spec_from_file_location("trajectory", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TrajectoryTests(unittest.TestCase):
    def test_identical_paths(self):
        path = [(0, 0), (1, 0), (2, 0)]
        self.assertAlmostEqual(mod.ate(path, path)["rmse"], 0)
        self.assertAlmostEqual(mod.rpe(path, path)["rmse"], 0)

    def test_constant_offset(self):
        gt = [(0, 0), (1, 0)]
        est = [(0, 1), (1, 1)]
        r = mod.ate(gt, est)
        self.assertAlmostEqual(r["rmse"], 1.0)
        self.assertAlmostEqual(r["max"], 1.0)

    def test_offset_does_not_affect_rpe(self):
        gt = [(0, 0), (1, 0), (2, 0)]
        est = [(0, 5), (1, 5), (2, 5)]
        self.assertAlmostEqual(mod.rpe(gt, est)["rmse"], 0)

    def test_scale_error_detected_by_rpe(self):
        gt = [(0, 0), (1, 0), (2, 0)]
        est = [(0, 0), (1.1, 0), (2.2, 0)]
        self.assertGreater(mod.rpe(gt, est)["rmse"], 0)

    def test_length_mismatch(self):
        with self.assertRaises(mod.TrajectoryError):
            mod.ate([(0, 0)], [(0, 0), (1, 1)])

    def test_rpe_needs_two_poses(self):
        with self.assertRaises(mod.TrajectoryError):
            mod.rpe([(0, 0)], [(0, 0)])

    def test_parse_path(self):
        self.assertEqual(mod.parse_path("0,0;1,2"), [(0.0, 0.0), (1.0, 2.0)])
        with self.assertRaises(mod.TrajectoryError):
            mod.parse_path("0,0;x,2")
        with self.assertRaises(mod.TrajectoryError):
            mod.parse_path("")

    def test_rmse_is_root_mean(self):
        gt = [(0, 0), (0, 0)]
        est = [(3, 0), (4, 0)]
        self.assertAlmostEqual(mod.ate(gt, est)["rmse"], math.sqrt((9 + 16) / 2))


if __name__ == "__main__":
    unittest.main()
