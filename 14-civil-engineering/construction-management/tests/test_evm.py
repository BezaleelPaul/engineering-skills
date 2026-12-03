"""Tests for evm.py: cost and schedule performance, forecast."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "evm.py"
spec = importlib.util.spec_from_file_location("evm", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class EvmTests(unittest.TestCase):
    def test_cpi(self):
        r = mod.evm(1_000_000, 400_000, 350_000, 380_000)
        self.assertAlmostEqual(r["cpi"], 350_000 / 380_000)

    def test_spi(self):
        r = mod.evm(1_000_000, 400_000, 350_000, 380_000)
        self.assertAlmostEqual(r["spi"], 350_000 / 400_000)

    def test_eac(self):
        r = mod.evm(1_000_000, 400_000, 350_000, 380_000)
        self.assertAlmostEqual(r["eac"], 1_000_000 / (350_000 / 380_000))

    def test_variances(self):
        r = mod.evm(1_000_000, 400_000, 350_000, 380_000)
        self.assertAlmostEqual(r["cv"], -30_000)
        self.assertAlmostEqual(r["sv"], -50_000)

    def test_on_budget_schedule(self):
        r = mod.evm(1000, 500, 500, 500)
        self.assertAlmostEqual(r["cpi"], 1.0)
        self.assertAlmostEqual(r["spi"], 1.0)
        self.assertAlmostEqual(r["eac"], 1000)

    def test_validation(self):
        with self.assertRaises(mod.EvmError):
            mod.evm(0, 400, 350, 380)
        with self.assertRaises(mod.EvmError):
            mod.evm(1000, 0, 350, 380)
        with self.assertRaises(mod.EvmError):
            mod.evm(1000, 400, -1, 380)
        with self.assertRaises(mod.EvmError):
            mod.evm(1000, 400, 350, 0)


if __name__ == "__main__":
    unittest.main()
