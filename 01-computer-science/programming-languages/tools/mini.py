#!/usr/bin/env python3
"""A tiny expression language: tokenizer, parser, AST printer and evaluator.

Usage:
  mini.py eval "1 + 2 * 3"
  mini.py eval "let x = 4 in x * x"
  mini.py ast "(1 + 2) * 3"
  mini.py eval "x + 1" --var x=41

Grammar:
  expr   := term (('+' | '-') term)*
  term   := unary (('*' | '/') unary)*
  unary  := '-' unary | primary
  primary:= number | ident | '(' expr ')' | 'let' ident '=' expr 'in' expr

Errors are explicit: parse errors, unknown variables, division by zero.
"""

from __future__ import annotations

import argparse
import json
import re
import sys


class LangError(ValueError):
    pass


TOKEN_RE = re.compile(r"\s*(?:(\d+(?:\.\d+)?)|([A-Za-z_]\w*)|([-+*/()=]))")


def tokenize(text: str) -> list[str]:
    tokens: list[str] = []
    pos = 0
    while pos < len(text):
        match = TOKEN_RE.match(text, pos)
        if not match:
            raise LangError(f"invalid character at position {pos}")
        number, ident, op = match.groups()
        tokens.append(number or ident or op)
        pos = match.end()
    return tokens


class Parser:
    def __init__(self, tokens: list[str]):
        self.tokens = tokens
        self.pos = 0

    def peek(self) -> str | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def take(self, expected: str | None = None) -> str:
        token = self.peek()
        if token is None:
            raise LangError("unexpected end of expression")
        if expected is not None and token != expected:
            raise LangError(f"expected {expected!r}, got {token!r}")
        self.pos += 1
        return token

    def parse(self):
        node = self.expr()
        if self.peek() is not None:
            raise LangError(f"unexpected token {self.peek()!r}")
        return node

    def expr(self):
        node = self.term()
        while self.peek() in {"+", "-"}:
            op = self.take()
            node = ("bin", op, node, self.term())
        return node

    def term(self):
        node = self.unary()
        while self.peek() in {"*", "/"}:
            op = self.take()
            node = ("bin", op, node, self.unary())
        return node

    def unary(self):
        if self.peek() == "-":
            self.take()
            return ("neg", self.unary())
        return self.primary()

    def primary(self):
        token = self.peek()
        if token == "(":
            self.take()
            node = self.expr()
            self.take(")")
            return node
        if token == "let":
            self.take()
            name = self.take()
            if not re.fullmatch(r"[A-Za-z_]\w*", name):
                raise LangError(f"invalid binding name {name!r}")
            self.take("=")
            value = self.expr()
            self.take("in")
            body = self.expr()
            return ("let", name, value, body)
        if token is None:
            raise LangError("unexpected end of expression")
        if re.fullmatch(r"\d+(?:\.\d+)?", token):
            self.take()
            return ("num", float(token))
        if re.fullmatch(r"[A-Za-z_]\w*", token):
            self.take()
            return ("var", token)
        raise LangError(f"unexpected token {token!r}")


def evaluate(node, env: dict[str, float]) -> float:
    kind = node[0]
    if kind == "num":
        return node[1]
    if kind == "var":
        if node[1] not in env:
            raise LangError(f"unknown variable {node[1]!r}")
        return env[node[1]]
    if kind == "neg":
        return -evaluate(node[1], env)
    if kind == "let":
        _, name, value_node, body = node
        scope = dict(env)
        scope[name] = evaluate(value_node, env)
        return evaluate(body, scope)
    _, op, left, right = node
    a, b = evaluate(left, env), evaluate(right, env)
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if b == 0:
        raise LangError("division by zero")
    return a / b


def to_dict(node):
    kind = node[0]
    if kind in {"num", "var"}:
        return {"type": kind, "value": node[1]}
    if kind == "neg":
        return {"type": "neg", "expr": to_dict(node[1])}
    if kind == "let":
        return {"type": "let", "name": node[1], "value": to_dict(node[2]),
                "body": to_dict(node[3])}
    return {"type": "bin", "op": node[1], "left": to_dict(node[2]),
            "right": to_dict(node[3])}


def format_number(value: float) -> str:
    return str(int(value)) if value.is_integer() else repr(value)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("eval", "ast"):
        p = sub.add_parser(name)
        p.add_argument("expression")
        p.add_argument("--var", action="append", default=[],
                       help="name=value binding, repeatable")
        p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        env: dict[str, float] = {}
        for binding in args.var:
            if "=" not in binding:
                raise LangError(f"invalid binding {binding!r}; expected name=value")
            name, value = binding.split("=", 1)
            env[name] = float(value)
        ast = Parser(tokenize(args.expression)).parse()
        if args.cmd == "ast":
            print(json.dumps(to_dict(ast), indent=2))
            return 0
        result = evaluate(ast, env)
        if args.json:
            print(json.dumps({"expression": args.expression, "value": result}, indent=2))
        else:
            print(format_number(result))
        return 0
    except (LangError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
