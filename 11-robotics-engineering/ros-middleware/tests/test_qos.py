"""Tests for qos.py: reliability, durability, deadline and liveliness pairing."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "qos.py"
spec = importlib.util.spec_from_file_location("qos", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class QosTests(unittest.TestCase):
    def test_reliable_pair_compatible(self):
        self.assertTrue(mod.check("reliable", "reliable")["compatible"])

    def test_reliable_publisher_satisfies_best_effort_subscriber(self):
        self.assertTrue(mod.check("reliable", "best_effort")["compatible"])

    def test_best_effort_cannot_satisfy_reliable_subscriber(self):
        r = mod.check("best_effort", "reliable")
        self.assertFalse(r["compatible"])
        self.assertEqual(len(r["reasons"]), 1)

    def test_transient_local_publisher_satisfies_volatile_subscriber(self):
        r = mod.check(pub_durability="transient_local")
        self.assertTrue(r["compatible"])

    def test_volatile_cannot_satisfy_transient_local_subscriber(self):
        r = mod.check(pub_durability="volatile",
                      sub_durability="transient_local")
        self.assertFalse(r["compatible"])

    def test_deadline_offered_within_request(self):
        self.assertFalse(mod.check(pub_deadline=100,
                                   sub_deadline=50)["compatible"])
        self.assertTrue(mod.check(pub_deadline=50,
                                  sub_deadline=100)["compatible"])

    def test_missing_offered_deadline_is_incompatible(self):
        self.assertFalse(mod.check(sub_deadline=100)["compatible"])

    def test_liveliness_strength(self):
        self.assertTrue(mod.check(pub_liveliness="manual_by_topic",
                                  sub_liveliness="manual_by_node")["compatible"])
        self.assertFalse(mod.check(pub_liveliness="automatic",
                                   sub_liveliness="manual_by_node")["compatible"])

    def test_lease_offered_within_request(self):
        self.assertTrue(mod.check(pub_lease=2, sub_lease=5)["compatible"])
        self.assertFalse(mod.check(pub_lease=5, sub_lease=2)["compatible"])

    def test_multiple_reasons_reported(self):
        r = mod.check("best_effort", "reliable",
                      pub_durability="volatile", sub_durability="transient_local")
        self.assertEqual(len(r["reasons"]), 2)

    def test_validation(self):
        with self.assertRaises(mod.QosError):
            mod.check(pub_reliability="sometimes")


if __name__ == "__main__":
    unittest.main()
