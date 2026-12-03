#!/usr/bin/env python3
"""Numerically stable softmax, cross-entropy and a finite-difference gradient check.

Usage:
  softmax.py demo
  softmax.py probs --logits 1,2,3
  softmax.py ce --logits 1,2,3 --target 2
  softmax.py gradcheck --logits 1,2,3 --target 2

The gradient check compares the analytic gradient of softmax + cross-entropy
(dlogits = p - onehot) against central finite differences. A relative error above
1e-6 means the analytic derivation or the implementation is wrong.
"""

from __future__ import annotations

import argparse
import math
import sys


class MathError(ValueError):
    pass


def softmax(logits: list[float]) -> list[float]:
    if not logits:
        raise MathError("logits must not be empty")
    peak = max(logits)
    exps = [math.exp(x - peak) for x in logits]
    total = sum(exps)
    return [e / total for e in exps]


def cross_entropy(probs: list[float], target: int) -> float:
    if not probs:
        raise MathError("probs must not be empty")
    if not 0 <= target < len(probs):
        raise MathError(f"target {target} out of range 0..{len(probs) - 1}")
    p = probs[target]
    if p <= 0:
        raise MathError("probability underflow: target probability is zero")
    return -math.log(p)


def ce_grad(logits: list[float], target: int) -> list[float]:
    probs = softmax(logits)
    grads = list(probs)
    grads[target] -= 1.0
    return grads


def numeric_grad(logits: list[float], target: int, eps: float = 1e-6) -> list[float]:
    grads = []
    for i in range(len(logits)):
        up = list(logits)
        down = list(logits)
        up[i] += eps
        down[i] -= eps
        loss_up = cross_entropy(softmax(up), target)
        loss_down = cross_entropy(softmax(down), target)
        grads.append((loss_up - loss_down) / (2 * eps))
    return grads


def gradcheck(logits: list[float], target: int) -> dict:
    analytic = ce_grad(logits, target)
    numeric = numeric_grad(logits, target)
    diffs = [abs(a - n) for a, n in zip(analytic, numeric)]
    scale = [max(1e-8, abs(a) + abs(n)) for a, n in zip(analytic, numeric)]
    relative = [d / s for d, s in zip(diffs, scale)]
    return {
        "analytic": analytic,
        "numeric": numeric,
        "max_abs_diff": max(diffs),
        "max_rel_diff": max(relative),
        "passed": max(relative) < 1e-6,
    }


def parse_logits(text: str) -> list[float]:
    try:
        return [float(part) for part in text.split(",") if part.strip()]
    except ValueError as exc:
        raise MathError(f"invalid logits: {text!r}") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("probs")
    p.add_argument("--logits", required=True)
    p = sub.add_parser("ce")
    p.add_argument("--logits", required=True)
    p.add_argument("--target", type=int, required=True)
    p = sub.add_parser("gradcheck")
    p.add_argument("--logits", required=True)
    p.add_argument("--target", type=int, required=True)
    sub.add_parser("demo")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "demo":
            logits = [2.0, 1.0, 0.1]
            probs = softmax(logits)
            print("logits", logits)
            print("probs ", [round(p, 6) for p in probs])
            print("ce(0)", round(cross_entropy(probs, 0), 6))
            check = gradcheck(logits, 0)
            print("gradcheck max_rel_diff", f"{check['max_rel_diff']:.3e}",
                  "PASS" if check["passed"] else "FAIL")
            return 0
        logits = parse_logits(args.logits)
        if args.cmd == "probs":
            print([round(p, 10) for p in softmax(logits)])
            return 0
        if args.cmd == "ce":
            print(f"{cross_entropy(softmax(logits), args.target):.10f}")
            return 0
        result = gradcheck(logits, args.target)
        print(f"max_abs_diff {result['max_abs_diff']:.3e}")
        print(f"max_rel_diff {result['max_rel_diff']:.3e}")
        print("PASS" if result["passed"] else "FAIL")
        return 0 if result["passed"] else 1
    except MathError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
