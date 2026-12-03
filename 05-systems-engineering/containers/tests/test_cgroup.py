"""Tests for cgroup.py: CPU quota, memory headroom and PID limits."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "cgroup.py"
spec = importlib.util.spec_from_file_location("cgroup", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CgroupTests(unittest.TestCase):
    def test_half_cpu(self):
        r = mod.cpu(50000, 100000)
        self.assertAlmostEqual(r["cpus"], 0.5)
        self.assertTrue(r["throttled"])

    def test_full_cpu_not_throttled(self):
        self.assertFalse(mod.cpu(100000, 100000)["throttled"])

    def test_percent_of_host(self):
        r = mod.cpu(200000, 100000, host_cpus=4)
        self.assertAlmostEqual(r["cpus"], 2.0)
        self.assertAlmostEqual(r["percent_of_host"], 50.0)

    def test_memory_headroom(self):
        r = mod.memory(512, 400)
        self.assertAlmostEqual(r["headroom_mb"], 112)
        self.assertFalse(r["over_limit"])

    def test_memory_over_limit(self):
        r = mod.memory(512, 600)
        self.assertTrue(r["over_limit"])
        self.assertLess(r["headroom_mb"], 0)

    def test_memory_near_limit(self):
        self.assertTrue(mod.memory(100, 95)["near_limit"])

    def test_pids_exhausted(self):
        r = mod.pids(100, 100)
        self.assertTrue(r["exhausted"])
        self.assertEqual(r["headroom"], 0)

    def test_pids_near_limit(self):
        self.assertTrue(mod.pids(100, 92)["near_limit"])

    def test_validation(self):
        with self.assertRaises(mod.CgroupError):
            mod.cpu(0, 100000)
        with self.assertRaises(mod.CgroupError):
            mod.cpu(100000, 0)
        with self.assertRaises(mod.CgroupError):
            mod.cpu(100000, 100000, host_cpus=0)
        with self.assertRaises(mod.CgroupError):
            mod.memory(0, 10)
        with self.assertRaises(mod.CgroupError):
            mod.pids(0, 0)


if __name__ == "__main__":
    unittest.main()
