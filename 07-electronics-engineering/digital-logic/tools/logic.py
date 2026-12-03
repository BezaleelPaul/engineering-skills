#!/usr/bin/env python3
"""Boolean logic evaluator: truth tables, equivalence and tautology checks.

Usage:
  logic.py table "A & B | ~A"
  logic.py check "~(A & B)" "~A | ~B"     # exit 1 if not equivalent
  logic.py tautology "A | ~A"
  logic.py satisfy "A & B & ~A"           # prints a satisfying row, or none

Operators: & (and), | (or), ^ (xor), ~ or ! (not), parentheses.
Keywords AND, OR, XOR, NOT are accepted too. Variable limit: 8.
"""

from __future__ import annotations

import argparse
import itertools
import re
import sys

MAX_VARS = 8
TOKEN_RE = re.compile(r"\s*([A-Za-z_][A-Za-z0-9_]*|[&|^~!()])")
KEYWORDS = {"AND": "&", "OR": "|", "XOR": "^", "NOT": "~"}


class LogicError(ValueError):
    pass


def tokenize(expr: str) -> list[str]:
    tokens: list[str] = []
    pos = 0
    while pos < len(expr):
        match = TOKEN_RE.match(expr, pos)
        if not match:
            if expr[pos].isspace():
                pos += 1
                continue
            raise LogicError(f"invalid character {expr[pos]!r} at position {pos}")
        token = match.group(1)
        tokens.append(KEYWORDS.get(token.upper(), token))
        pos = match.end()
    if not tokens:
        raise LogicError("empty expression")
    return tokens


class Parser:
    def __init__(self, tokens: list[str], env: dict[str, bool]):
        self.tokens = tokens
        self.env = env
        self.pos = 0

    def peek(self) -> str | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def take(self) -> str:
        token = self.peek()
        if token is None:
            raise LogicError("unexpected end of expression")
        self.pos += 1
        return token

    def parse(self) -> bool:
        value = self.or_expr()
        if self.peek() is not None:
            raise LogicError(f"unexpected token {self.peek()!r}")
        return value

    def or_expr(self) -> bool:
        value = self.xor_expr()
        while self.peek() == "|":
            self.take()
            rhs = self.xor_expr()      # parse first: `value or rhs` short-circuits
            value = value or rhs
        return value

    def xor_expr(self) -> bool:
        value = self.and_expr()
        while self.peek() == "^":
            self.take()
            value = value != self.and_expr()
        return value

    def and_expr(self) -> bool:
        value = self.not_expr()
        while self.peek() == "&":
            self.take()
            rhs = self.not_expr()      # parse first: `value and rhs` short-circuits
            value = value and rhs
        return value

    def not_expr(self) -> bool:
        if self.peek() in {"~", "!"}:
            self.take()
            return not self.not_expr()
        return self.primary()

    def primary(self) -> bool:
        token = self.take()
        if token == "(":
            value = self.or_expr()
            if self.take() != ")":
                raise LogicError("missing closing parenthesis")
            return value
        if token in {"&", "|", "^", ")"}:
            raise LogicError(f"unexpected operator {token!r}")
        if token not in self.env:
            raise LogicError(f"unknown variable {token!r}")
        return self.env[token]


def variables(expr: str) -> list[str]:
    names = sorted({t for t in tokenize(expr) if t not in {"&", "|", "^", "~", "!", "(", ")"}})
    if len(names) > MAX_VARS:
        raise LogicError(f"expression has {len(names)} variables; limit is {MAX_VARS}")
    return names


def evaluate(expr: str, env: dict[str, bool]) -> bool:
    return Parser(tokenize(expr), env).parse()


def rows(expr: str) -> list[tuple[dict[str, bool], bool]]:
    names = variables(expr)
    out = []
    for values in itertools.product([False, True], repeat=len(names)):
        env = dict(zip(names, values))
        out.append((env, evaluate(expr, env)))
    return out


def equivalent(a: str, b: str) -> bool:
    names = sorted(set(variables(a)) | set(variables(b)))
    if len(names) > MAX_VARS:
        raise LogicError(f"expressions share {len(names)} variables; limit is {MAX_VARS}")
    for values in itertools.product([False, True], repeat=len(names)):
        env = dict(zip(names, values))
        if evaluate(a, env) != evaluate(b, env):
            return False
    return True


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("table", help="print a truth table")
    p.add_argument("expr")

    p = sub.add_parser("check", help="are two expressions equivalent?")
    p.add_argument("a")
    p.add_argument("b")

    p = sub.add_parser("tautology", help="is the expression always true?")
    p.add_argument("expr")

    p = sub.add_parser("satisfy", help="print satisfying assignments")
    p.add_argument("expr")

    args = parser.parse_args(argv)
    try:
        if args.cmd == "table":
            names = variables(args.expr)
            print(" ".join(names + ["|", "out"]))
            for env, value in rows(args.expr):
                print(" ".join(["1" if env[n] else "0" for n in names] + ["|", "1" if value else "0"]))
            return 0
        if args.cmd == "check":
            ok = equivalent(args.a, args.b)
            print("EQUIVALENT" if ok else "NOT EQUIVALENT")
            return 0 if ok else 1
        if args.cmd == "tautology":
            ok = all(value for _, value in rows(args.expr))
            print("TAUTOLOGY" if ok else "NOT A TAUTOLOGY")
            return 0 if ok else 1
        satisfying = [env for env, value in rows(args.expr) if value]
        if not satisfying:
            print("UNSATISFIABLE")
            return 1
        names = variables(args.expr)
        for env in satisfying:
            print(" ".join(f"{n}={'1' if env[n] else '0'}" for n in names))
        return 0
    except LogicError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
