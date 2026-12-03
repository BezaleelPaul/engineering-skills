#!/usr/bin/env python3
"""Grid A* planning with 4- or 8-connectivity.

Usage:
  astar.py plan --grid "S..#\n...#\n..G#"
  astar.py plan --grid "S..#\n...#\n..G#" --diagonal
  astar.py plan --grid "S..#\n...#\n..G#" --json

Legend: S start, G goal, # blocked, . free. Reports path, cost and nodes
expanded; exits 1 when no path exists.
"""

from __future__ import annotations

import argparse
import heapq
import json
import math
import sys


class GridError(ValueError):
    pass


def parse_grid(text: str) -> list[str]:
    text = text.replace("\\n", "\n")  # allow "S..\n..G" from the shell
    rows = [line for line in text.splitlines() if line]
    if not rows:
        raise GridError("grid is empty")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise GridError("grid rows must have equal length")
    return rows


def find(rows: list[str], marker: str) -> tuple[int, int]:
    for r, row in enumerate(rows):
        for c, cell in enumerate(row):
            if cell == marker:
                return r, c
    raise GridError(f"grid is missing {marker!r}")


def plan(rows: list[str], diagonal: bool = False) -> dict:
    start = find(rows, "S")
    goal = find(rows, "G")
    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if diagonal:
        moves += [(1, 1), (1, -1), (-1, 1), (-1, -1)]

    def free(r: int, c: int) -> bool:
        return 0 <= r < len(rows) and 0 <= c < len(rows[0]) and rows[r][c] != "#"

    def heuristic(node):
        dr, dc = abs(node[0] - goal[0]), abs(node[1] - goal[1])
        if diagonal:
            return max(dr, dc) + (math.sqrt(2) - 1) * min(dr, dc)
        return dr + dc

    frontier = [(heuristic(start), 0.0, start)]
    came = {start: None}
    cost = {start: 0.0}
    expanded = 0
    while frontier:
        _, g, node = heapq.heappop(frontier)
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = came[node]
            return {"path": list(reversed(path)), "cost": g,
                    "expanded": expanded, "found": True}
        if g > cost.get(node, float("inf")):
            continue
        expanded += 1
        for dr, dc in moves:
            nxt = (node[0] + dr, node[1] + dc)
            if not free(*nxt):
                continue
            if dr and dc and not (free(node[0] + dr, node[1]) and free(node[0], node[1] + dc)):
                continue  # no corner cutting between blocked cells
            step = math.sqrt(2) if dr and dc else 1.0
            ng = g + step
            if ng < cost.get(nxt, float("inf")):
                cost[nxt] = ng
                came[nxt] = node
                heapq.heappush(frontier, (ng + heuristic(nxt), ng, nxt))
    return {"path": [], "cost": None, "expanded": expanded, "found": False}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--grid", required=True)
    p.add_argument("--diagonal", action="store_true")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        rows = parse_grid(args.grid)
        result = plan(rows, args.diagonal)
    except GridError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    if not result["found"]:
        print(f"no path (expanded {result['expanded']} nodes)")
        return 1
    print(f"cost {result['cost']:.4f}  nodes expanded {result['expanded']}")
    print(" -> ".join(f"({r},{c})" for r, c in result["path"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
