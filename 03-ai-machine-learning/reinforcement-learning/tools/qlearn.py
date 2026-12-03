#!/usr/bin/env python3
"""Tabular Q-learning on a grid world.

Usage:
  qlearn.py train --grid "S..\n.#.\n..G" --episodes 600 --alpha 0.5 --gamma 0.9 --seed 0
  qlearn.py train --grid "S..\n.#.\n..G" --episodes 600 --json

Legend: S start, G goal, # blocked, . free. Rewards: +1 on reaching the goal,
0 otherwise. The reported policy is greedy. Deterministic for a given seed.
"""

from __future__ import annotations

import argparse
import json
import random
import sys

ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
NAMES = ["up", "down", "left", "right"]


class QLearnError(ValueError):
    pass


def parse_grid(text: str) -> list[str]:
    text = text.replace("\\n", "\n")
    rows = [line for line in text.splitlines() if line]
    if not rows:
        raise QLearnError("grid is empty")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise QLearnError("grid rows must have equal length")
    return rows


def find(rows: list[str], marker: str) -> tuple[int, int]:
    for r, row in enumerate(rows):
        for c, cell in enumerate(row):
            if cell == marker:
                return r, c
    raise QLearnError(f"grid is missing {marker!r}")


def train(rows: list[str], episodes: int = 600, alpha: float = 0.5,
          gamma: float = 0.9, epsilon: float = 0.1, seed: int = 0,
          max_steps: int = 200) -> dict:
    if episodes < 1 or max_steps < 1:
        raise QLearnError("episodes and max_steps must be positive")
    if not 0 < alpha <= 1 or not 0 <= gamma <= 1 or not 0 <= epsilon <= 1:
        raise QLearnError("alpha in (0,1]; gamma and epsilon in [0,1]")
    start, goal = find(rows, "S"), find(rows, "G")
    rng = random.Random(seed)

    def free(r: int, c: int) -> bool:
        return 0 <= r < len(rows) and 0 <= c < len(rows[0]) and rows[r][c] != "#"

    states = [(r, c) for r in range(len(rows)) for c in range(len(rows[0]))
              if free(r, c)]
    q = {state: [0.0] * len(ACTIONS) for state in states}
    returns = []

    for _ in range(episodes):
        state = start
        total = 0.0
        for _ in range(max_steps):
            if state == goal:
                break
            if rng.random() < epsilon:
                action = rng.randrange(len(ACTIONS))
            else:
                values = q[state]
                best = max(values)
                # Random tie-break: always picking the first index makes the
                # untrained policy push into the same wall forever.
                ties = [i for i, v in enumerate(values) if v == best]
                action = rng.choice(ties)
            dr, dc = ACTIONS[action]
            nxt = (state[0] + dr, state[1] + dc)
            if not free(*nxt):
                nxt = state
            reward = 1.0 if nxt == goal else 0.0
            target = reward + (0.0 if nxt == goal else gamma * max(q[nxt]))
            q[state][action] += alpha * (target - q[state][action])
            total += reward
            state = nxt
        returns.append(total)

    # Greedy rollout from the start: follow the best action that is free and
    # unvisited. On a tie, argmax alone can point into a wall, so filter first.
    path = [start]
    state = start
    for _ in range(max_steps):
        if state == goal:
            break
        ranked = sorted(range(len(ACTIONS)), key=lambda i: -q[state][i])
        moved = False
        for action in ranked:
            dr, dc = ACTIONS[action]
            nxt = (state[0] + dr, state[1] + dc)
            if free(*nxt) and nxt not in path:
                path.append(nxt)
                state = nxt
                moved = True
                break
        if not moved:
            break

    solved = state == goal
    return {
        "reached_goal": solved,
        "path": path if solved else [],
        "steps": len(path) - 1 if solved else None,
        "start_value": max(q[start]),
        "goal": goal,
        "episodes": episodes,
        "success_rate": sum(1 for r in returns if r > 0) / episodes,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("train")
    p.add_argument("--grid", required=True)
    p.add_argument("--episodes", type=int, default=600)
    p.add_argument("--alpha", type=float, default=0.5)
    p.add_argument("--gamma", type=float, default=0.9)
    p.add_argument("--epsilon", type=float, default=0.1)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--max-steps", type=int, default=200)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = train(parse_grid(args.grid), args.episodes, args.alpha,
                       args.gamma, args.epsilon, args.seed, args.max_steps)
    except QLearnError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["reached_goal"] else 1
    if not result["reached_goal"]:
        print(f"no policy reached the goal after {result['episodes']} episodes")
        return 1
    print(f"steps {result['steps']}  start value {result['start_value']:.3f}")
    print(" -> ".join(f"({r},{c})" for r, c in result["path"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
