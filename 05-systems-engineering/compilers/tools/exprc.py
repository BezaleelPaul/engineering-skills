#!/usr/bin/env python3
"""A tiny expression compiler: tokens, RPN, stack bytecode and evaluation.

Usage:
  exprc.py compile --expr "1+2*3"
  exprc.py compile --expr "-3+5*2" --json

Pipeline: tokenize → shunting-yard to RPN → emit stack bytecode → evaluate.
Unary minus is a distinct operator with higher precedence than multiplication.
"""

from __future__ import annotations

import argparse
import json
import sys

PRECEDENCE = {"u-": 3, "*": 2, "/": 2, "+": 1, "-": 1}
RIGHT_ASSOC = {"u-"}
BINARY = {"+", "-", "*", "/"}


class ExprError(ValueError):
    pass


def tokenize(text: str) -> list[tuple[str, object]]:
    tokens: list[tuple[str, object]] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        if ch.isdigit() or ch == ".":
            start = i
            while i < len(text) and (text[i].isdigit() or text[i] == "."):
                i += 1
            raw = text[start:i]
            try:
                value = float(raw) if "." in raw else int(raw)
            except ValueError as exc:
                raise ExprError(f"invalid number {raw!r}") from exc
            tokens.append(("num", value))
            continue
        if ch in "+-*/":
            previous = tokens[-1][0] if tokens else "start"
            if ch == "-" and previous in {"start", "op", "lp"}:
                tokens.append(("op", "u-"))
            else:
                tokens.append(("op", ch))
            i += 1
            continue
        if ch == "(":
            tokens.append(("lp", ch))
            i += 1
            continue
        if ch == ")":
            tokens.append(("rp", ch))
            i += 1
            continue
        raise ExprError(f"unexpected character {ch!r} at position {i}")
    if not tokens:
        raise ExprError("expression is empty")
    return tokens


def to_rpn(tokens: list[tuple[str, object]]) -> list[tuple[str, object]]:
    output: list[tuple[str, object]] = []
    stack: list[tuple[str, object]] = []
    for kind, value in tokens:
        if kind == "num":
            output.append((kind, value))
        elif kind == "op":
            while stack and stack[-1][0] == "op":
                top = stack[-1][1]
                if (PRECEDENCE[top] > PRECEDENCE[value]
                        or (PRECEDENCE[top] == PRECEDENCE[value]
                            and value not in RIGHT_ASSOC)):
                    output.append(stack.pop())
                else:
                    break
            stack.append((kind, value))
        elif kind == "lp":
            stack.append((kind, value))
        elif kind == "rp":
            while stack and stack[-1][0] != "lp":
                output.append(stack.pop())
            if not stack:
                raise ExprError("unbalanced ')'")
            stack.pop()
    while stack:
        kind, value = stack.pop()
        if kind == "lp":
            raise ExprError("unbalanced '('")
        output.append((kind, value))
    return output


def evaluate(rpn: list[tuple[str, object]]) -> float | int:
    stack: list[float | int] = []
    for kind, value in rpn:
        if kind == "num":
            stack.append(value)
        elif value == "u-":
            if not stack:
                raise ExprError("unary minus with no operand")
            stack.append(-stack.pop())
        else:
            if len(stack) < 2:
                raise ExprError(f"operator {value!r} with too few operands")
            right = stack.pop()
            left = stack.pop()
            if value == "+":
                stack.append(left + right)
            elif value == "-":
                stack.append(left - right)
            elif value == "*":
                stack.append(left * right)
            else:
                if right == 0:
                    raise ExprError("division by zero")
                stack.append(left / right)
    if len(stack) != 1:
        raise ExprError("expression does not reduce to one value")
    return stack[0]


def to_bytecode(rpn: list[tuple[str, object]]) -> list[tuple[str, object]]:
    code: list[tuple[str, object]] = []
    for kind, value in rpn:
        if kind == "num":
            code.append(("PUSH", value))
        elif value == "u-":
            code.append(("NEG", None))
        else:
            code.append(({"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV"}[value],
                         None))
    return code


def compile_expr(text: str) -> dict:
    tokens = tokenize(text)
    rpn = to_rpn(tokens)
    code = to_bytecode(rpn)
    result = evaluate(rpn)
    return {
        "tokens": [f"{v}" for _, v in tokens],
        "rpn": [f"{v}" for _, v in rpn],
        "bytecode": [[op, val] for op, val in code],
        "result": result,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("compile")
    p.add_argument("--expr", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = compile_expr(args.expr)
    except ExprError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print("rpn      " + " ".join(result["rpn"]))
    print("bytecode " + " ".join(op if v is None else f"{op} {v}"
                                 for op, v in result["bytecode"]))
    print(f"result   {result['result']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
