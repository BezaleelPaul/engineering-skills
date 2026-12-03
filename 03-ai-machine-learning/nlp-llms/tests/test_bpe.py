"""Tests for bpe.py: merge learning, frequency weighting and determinism."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "bpe.py"
spec = importlib.util.spec_from_file_location("bpe", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BpeTests(unittest.TestCase):
    def test_repeated_pair_is_first_merge(self):
        r = mod.train("aaab", merges=1)
        self.assertEqual(r["merges"][0], ["a", "a"])

    def test_frequency_weighting(self):
        # "ab ab ab cd" makes (a,b) far more frequent than (c,d)
        r = mod.train("ab ab ab cd", merges=1)
        self.assertEqual(r["merges"][0], ["a", "b"])

    def test_tokens_shrink(self):
        r = mod.train("low lower lowest", merges=6)
        self.assertLess(r["total_tokens"], r["characters"])

    def test_zero_merges_is_characters(self):
        r = mod.train("abc", merges=0)
        self.assertEqual(r["tokens"]["abc"], ["a", "b", "c"])
        self.assertEqual(r["vocab_size"], 3)

    def test_vocab_grows_with_merges(self):
        base = mod.train("abab", merges=0)["vocab_size"]
        merged = mod.train("abab", merges=2)["vocab_size"]
        self.assertEqual(merged, base + 2)

    def test_deterministic(self):
        a = mod.train("banana bandana", merges=5)
        b = mod.train("banana bandana", merges=5)
        self.assertEqual(a["merges"], b["merges"])

    def test_merges_stop_when_no_pairs(self):
        r = mod.train("abc", merges=100)
        self.assertLessEqual(len(r["merges"]), 2)

    def test_validation(self):
        with self.assertRaises(mod.BpeError):
            mod.train("", 5)
        with self.assertRaises(mod.BpeError):
            mod.train("abc", -1)


if __name__ == "__main__":
    unittest.main()
