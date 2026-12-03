"""Tests for inductor.py: buck sizing, energy and flux."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "inductor.py"
spec = importlib.util.spec_from_file_location("inductor", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class MagneticTests(unittest.TestCase):
    def test_buck_duty_and_inductance(self):
        r = mod.buck_inductor(24, 12, 100e3, 2, 0.3)
        self.assertAlmostEqual(r["duty"], 0.5)
        self.assertAlmostEqual(r["delta_i"], 0.6)
        self.assertAlmostEqual(r["inductance"], (12 * 0.5) / (0.6 * 100e3))

    def test_peak_current(self):
        r = mod.buck_inductor(24, 12, 100e3, 2, 0.3)
        self.assertAlmostEqual(r["peak_current"], 2.3)

    def test_rms_current(self):
        r = mod.buck_inductor(24, 12, 100e3, 2, 0.3)
        self.assertGreater(r["rms_current"], 2.0)

    def test_vout_above_vin_rejected(self):
        with self.assertRaises(mod.MagneticError):
            mod.buck_inductor(12, 24, 100e3, 1)

    def test_invalid_ripple(self):
        with self.assertRaises(mod.MagneticError):
            mod.buck_inductor(24, 12, 100e3, 1, ripple=1.5)

    def test_energy(self):
        r = mod.energy(100e-6, 3)
        self.assertAlmostEqual(r["energy"], 0.5 * 100e-6 * 9)

    def test_flux_density(self):
        r = mod.flux_density(40, 100e-6, 100e-6, 3)
        self.assertAlmostEqual(r["flux_density"], 0.075)

    def test_invalid_inputs(self):
        with self.assertRaises(mod.MagneticError):
            mod.energy(0, 1)
        with self.assertRaises(mod.MagneticError):
            mod.flux_density(0, 1e-4, 1e-4, 1)
        with self.assertRaises(mod.MagneticError):
            mod.buck_inductor(0, 1, 100e3, 1)


if __name__ == "__main__":
    unittest.main()
