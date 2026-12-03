"""Tests for bus.py: PCIe effective bandwidth and protocol efficiency."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "bus.py"
spec = importlib.util.spec_from_file_location("bus", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BusTests(unittest.TestCase):
    def test_pcie_gen4_x16(self):
        r = mod.pcie(16, 16, "128/130")
        # 16*16 = 256 GT/s, *128/130 /8 = 31.507 GB/s
        self.assertAlmostEqual(r["gbs"], 256 * (128 / 130) / 8)

    def test_efficiency_ratio(self):
        r = mod.pcie(16, 16, "128/130")
        self.assertAlmostEqual(r["efficiency"], 128 / 130)

    def test_lanes_scale(self):
        x8 = mod.pcie(8, 16)["gbs"]
        x16 = mod.pcie(16, 16)["gbs"]
        self.assertAlmostEqual(x16, 2 * x8)

    def test_encoding_64_66(self):
        r = mod.pcie(1, 2.5, "8/10")
        self.assertAlmostEqual(r["gbs"], 2.5 * (8 / 10) / 8)

    def test_effective(self):
        self.assertAlmostEqual(mod.effective(30, 0.1)["effective_gbs"], 27.0)

    def test_validation(self):
        with self.assertRaises(mod.BusError):
            mod.pcie(0, 16)
        with self.assertRaises(mod.BusError):
            mod.pcie(1, 0)
        with self.assertRaises(mod.BusError):
            mod.parse_encoding("130/128")
        with self.assertRaises(mod.BusError):
            mod.parse_encoding("abc")
        with self.assertRaises(mod.BusError):
            mod.effective(0, 0.1)
        with self.assertRaises(mod.BusError):
            mod.effective(10, 1)


if __name__ == "__main__":
    unittest.main()
