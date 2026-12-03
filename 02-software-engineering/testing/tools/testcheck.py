#!/usr/bin/env python3
"""Find vacuous tests and fragility smells in a Python test suite.

Usage:
  testcheck.py scan <path> [--json] [--allow-vacuous]

A test function with no assertion and no expected-exception context does not
test anything. This tool finds those, plus tests that sleep and tests that are
skipped without a reason. Exit 1 if any vacuous test is found.
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
from pathlib import Path


class TestError(ValueError):
    pass


def _call_name(node: ast.Call) -> str:
    func = node.func
    if isinstance(func, ast.Attribute):
        return func.attr
    if isinstance(func, ast.Name):
        return func.id
    return ""


def _is_assertion(node: ast.AST) -> bool:
    if isinstance(node, ast.Assert):
        return True
    if isinstance(node, ast.Call):
        name = _call_name(node).lower()
        return "assert" in name or name in {"fail", "raises", "warns", "deprecated_call"}
    if isinstance(node, ast.With):
        for item in node.items:
            if isinstance(item.context_expr, ast.Call):
                name = _call_name(item.context_expr).lower()
                if "raises" in name or "warns" in name:
                    return True
    return False


def _is_skip(node: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    for dec in node.decorator_list:
        target = dec.func if isinstance(dec, ast.Call) else dec
        name = ""
        if isinstance(target, ast.Attribute):
            name = target.attr
        elif isinstance(target, ast.Name):
            name = target.id
        if "skip" in name.lower():
            return True
    return False


def _sleeps(node: ast.AST) -> bool:
    for child in ast.walk(node):
        if isinstance(child, ast.Call) and _call_name(child) == "sleep":
            return True
    return False


def scan_file(path: Path) -> list[dict]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    except SyntaxError as exc:
        raise TestError(f"{path}:{exc.lineno}: {exc.msg}") from exc
    findings: list[dict] = []

    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if not node.name.startswith("test"):
            continue
        assertions = sum(1 for child in ast.walk(node) if _is_assertion(child))
        notes = []
        if assertions == 0:
            notes.append("no assertions: vacuous test")
        if _sleeps(node):
            notes.append("calls sleep(): timing-dependent")
        if _is_skip(node):
            notes.append("skipped")
        findings.append({
            "file": str(path),
            "line": node.lineno,
            "test": node.name,
            "assertions": assertions,
            "vacuous": assertions == 0,
            "notes": notes,
        })
    return findings


def scan(root: Path) -> dict:
    if not root.exists():
        raise TestError(f"not found: {root}")
    files = [root] if root.is_file() else sorted(root.rglob("test_*.py"))
    findings: list[dict] = []
    for path in files:
        findings.extend(scan_file(path))
    return {
        "root": str(root),
        "files": len(files),
        "tests": len(findings),
        "vacuous": [f for f in findings if f["vacuous"]],
        "findings": findings,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("scan")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    p.add_argument("--allow-vacuous", action="store_true")
    args = parser.parse_args(argv)

    try:
        data = scan(Path(args.path).resolve())
    except TestError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print(f"{data['tests']} test(s) in {data['files']} file(s); "
              f"{len(data['vacuous'])} vacuous")
        for f in data["findings"]:
            if f["notes"]:
                print(f"{f['file']}:{f['line']}: {f['test']} -> "
                      f"{', '.join(f['notes'])}")
    if data["vacuous"] and not args.allow_vacuous:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
