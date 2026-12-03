# Benchmark protocol — classifier evaluation

Baseline: report accuracy.

## Tasks

- easy: compute precision/recall from a matrix
- medium: pick the metric and threshold from a cost statement
- hard: an imbalanced set where accuracy and MCC disagree

## Metrics

| Metric | Definition |
|---|---|
| metric-cost agreement | chosen metric matches the stated cost |
| edge cases | undefined ratios reported as n/a |
| leakage detected | train/test contamination found |
| decision quality | threshold matches expected cost |

## Procedure

1. Provide three cost statements and three matrices (balanced, imbalanced,
   degenerate).
2. Score the chosen metric and threshold against the stated cost.
3. Treat a 0.5 default threshold as a miss when costs are asymmetric.

## Status

Unbenchmarked. The degenerate matrix task is the fastest calibration.
