"""Tests for arm.py: forward/inverse kinematics and reachability."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "arm.py"
spec = importlib.util.spec_from_file_location("arm", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class KinematicsTests(unittest.TestCase):
    def test_fully_extended(self):
        r = mod.fk(1, 1, 0, 0)
        self.assertAlmostEqual(r["x"], 2)

    def test_right_angle(self):
        r = mod.fk(1, 1, 0, 90)
        self.assertAlmostEqual(r["x"], 1)
        self.assertAlmostEqual(r["y"], 1)

    def test_ik_round_trip(self):
        target = mod.fk(1, 0.5, 30, 45)
        r = mod.ik(1, 0.5, target["x"], target["y"])
        match = False
        for sol in r["solutions"]:
            back = mod.fk(1, 0.5, sol["t1"], sol["t2"])
            if abs(back["x"] - target["x"]) < 1e-9 and abs(back["y"] - target["y"]) < 1e-9:
                match = True
        self.assertTrue(match)

    def test_two_solutions(self):
        r = mod.ik(1, 1, 1, 0.5)
        self.assertEqual(len(r["solutions"]), 2)

    def test_unreachable(self):
        with self.assertRaises(mod.KinematicsError):
            mod.ik(1, 1, 5, 0)

    def test_inner_unreachable(self):
        # link lengths differ, so points closer than |l1 - l2| are unreachable
        with self.assertRaises(mod.KinematicsError):
            mod.ik(2, 1, 0.5, 0)

    def test_validation(self):
        with self.assertRaises(mod.KinematicsError):
            mod.fk(0, 1, 0, 0)
        with self.assertRaises(mod.KinematicsError):
            mod.ik(1, 0, 1, 1)


if __name__ == "__main__":
    unittest.main()
