"""Tests for sim.py: validation, determinism and agreement with M/M/1."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "sim.py"
spec = importlib.util.spec_from_file_location("sim", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SimTests(unittest.TestCase):
    def test_theory_values(self):
        r = mod.queue(0.8, 1.0, customers=100)
        self.assertAlmostEqual(r["theory_wait"], 4.0)
        self.assertAlmostEqual(r["theory_response"], 5.0)
        self.assertAlmostEqual(r["theory_queue_length"], 4.0)

    def test_simulation_matches_theory(self):
        r = mod.queue(0.8, 1.0, customers=50000, seed=1)
        self.assertLess(abs(r["mean_wait"] - r["theory_wait"])
                        / r["theory_wait"], 0.10)

    def test_utilisation_matches_rho(self):
        r = mod.queue(0.8, 1.0, customers=50000, seed=1)
        self.assertLess(abs(r["utilisation"] - 0.8), 0.03)

    def test_deterministic(self):
        a = mod.queue(0.7, 1.0, customers=5000, seed=3)
        b = mod.queue(0.7, 1.0, customers=5000, seed=3)
        self.assertEqual(a["mean_wait"], b["mean_wait"])

    def test_different_seed_differs(self):
        a = mod.queue(0.7, 1.0, customers=5000, seed=3)
        b = mod.queue(0.7, 1.0, customers=5000, seed=4)
        self.assertNotEqual(a["mean_wait"], b["mean_wait"])

    def test_low_load_short_wait(self):
        r = mod.queue(0.1, 1.0, customers=10000, seed=1)
        self.assertLess(r["mean_wait"], 0.2)

    def test_validation(self):
        with self.assertRaises(mod.SimError):
            mod.queue(0, 1.0)
        with self.assertRaises(mod.SimError):
            mod.queue(1.0, 1.0)
        with self.assertRaises(mod.SimError):
            mod.queue(1.5, 1.0)
        with self.assertRaises(mod.SimError):
            mod.queue(0.5, 1.0, customers=0)


if __name__ == "__main__":
    unittest.main()
