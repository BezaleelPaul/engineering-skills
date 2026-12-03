"""Tests for mcu.py: PWM frequency/resolution and ADC conversion."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "mcu.py"
spec = importlib.util.spec_from_file_location("mcu", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class McuTests(unittest.TestCase):
    def test_pwm_frequency(self):
        r = mod.pwm(72e6, 72, 999)
        self.assertAlmostEqual(r["frequency"], 1000.0)

    def test_pwm_resolution(self):
        r = mod.pwm(72e6, 72, 999)
        self.assertEqual(r["steps"], 1000)
        self.assertAlmostEqual(r["resolution_bits"], math.log2(1000))

    def test_pwm_duty_step(self):
        r = mod.pwm(1e6, 1, 9)
        self.assertAlmostEqual(r["duty_step_percent"], 10.0)

    def test_adc_code_to_volts(self):
        r = mod.adc(3.3, 12, raw=2048)
        self.assertAlmostEqual(r["volts"], 2048 * 3.3 / 4096)

    def test_adc_max_code(self):
        r = mod.adc(3.3, 12, raw=4095)
        self.assertAlmostEqual(r["volts"], 4095 * 3.3 / 4096)

    def test_adc_volts_to_code(self):
        r = mod.adc(3.3, 12, volts=1.65)
        self.assertEqual(r["code"], 2048)

    def test_validation(self):
        with self.assertRaises(mod.McuError):
            mod.pwm(0, 1, 1)
        with self.assertRaises(mod.McuError):
            mod.adc(3.3, 12, raw=5000)
        with self.assertRaises(mod.McuError):
            mod.adc(3.3, 12, volts=5)
        with self.assertRaises(mod.McuError):
            mod.adc(3.3, 12)


if __name__ == "__main__":
    unittest.main()
