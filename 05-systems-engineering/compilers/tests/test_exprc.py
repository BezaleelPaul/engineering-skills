"""Tests for exprc.py: precedence, associativity, unary minus and errors."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "exprc.py"
spec = importlib.util.spec_from_file_location("exprc", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ExprTests(unittest.TestCase):
    def test_precedence(self):
        r = mod.compile_expr("1+2*3")
        self.assertEqual(r["result"], 7)
        self.assertEqual(r["rpn"], ["1", "2", "3", "*", "+"])

    def test_parentheses(self):
        self.assertEqual(mod.compile_expr("(1+2)*3")["result"], 9)

    def test_left_associativity(self):
        r = mod.compile_expr("8/2/2")
        self.assertEqual(r["result"], 2)
        self.assertEqual(r["rpn"], ["8", "2", "/", "2", "/"])

    def test_unary_minus_at_start(self):
        self.assertEqual(mod.compile_expr("-3+5")["result"], 2)

    def test_unary_minus_after_operator(self):
        r = mod.compile_expr("2*-3")
        self.assertEqual(r["result"], -6)
        self.assertIn("u-", r["rpn"])

    def test_unary_minus_after_paren(self):
        self.assertEqual(mod.compile_expr("(-2)*3")["result"], -6)

    def test_float_literals(self):
        self.assertAlmostEqual(mod.compile_expr("1.5*2")["result"], 3.0)

    def test_bytecode_ops(self):
        code = mod.compile_expr("1+2*3")["bytecode"]
        ops = [op for op, _ in code]
        self.assertEqual(ops, ["PUSH", "PUSH", "PUSH", "MUL", "ADD"])

    def test_division_by_zero(self):
        with self.assertRaises(mod.ExprError):
            mod.compile_expr("1/0")

    def test_errors(self):
        for bad in ("1+", "(1+2", "1+2)", "1$2", "", "1 2"):
            with self.assertRaises(mod.ExprError):
                mod.compile_expr(bad)


if __name__ == "__main__":
    unittest.main()
