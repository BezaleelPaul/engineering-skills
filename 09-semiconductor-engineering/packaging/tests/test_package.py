"""Tests for package.py: shear strain and Coffin-Manson life."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "package.py"
spec = importlib.util.spec_from_file_location("package", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PackageTests(unittest.TestCase):
    def test_shear_strain(self):
        r = mod.solder(10, 12e-6, 100, 0.5)
        self.assertAlmostEqual(r["shear_strain"], 10 * 12e-6 * 100 / 0.5)

    def test_larger_dt_less_life(self):
        small = mod.solder(10, 12e-6, 50, 0.5)["cycles_to_failure"]
        large = mod.solder(10, 12e-6, 100, 0.5)["cycles_to_failure"]
        self.assertGreater(small, large)

    def test_shorter_joint_less_life(self):
        tall = mod.solder(10, 12e-6, 100, 1.0)["cycles_to_failure"]
        short = mod.solder(10, 12e-6, 100, 0.3)["cycles_to_failure"]
        self.assertGreater(tall, short)

    def test_life_is_positive(self):
        self.assertGreater(mod.solder(5, 10e-6, 80, 0.4)["cycles_to_failure"], 0)

    def test_validation(self):
        with self.assertRaises(mod.PackageError):
            mod.solder(0, 12e-6, 100, 0.5)
        with self.assertRaises(mod.PackageError):
            mod.solder(10, 0, 100, 0.5)
        with self.assertRaises(mod.PackageError):
            mod.solder(10, 12e-6, 0, 0.5)
        with self.assertRaises(mod.PackageError):
            mod.solder(10, 12e-6, 100, 0)
        with self.assertRaises(mod.PackageError):
            mod.solder(10, 12e-6, 100, 0.5, ef=0)
        with self.assertRaises(mod.PackageError):
            mod.solder(10, 12e-6, 100, 0.5, c=1.5)


if __name__ == "__main__":
    unittest.main()
