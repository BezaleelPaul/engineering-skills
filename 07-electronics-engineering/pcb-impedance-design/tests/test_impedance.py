"""Tests for impedance.py: known stackups and round-trip width solving."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "impedance.py"
spec = importlib.util.spec_from_file_location("impedance", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

H, T, ER = 1.6, 0.035, 4.3


class ImpedanceTests(unittest.TestCase):
    def test_microstrip_50_ohm_ballpark(self):
        # 3.0 mm trace on 1.6 mm FR-4 is ~50 ohm in the IPC-2141 approximation
        z0 = mod.microstrip_z0(3.0, H, T, ER)
        self.assertGreater(z0, 45)
        self.assertLess(z0, 55)

    def test_wider_trace_lowers_impedance(self):
        narrow = mod.microstrip_z0(0.2, H, T, ER)
        wide = mod.microstrip_z0(1.0, H, T, ER)
        self.assertGreater(narrow, wide)

    def test_stripline_in_range(self):
        z0 = mod.stripline_z0(0.3, 0.8, T, ER)
        self.assertGreater(z0, 40)
        self.assertLess(z0, 90)

    def test_width_round_trip(self):
        w = mod.width_for(50.0, H, T, ER, "microstrip")
        self.assertAlmostEqual(mod.microstrip_z0(w, H, T, ER), 50.0, delta=0.5)

    def test_stripline_width_round_trip(self):
        w = mod.width_for(55.0, 0.8, T, ER, "stripline")
        self.assertAlmostEqual(mod.stripline_z0(w, 0.8, T, ER), 55.0, delta=0.5)

    def test_invalid_stackup_rejected(self):
        with self.assertRaises(ValueError):
            mod.microstrip_z0(0.3, 0.0, T, ER)
        with self.assertRaises(ValueError):
            mod.width_for(-50, H, T, ER, "microstrip")


if __name__ == "__main__":
    unittest.main()
