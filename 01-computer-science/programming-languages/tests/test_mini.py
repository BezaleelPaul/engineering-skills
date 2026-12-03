"""Tests for mini.py: precedence, associativity, scope and errors."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "mini.py"
spec = importlib.util.spec_from_file_location("mini", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def run(expr, env=None):
    return mod.evaluate(mod.Parser(mod.tokenize(expr)).parse(), env or {})


class MiniTests(unittest.TestCase):
    def test_precedence(self):
        self.assertEqual(run("1 + 2 * 3"), 7)

    def test_parentheses(self):
        self.assertEqual(run("(1 + 2) * 3"), 9)

    def test_left_associativity(self):
        self.assertEqual(run("8 / 4 / 2"), 1)
        self.assertEqual(run("10 - 3 - 2"), 5)

    def test_unary_minus(self):
        self.assertEqual(run("-3 + 5"), 2)
        self.assertEqual(run("--3"), 3)

    def test_variables(self):
        self.assertEqual(run("x + 1", {"x": 41}), 42)

    def test_let_binding(self):
        self.assertEqual(run("let x = 4 in x * x"), 16)

    def test_let_shadowing(self):
        self.assertEqual(run("let x = 1 in (let x = 2 in x) + x"), 3)

    def test_unknown_variable(self):
        with self.assertRaises(mod.LangError):
            run("y + 1")

    def test_division_by_zero(self):
        with self.assertRaises(mod.LangError):
            run("1 / 0")

    def test_parse_errors(self):
        with self.assertRaises(mod.LangError):
            run("1 +")
        with self.assertRaises(mod.LangError):
            run("(1 + 2")
        with self.assertRaises(mod.LangError):
            run("1 2")

    def test_ast_shape(self):
        tree = mod.to_dict(mod.Parser(mod.tokenize("1 + 2 * 3")).parse())
        self.assertEqual(tree["op"], "+")
        self.assertEqual(tree["right"]["op"], "*")

    def test_tokenizer_rejects_garbage(self):
        with self.assertRaises(mod.LangError):
            mod.tokenize("1 $ 2")


if __name__ == "__main__":
    unittest.main()
