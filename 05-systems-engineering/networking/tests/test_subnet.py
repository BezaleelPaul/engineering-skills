"""Tests for subnet.py: host counts, overlap, splitting and VLSM allocation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "subnet.py"
spec = importlib.util.spec_from_file_location("subnet", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class InfoTests(unittest.TestCase):
    def test_slash_24(self):
        data = mod.info("192.168.1.10/24")
        self.assertEqual(data["network"], "192.168.1.0")
        self.assertEqual(data["broadcast"], "192.168.1.255")
        self.assertEqual(data["usable"], 254)
        self.assertEqual(data["first"], "192.168.1.1")
        self.assertEqual(data["last"], "192.168.1.254")

    def test_slash_30_has_two_hosts(self):
        data = mod.info("10.0.0.0/30")
        self.assertEqual(data["usable"], 2)
        self.assertEqual(data["total_addresses"], 4)

    def test_slash_32_is_a_single_host_route(self):
        data = mod.info("10.0.0.1/32")
        self.assertEqual(data["usable"], 1)
        self.assertEqual(data["first"], "10.0.0.1")
        self.assertEqual(data["last"], "10.0.0.1")

    def test_invalid_cidr_rejected(self):
        with self.assertRaises(mod.SubnetError):
            mod.info("300.0.0.0/24")
        with self.assertRaises(mod.SubnetError):
            mod.info("10.0.0.0/33")


class OverlapTests(unittest.TestCase):
    def test_disjoint(self):
        self.assertFalse(mod.overlap("10.0.0.0/24", "10.0.1.0/24"))

    def test_nested(self):
        self.assertTrue(mod.overlap("10.0.0.0/16", "10.0.5.0/24"))

    def test_identical(self):
        self.assertTrue(mod.overlap("192.168.0.0/24", "192.168.0.0/24"))


class SplitTests(unittest.TestCase):
    def test_split_24_into_4(self):
        parts = mod.split("192.168.0.0/24", 4)
        self.assertEqual(len(parts), 4)
        self.assertEqual(parts[0], "192.168.0.0/26")
        self.assertEqual(parts[-1], "192.168.0.192/26")

    def test_non_power_of_two_rejected(self):
        with self.assertRaises(mod.SubnetError):
            mod.split("10.0.0.0/24", 3)

    def test_too_many_parts_rejected(self):
        with self.assertRaises(mod.SubnetError):
            mod.split("10.0.0.0/30", 16)


class PlanTests(unittest.TestCase):
    def test_size_first_allocation(self):
        data = mod.plan("10.0.0.0/24", [20, 100, 50])
        cidrs = [row["cidr"] for row in data["allocations"]]
        self.assertEqual(cidrs, ["10.0.0.0/25", "10.0.0.128/26", "10.0.0.192/27"])
        self.assertEqual([row["hosts_requested"] for row in data["allocations"]],
                         [100, 50, 20])

    def test_allocations_do_not_overlap(self):
        data = mod.plan("10.0.0.0/24", [100, 50, 20])
        cidrs = [row["cidr"] for row in data["allocations"]]
        for i, left in enumerate(cidrs):
            for right in cidrs[i + 1:]:
                self.assertFalse(mod.overlap(left, right))

    def test_does_not_fit(self):
        with self.assertRaises(mod.SubnetError):
            mod.plan("10.0.0.0/28", [100])

    def test_usable_counts_fit_request(self):
        data = mod.plan("10.0.0.0/24", [100, 50, 20])
        for row in data["allocations"]:
            self.assertGreaterEqual(row["usable"], row["hosts_requested"])


if __name__ == "__main__":
    unittest.main()
