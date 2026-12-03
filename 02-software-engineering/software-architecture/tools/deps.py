#!/usr/bin/env python3
"""Module dependency report for a Python source tree.

Usage:
  deps.py report <root> [--json] [--fail-on-cycle] [--max-fan-out N]

Parses imports with `ast`, resolves them to files inside the tree, and reports
fan-in/fan-out plus import cycles. External and standard-library imports are
ignored. This is a structural check, not a package resolver.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import sys
from collections import defaultdict
from pathlib import Path


class DepError(ValueError):
    pass


def _module_name(rel: Path) -> str:
    parts = list(rel.with_suffix("").parts)
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def discover(root: Path) -> dict[str, Path]:
    if not root.is_dir():
        raise DepError(f"not a directory: {root}")
    modules: dict[str, Path] = {}
    for path in sorted(root.rglob("*.py")):
        rel = path.relative_to(root)
        if ".." in rel.parts:
            continue
        name = _module_name(rel)
        if name:
            modules[name] = rel
    return modules


def _resolve(name: str, modules: dict[str, Path]) -> str | None:
    current = name
    while current:
        if current in modules:
            return current
        if "." not in current:
            return None
        current = current.rsplit(".", 1)[0]
    return None


def _relative_base(rel: Path, level: int, module: str | None) -> str:
    parts = list(rel.parent.parts)
    if level > 1:
        parts = parts[:-(level - 1)] if level - 1 <= len(parts) else []
    base = ".".join(parts)
    if module:
        base = f"{base}.{module}" if base else module
    return base


def imports_of(path: Path, rel: Path, modules: dict[str, Path]) -> set[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    except SyntaxError:
        return set()
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                resolved = _resolve(alias.name, modules)
                if resolved:
                    found.add(resolved)
        elif isinstance(node, ast.ImportFrom):
            base = (_relative_base(rel, node.level, node.module) if node.level
                    else (node.module or ""))
            for alias in node.names:
                candidate = f"{base}.{alias.name}" if base else alias.name
                resolved = _resolve(candidate, modules) or _resolve(base, modules)
                if resolved:
                    found.add(resolved)
    own = _module_name(rel)
    found.discard(own)
    return found


def build_graph(root: Path) -> tuple[dict[str, set[str]], dict[str, Path]]:
    modules = discover(root)
    graph: dict[str, set[str]] = {name: set() for name in modules}
    for name, rel in modules.items():
        for target in imports_of(root / rel, rel, modules):
            if target != name:
                graph[name].add(target)
    return graph, modules


def find_cycles(graph: dict[str, set[str]]) -> list[list[str]]:
    cycles: list[list[str]] = []
    seen_cycles: set[frozenset] = set()
    state: dict[str, int] = {}
    stack: list[str] = []

    def visit(node: str) -> None:
        state[node] = 1
        stack.append(node)
        for nxt in sorted(graph.get(node, ())):
            if state.get(nxt) == 1:
                cycle = stack[stack.index(nxt):]
                key = frozenset(cycle)
                if key not in seen_cycles:
                    seen_cycles.add(key)
                    cycles.append(cycle + [nxt])
            elif state.get(nxt, 0) == 0:
                visit(nxt)
        stack.pop()
        state[node] = 2

    for node in sorted(graph):
        if state.get(node, 0) == 0:
            visit(node)
    return cycles


def report(root: Path) -> dict:
    graph, modules = build_graph(root)
    fan_in: dict[str, int] = defaultdict(int)
    for targets in graph.values():
        for target in targets:
            fan_in[target] += 1
    cycles = find_cycles(graph)
    return {
        "root": str(root),
        "modules": len(modules),
        "edges": sum(len(v) for v in graph.values()),
        "cycles": cycles,
        "fan_out": {name: len(targets) for name, targets in sorted(graph.items())},
        "fan_in": dict(sorted(fan_in.items())),
        "files": {name: str(path) for name, path in modules.items()},
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("report")
    p.add_argument("root")
    p.add_argument("--json", action="store_true")
    p.add_argument("--fail-on-cycle", action="store_true")
    p.add_argument("--max-fan-out", type=int, default=None)
    args = parser.parse_args(argv)

    try:
        data = report(Path(args.root).resolve())
    except DepError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print(f"modules {data['modules']}  edges {data['edges']}  "
              f"cycles {len(data['cycles'])}")
        for cycle in data["cycles"]:
            print("  cycle: " + " -> ".join(cycle))
        top = sorted(data["fan_out"].items(), key=lambda kv: -kv[1])[:5]
        for name, count in top:
            print(f"  fan-out {count:2d}  {name}")
        if args.max_fan_out is not None:
            over = {n: c for n, c in data["fan_out"].items() if c > args.max_fan_out}
            for name, count in sorted(over.items()):
                print(f"  OVER  fan-out {count} > {args.max_fan_out}: {name}")

    failed = False
    if args.fail_on_cycle and data["cycles"]:
        failed = True
    if args.max_fan_out is not None and any(
            c > args.max_fan_out for c in data["fan_out"].values()):
        failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
