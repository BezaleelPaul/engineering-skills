"""Tests for stream.py: watermarks, lateness, windows and lag."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "stream.py"
spec = importlib.util.spec_from_file_location("stream", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class StreamTests(unittest.TestCase):
    def test_watermark(self):
        r = mod.watermark(100, 5)
        self.assertEqual(r["watermark"], 95)

    def test_event_before_watermark_is_late(self):
        self.assertTrue(mod.late(90, 95)["late"])

    def test_event_at_watermark_is_on_time(self):
        self.assertFalse(mod.late(95, 95)["late"])

    def test_lateness_amount(self):
        self.assertEqual(mod.late(80, 95)["seconds_late"], 15)

    def test_tumbling_window(self):
        r = mod.windows(17, 10, 10)
        self.assertEqual(r["windows"], [[10, 20]])

    def test_sliding_window_multiple(self):
        r = mod.windows(17, 10, 5)
        self.assertEqual(r["windows"], [[10, 20], [15, 25]])

    def test_window_boundary_is_half_open(self):
        # ts 20 belongs to [20,30), not [10,20)
        r = mod.windows(20, 10, 10)
        self.assertEqual(r["windows"], [[20, 30]])

    def test_lag_and_drain(self):
        r = mod.lag(10000, 9500, 100)
        self.assertEqual(r["lag"], 500)
        self.assertAlmostEqual(r["drain_seconds"], 5.0)

    def test_lag_never_negative_drain(self):
        self.assertEqual(mod.lag(100, 150, 10)["drain_seconds"], 0.0)

    def test_validation(self):
        with self.assertRaises(mod.StreamError):
            mod.watermark(100, -1)
        with self.assertRaises(mod.StreamError):
            mod.windows(1, 0, 1)
        with self.assertRaises(mod.StreamError):
            mod.lag(-1, 0)
        with self.assertRaises(mod.StreamError):
            mod.lag(10, 5, 0)


if __name__ == "__main__":
    unittest.main()
