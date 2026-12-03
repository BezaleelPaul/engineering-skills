#!/usr/bin/env python3
"""Lock-order inversion (potential deadlock) detector.

Usage:
  deadlock.py check --thread "L1,L2" --thread "L2,L1"
  deadlock.py check --json '{"t1": ["L1","L2"], "t2": ["L2","L1"]}'

Each thread is a sequence of locks in acquisition order. A thread holds every
lock it has taken and waits for the next one, so each consecutive pair becomes a
"holds -> waits for" edge. A cycle in that graph is a lock-order inversion: a
schedule exists in which the threads deadlock.
"""

from __future__ import annotations

import argparse
import json
import sys


class LockError(ValueError):
    pass


def edges(threads: dict[str, list[str]]) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = {}
    for name, locks in threads.items():
        cleaned = [lock.strip() for lock in locks if lock.strip()]
        for first, second in zip(cleaned, cleaned[1:]):
            if first == second:      # re-taking the same lock is not an ordering edge
                continue
            graph.setdefault(first, set()).add(second)
            graph.setdefault(second, set())
    return graph


def cycles(graph: dict[str, set[str]]) -> list[list[str]]:
    found: list[list[str]] = []
    seen: set[frozenset] = set()
    state: dict[str, int] = {}
    stack: list[str] = []

    def visit(node: str) -> None:
        state[node] = 1
        stack.append(node)
        for nxt in sorted(graph.get(node, ())):
            if state.get(nxt) == 1:
                cycle = stack[stack.index(nxt):]
                key = frozenset(cycle)
                if key not in seen:
                    seen.add(key)
                    found.append(cycle + [nxt])
            elif state.get(nxt, 0) == 0:
                visit(nxt)
        stack.pop()
        state[node] = 2

    for node in sorted(graph):
        if state.get(node, 0) == 0:
            visit(node)
    return found


def check(threads: dict[str, list[str]]) -> dict:
    if not threads:
        raise LockError("at least one thread is required")
    graph = edges(threads)
    found = cycles(graph)
    return {
        "threads": len(threads),
        "locks": len(graph),
        "edges": {k: sorted(v) for k, v in sorted(graph.items())},
        "cycles": found,
        "deadlock": bool(found),
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("--thread", action="append", default=[],
                   help="comma-separated lock names in acquisition order")
    p.add_argument("--json", dest="json_threads", help="JSON object thread -> locks")
    p.add_argument("--json-out", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.json_threads:
            threads = json.loads(args.json_threads)
            if not isinstance(threads, dict):
                raise LockError("JSON must be an object of thread -> list")
        else:
            threads = {f"t{i + 1}": t.split(",") for i, t in enumerate(args.thread)}
        result = check(threads)
    except (LockError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json_out:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['threads']} thread(s), {result['locks']} lock(s), "
              f"{len(result['cycles'])} cycle(s)")
        for cycle in result["cycles"]:
            print("  DEADLOCK RISK: " + " -> ".join(cycle))
        print("UNSAFE" if result["deadlock"] else "SAFE")
    return 1 if result["deadlock"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
