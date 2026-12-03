#!/usr/bin/env python3
"""Cyclomatic complexity and function-size gate for Python code.

Usage:
  complexity.py scan <path> [--max 10] [--max-lines 60] [--json]

Cyclomatic complexity counts independent paths: 1 + if/elif/for/while/except/
with/assert/if-expressions/match-cases + boolean operands beyond the first.
Exit 1 if any function exceeds a limit.
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
from pathlib import Path

BRANCH_NODES = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler,
                ast.With, ast.AsyncWith, ast.Assert, ast.IfExp, ast.Match)


class ComplexityError(ValueError):
    pass


def complexity(node: ast.AST) -> int:
    score = 1

    class Visitor(ast.NodeVisitor):
        nonlocal score

        def visit_If(self, n):
            nonlocal score
            score += 1
            self.generic_visit(n)

        visit_For = visit_AsyncFor = visit_While = visit_ExceptHandler = visit_If
        visit_Assert = visit_With = visit_AsyncWith = visit_Match = visit_If

        def visit_BoolOp(self, n):
            nonlocal score
            score += len(n.values) - 1
            self.generic_visit(n)

        def visit_comprehension(self, n):
            nonlocal score
            score += 1 + len(n.ifs)
            self.generic_visit(n)

    Visitor().visit(node)
    return score


def scan_file(path: Path, max_complexity: int, max_lines: int) -> list[dict]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    except SyntaxError as exc:
        raise ComplexityError(f"{path}:{exc.lineno}: {exc.msg}") from exc
    findings: list[dict] = []

    class Finder(ast.NodeVisitor):
        def __init__(self):
            self.class_stack: list[str] = []

        def visit_ClassDef(self, node):
            self.class_stack.append(node.name)
            self.generic_visit(node)
            self.class_stack.pop()

        def _record(self, node):
            score = complexity(node)
            lines = (node.end_lineno or node.lineno) - node.lineno + 1
            reasons = []
            if score > max_complexity:
                reasons.append(f"complexity {score} > {max_complexity}")
            if lines > max_lines:
                reasons.append(f"{lines} lines > {max_lines}")
            if reasons:
                name = ".".join(self.class_stack + [node.name])
                findings.append({"file": str(path), "line": node.lineno,
                                 "function": name, "complexity": score,
                                 "lines": lines, "reasons": reasons})
            self.generic_visit(node)

        visit_FunctionDef = _record
        visit_AsyncFunctionDef = _record

    Finder().visit(tree)
    return findings


def scan(root: Path, max_complexity: int, max_lines: int) -> dict:
    if not root.exists():
        raise ComplexityError(f"not found: {root}")
    files = [root] if root.is_file() else sorted(root.rglob("*.py"))
    findings: list[dict] = []
    for path in files:
        findings.extend(scan_file(path, max_complexity, max_lines))
    return {"root": str(root), "files": len(files), "findings": findings}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("scan")
    p.add_argument("path")
    p.add_argument("--max", dest="max_complexity", type=int, default=10)
    p.add_argument("--max-lines", dest="max_lines", type=int, default=60)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        data = scan(Path(args.path).resolve(), args.max_complexity, args.max_lines)
    except ComplexityError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print(f"scanned {data['files']} file(s); {len(data['findings'])} finding(s)")
        for f in data["findings"]:
            print(f"{f['file']}:{f['line']}: {f['function']} -> "
                  f"{', '.join(f['reasons'])}")
    return 1 if data["findings"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
