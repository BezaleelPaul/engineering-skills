"""Tests for vision.py: conv geometry, parameter count and IoU."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "vision.py"
spec = importlib.util.spec_from_file_location("vision", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class VisionTests(unittest.TestCase):
    def test_resnet_stem(self):
        r = mod.conv(224, 7, 2, 3)
        self.assertEqual(r["output"], 112)

    def test_same_padding(self):
        r = mod.conv(224, 3, 1, 1)
        self.assertEqual(r["output"], 224)

    def test_no_padding_floor(self):
        r = mod.conv(10, 3, 2, 0)
        self.assertEqual(r["output"], 4)

    def test_dilation_effective_kernel(self):
        r = mod.conv(32, 3, 1, 2, dilation=2)
        self.assertEqual(r["effective_kernel"], 5)
        self.assertEqual(r["output"], 32)

    def test_parameter_count(self):
        r = mod.conv(224, 3, 1, 1, channels=3, filters=64)
        self.assertEqual(r["parameters"], 3 * 3 * 3 * 64 + 64)

    def test_iou_identical(self):
        box = (0, 0, 10, 10)
        self.assertAlmostEqual(mod.iou(box, box)["iou"], 1.0)

    def test_iou_half_overlap(self):
        r = mod.iou((0, 0, 10, 10), (5, 0, 15, 10))
        self.assertAlmostEqual(r["iou"], 50 / 150)

    def test_iou_disjoint(self):
        r = mod.iou((0, 0, 10, 10), (20, 20, 30, 30))
        self.assertEqual(r["iou"], 0.0)

    def test_validation(self):
        with self.assertRaises(mod.VisionError):
            mod.conv(0, 3)
        with self.assertRaises(mod.VisionError):
            mod.conv(2, 5)
        with self.assertRaises(mod.VisionError):
            mod.conv(8, 3, channels=3)
        with self.assertRaises(mod.VisionError):
            mod.parse_box("1,2,3")
        with self.assertRaises(mod.VisionError):
            mod.parse_box("10,0,0,10")
        with self.assertRaises(mod.VisionError):
            mod.iou((0, 0, 0, 0), (0, 0, 0, 0))


if __name__ == "__main__":
    unittest.main()
