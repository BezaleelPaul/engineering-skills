#!/usr/bin/env python3
"""Classification metrics from a confusion matrix, with edge-case handling.

Usage:
  metrics.py report --tp 40 --fp 10 --fn 5 --tn 45
  metrics.py report --tp 40 --fp 10 --fn 5 --tn 45 --json

Reports precision, recall, specificity, F1, accuracy, balanced accuracy and
Matthews correlation coefficient. Undefined ratios return None and are printed
as "n/a" rather than 0, so an absent class cannot look like a perfect score.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class MetricError(ValueError):
    pass


def _div(num: float, den: float) -> float | None:
    return None if den == 0 else num / den


def report(tp: int, fp: int, fn: int, tn: int) -> dict:
    if min(tp, fp, fn, tn) < 0:
        raise MetricError("confusion-matrix counts must be non-negative")
    total = tp + fp + fn + tn
    if total == 0:
        raise MetricError("confusion matrix is empty")
    precision = _div(tp, tp + fp)
    recall = _div(tp, tp + fn)
    specificity = _div(tn, tn + fp)
    f1 = None
    if precision is not None and recall is not None and precision + recall > 0:
        f1 = 2 * precision * recall / (precision + recall)
    accuracy = (tp + tn) / total
    balanced = None
    if recall is not None and specificity is not None:
        balanced = (recall + specificity) / 2
    denominator = math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    mcc = None if denominator == 0 else (tp * tn - fp * fn) / denominator
    return {
        "tp": tp, "fp": fp, "fn": fn, "tn": tn, "support": total,
        "precision": precision, "recall": recall, "specificity": specificity,
        "f1": f1, "accuracy": accuracy, "balanced_accuracy": balanced,
        "mcc": mcc,
        "prevalence": (tp + fn) / total,
        "predicted_positive_rate": (tp + fp) / total,
    }


def _fmt(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.4f}"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("report")
    p.add_argument("--tp", type=int, required=True)
    p.add_argument("--fp", type=int, required=True)
    p.add_argument("--fn", type=int, required=True)
    p.add_argument("--tn", type=int, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        data = report(args.tp, args.fp, args.fn, args.tn)
    except MetricError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    print(f"support {data['support']}  prevalence {_fmt(data['prevalence'])}")
    print(f"precision           {_fmt(data['precision'])}")
    print(f"recall              {_fmt(data['recall'])}")
    print(f"specificity         {_fmt(data['specificity'])}")
    print(f"f1                  {_fmt(data['f1'])}")
    print(f"accuracy            {_fmt(data['accuracy'])}")
    print(f"balanced accuracy   {_fmt(data['balanced_accuracy'])}")
    print(f"mcc                 {_fmt(data['mcc'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
