"""Tests for normalize.py: closures, candidate keys, 3NF and BCNF."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "normalize.py"
spec = importlib.util.spec_from_file_location("normalize", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def fds(text, attrs):
    return mod.parse_fds(text, attrs)


class NormalizeTests(unittest.TestCase):
    def test_closure_transitive(self):
        attrs = ["A", "B", "C"]
        c = mod.closure(frozenset({"A"}), fds("A->B;B->C", attrs))
        self.assertEqual(c, frozenset({"A", "B", "C"}))

    def test_simple_key(self):
        attrs = ["A", "B", "C"]
        keys = mod.candidate_keys(attrs, fds("A->B;A->C", attrs))
        self.assertEqual(keys, [frozenset({"A"})])

    def test_composite_key(self):
        attrs = ["A", "B", "C"]
        keys = mod.candidate_keys(attrs, fds("A,B->C", attrs))
        self.assertEqual(keys, [frozenset({"A", "B"})])

    def test_two_candidate_keys(self):
        attrs = ["A", "B", "C"]
        keys = mod.candidate_keys(attrs, fds("A,B->C;C->B", attrs))
        self.assertEqual(keys, [frozenset({"A", "B"}), frozenset({"A", "C"})])

    def test_bcnf_clean(self):
        attrs = ["A", "B", "C"]
        r = mod.analyze(attrs, fds("A->B;A->C", attrs))
        self.assertTrue(r["bcnf"])
        self.assertTrue(r["third_normal_form"])

    def test_not_bcnf_transitive(self):
        attrs = ["A", "B", "C"]
        r = mod.analyze(attrs, fds("A->B;B->C", attrs))
        self.assertFalse(r["bcnf"])
        self.assertFalse(r["third_normal_form"])
        self.assertEqual(r["bcnf_violations"][0]["lhs"], ["B"])

    def test_3nf_but_not_bcnf_when_dependent_is_prime(self):
        # keys AB and AC; C->B has a prime right-hand side
        attrs = ["A", "B", "C"]
        r = mod.analyze(attrs, fds("A,B->C;C->B", attrs))
        self.assertTrue(r["third_normal_form"])
        self.assertFalse(r["bcnf"])

    def test_trivial_dependency_ignored(self):
        attrs = ["A", "B"]
        r = mod.analyze(attrs, fds("A->B;A->A", attrs))
        self.assertTrue(r["bcnf"])
        self.assertEqual(r["bcnf_violations"], [])

    def test_validation(self):
        with self.assertRaises(mod.NormalizeError):
            mod.parse_attrs("")
        with self.assertRaises(mod.NormalizeError):
            mod.parse_attrs("A,A")
        with self.assertRaises(mod.NormalizeError):
            mod.parse_fds("AB", ["A", "B"])
        with self.assertRaises(mod.NormalizeError):
            mod.parse_fds("A->Z", ["A", "B"])
        with self.assertRaises(mod.NormalizeError):
            mod.parse_fds("A->B", ["A"])


if __name__ == "__main__":
    unittest.main()
