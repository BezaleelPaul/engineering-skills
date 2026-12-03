"""Tests for physical.py: core area and Elmore wire delay."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "physical.py"
spec = importlib.util.spec_from_file_location("physical", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PhysicalTests(unittest.TestCase):
    def test_core_area(self):
        r = mod.area(1_000_000, 1.0, 0.7)
        self.assertAlmostEqual(r["core_area_um2"], 1_000_000 / 0.7)

    def test_side_length(self):
        r = mod.area(1_000_000, 1.0, 0.7)
        self.assertAlmostEqual(r["side_um"], math.sqrt(1_000_000 / 0.7))

    def test_lower_utilisation_larger_area(self):
        dense = mod.area(1e6, 1, 0.9)["core_area_um2"]
        sparse = mod.area(1e6, 1, 0.5)["core_area_um2"]
        self.assertGreater(sparse, dense)

    def test_wire_resistance_and_capacitance(self):
        r = mod.wire(1000, 0.1, 0.2)
        self.assertAlmostEqual(r["resistance_ohm"], 100.0)
        self.assertAlmostEqual(r["capacitance_ff"], 200.0)

    def test_wire_delay(self):
        r = mod.wire(1000, 0.1, 0.2)
        self.assertAlmostEqual(r["delay_ps"], 0.69 * 100 * 200 / 1000)

    def test_longer_wire_quadratic_delay(self):
        short = mod.wire(1000, 0.1, 0.2)["delay_ps"]
        long = mod.wire(2000, 0.1, 0.2)["delay_ps"]
        self.assertAlmostEqual(long, 4 * short)

    def test_validation(self):
        with self.assertRaises(mod.PhysicalError):
            mod.area(0, 1, 0.7)
        with self.assertRaises(mod.PhysicalError):
            mod.area(1, 0, 0.7)
        with self.assertRaises(mod.PhysicalError):
            mod.area(1, 1, 0)
        with self.assertRaises(mod.PhysicalError):
            mod.wire(0, 0.1, 0.2)
        with self.assertRaises(mod.PhysicalError):
            mod.wire(1, 0, 0.2)


if __name__ == "__main__":
    unittest.main()
