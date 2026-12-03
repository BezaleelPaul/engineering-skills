# Benchmark protocol — concurrency review

Baseline: code review without a lock-order list.

## Tasks

- easy: name the three hazards in a short threaded example
- medium: find an inversion in two worker paths and fix the order
- hard: a three-lock cycle plus a callback that hides a fourth edge

## Metrics

| Metric | Definition |
|---|---|
| cycle detection | real inversions found / total |
| false positives | reported cycles that are not reachable |
| fix correctness | no cycle after reordering |
| regression test | deterministic test fails on the old order |

## Procedure

1. Seed 3 inversion scenarios, one involving a callback.
2. Run baseline vs treatment on the same code.
3. Score detection and false positives separately.

## Status

Unbenchmarked. The callback case is the discriminating task.
