#!/usr/bin/env python3
"""Train a linear model with gradient descent from scratch, no dependencies.

Usage:
  linreg.py fit --demo
  linreg.py fit --csv data.csv --lr 0.1 --epochs 1000

Features and targets are standardised internally and converted back, so the
reported w and b are in the original units. The tool reports the loss curve and
flags divergence instead of returning a silently useless model.
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path


class TrainError(ValueError):
    pass


def _standardise(values: list[float]) -> tuple[list[float], float, float]:
    mean = sum(values) / len(values)
    variance = sum((v - mean) ** 2 for v in values) / len(values)
    std = math.sqrt(variance) or 1.0
    return [(v - mean) / std for v in values], mean, std


def fit(xs: list[float], ys: list[float], lr: float = 0.1,
        epochs: int = 1000) -> dict:
    if not xs or not ys:
        raise TrainError("xs and ys must not be empty")
    if len(xs) != len(ys):
        raise TrainError("xs and ys must have the same length")
    if lr <= 0 or epochs <= 0:
        raise TrainError("lr and epochs must be positive")

    xz, x_mean, x_std = _standardise(xs)
    yz, y_mean, y_std = _standardise(ys)
    n = len(xz)
    w = 0.0
    b = 0.0
    losses: list[float] = []
    diverged = False

    for _ in range(epochs):
        preds = [w * x + b for x in xz]
        errors = [p - y for p, y in zip(preds, yz)]
        loss = sum(e * e for e in errors) / n
        if not math.isfinite(loss) or loss > 1e12:
            diverged = True
            losses.append(loss)
            break
        losses.append(loss)
        dw = 2 * sum(e * x for e, x in zip(errors, xz)) / n
        db = 2 * sum(errors) / n
        w -= lr * dw
        b -= lr * db

    w_orig = w * y_std / x_std
    b_orig = y_mean + y_std * (b - w * x_mean / x_std)
    return {
        "w": w_orig,
        "b": b_orig,
        "epochs": len(losses),
        "initial_loss": losses[0] if losses else None,
        "final_loss": losses[-1] if losses else None,
        "diverged": diverged,
        "losses": losses,
    }


def load_csv(path: Path) -> tuple[list[float], list[float]]:
    xs: list[float] = []
    ys: list[float] = []
    try:
        with path.open(newline="", encoding="utf-8") as fh:
            reader = csv.reader(fh)
            header = next(reader, None)
            if header and header[0].strip().lower() in {"x", "feature"}:
                pass
            else:
                if header:
                    xs.append(float(header[0]))
                    ys.append(float(header[1]))
            for row in reader:
                if not row or row[0].startswith("#"):
                    continue
                xs.append(float(row[0]))
                ys.append(float(row[1]))
    except (OSError, IndexError, ValueError) as exc:
        raise TrainError(f"cannot read CSV {path}: {exc}") from exc
    return xs, ys


def demo_data() -> tuple[list[float], list[float]]:
    xs = [float(i) for i in range(11)]
    ys = [3 * x - 2 for x in xs]
    return xs, ys


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("fit")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--csv")
    p.add_argument("--lr", type=float, default=0.1)
    p.add_argument("--epochs", type=int, default=1000)
    args = parser.parse_args(argv)

    try:
        xs, ys = demo_data() if args.demo else load_csv(Path(args.csv))
        result = fit(xs, ys, args.lr, args.epochs)
    except TrainError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(f"w = {result['w']:.6f}")
    print(f"b = {result['b']:.6f}")
    print(f"epochs = {result['epochs']}")
    print(f"loss {result['initial_loss']:.6g} -> {result['final_loss']:.6g}")
    print("DIVERGED" if result["diverged"] else "converged")
    return 1 if result["diverged"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
