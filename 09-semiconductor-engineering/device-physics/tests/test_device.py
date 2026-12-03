"""Tests for device.py: MOSFET regions, transconductance and subthreshold."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "device.py"
spec = importlib.util.spec_from_file_location("device", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DeviceTests(unittest.TestCase):
    def test_cutoff(self):
        r = mod.mos(0.3, 0.5, 1e-3, 1.0)
        self.assertEqual(r["id"], 0.0)
        self.assertEqual(r["region"], "cutoff")

    def test_saturation(self):
        r = mod.mos(2.0, 0.5, 1e-3, 2.0)
        self.assertEqual(r["region"], "saturation")
        self.assertAlmostEqual(r["id"], 0.5 * 1e-3 * 1.5 ** 2)

    def test_linear(self):
        r = mod.mos(1.0, 0.5, 1e-3, 0.2)
        self.assertEqual(r["region"], "linear")
        self.assertAlmostEqual(r["id"], 1e-3 * (0.5 * 0.2 - 0.2 ** 2 / 2))

    def test_saturation_gm(self):
        r = mod.mos(2.0, 0.5, 1e-3, 2.0)
        self.assertAlmostEqual(r["gm"], 1e-3 * 1.5)

    def test_channel_length_modulation_raises_current(self):
        base = mod.mos(2.0, 0.5, 1e-3, 2.0)["id"]
        modded = mod.mos(2.0, 0.5, 1e-3, 2.0, lam=0.1)["id"]
        self.assertGreater(modded, base)

    def test_subthreshold_swing(self):
        r = mod.subthreshold(1.0)
        self.assertAlmostEqual(r["swing_mv_per_decade"], 59.16, places=1)

    def test_higher_ideality_worse_swing(self):
        self.assertGreater(mod.subthreshold(1.5)["swing_mv_per_decade"],
                           mod.subthreshold(1.0)["swing_mv_per_decade"])

    def test_validation(self):
        with self.assertRaises(mod.DeviceError):
            mod.mos(1, 0.5, 0, 1)
        with self.assertRaises(mod.DeviceError):
            mod.mos(1, 0.5, 1e-3, 1, lam=-0.1)
        with self.assertRaises(mod.DeviceError):
            mod.subthreshold(0.8)
        with self.assertRaises(mod.DeviceError):
            mod.subthreshold(1.0, temp_c=-300)


if __name__ == "__main__":
    unittest.main()
