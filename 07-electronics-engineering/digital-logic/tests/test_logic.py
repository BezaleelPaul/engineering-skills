"""Tests for logic.py: Boolean identities and parser rejection."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "logic.py"
spec = importlib.util.spec_from_file_location("logic", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class LogicTests(unittest.TestCase):
    def test_and_or_precedence(self):
        # & binds tighter than |: A | B & B == A | B
        self.assertTrue(mod.equivalent("A | B & B", "A | B"))

    def test_de_morgan(self):
        self.assertTrue(mod.equivalent("~(A & B)", "~A | ~B"))
        self.assertTrue(mod.equivalent("~(A | B)", "~A & ~B"))

    def test_xor_definition(self):
        self.assertTrue(mod.equivalent("A ^ B", "(A | B) & ~(A & B)"))

    def test_not_equivalent(self):
        self.assertFalse(mod.equivalent("A & B", "A | B"))
        self.assertFalse(mod.equivalent("A ^ B", "A | B"))

    def test_tautology(self):
        self.assertTrue(all(v for _, v in mod.rows("A | ~A")))
        self.assertFalse(all(v for _, v in mod.rows("A & ~A")))

    def test_multi_variable(self):
        self.assertTrue(mod.equivalent("A & (B | C)", "(A & B) | (A & C)"))

    def test_keyword_forms(self):
        self.assertTrue(mod.equivalent("A AND NOT B", "A & ~B"))

    def test_unknown_variable_rejected(self):
        with self.assertRaises(mod.LogicError):
            mod.evaluate("A &", {"A": True})
        with self.assertRaises(mod.LogicError):
            mod.evaluate("(", {"A": True})

    def test_invalid_character_rejected(self):
        with self.assertRaises(mod.LogicError):
            mod.tokenize("A $ B")

    def test_variable_limit(self):
        expr = " & ".join(chr(ord("A") + i) for i in range(9))
        with self.assertRaises(mod.LogicError):
            mod.variables(expr)

    def test_satisfiable(self):
        env, value = mod.rows("A & ~B")[0]
        self.assertFalse(value)
        self.assertTrue(any(v for _, v in mod.rows("A & ~B")))


if __name__ == "__main__":
    unittest.main()
