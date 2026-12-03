# Benchmark protocol — algorithm selection

Baseline: the simplest correct implementation.

## Tasks

- easy: choose between linear scan and hash lookup for 1k items
- medium: choose a sorting strategy for 10M integers with a 200 MB budget
- hard: a workload where the asymptotically better algorithm loses because of
  constants or memory at the real `n_max`

## Metrics

| Metric | Definition |
|---|---|
| slope error | \|measured exponent − predicted\| |
| fit quality | r² of the log-log fit |
| budget | pass/fail at `n_max` |
| decision correctness | matches an expert review of the same data |

## Procedure

1. Run the task with no skill (intuition only), record the choice and rationale.
2. Run with the skill: require a table of sizes, slope and decision record.
3. Score blind against the expert choice and the budget.

## Status

Unbenchmarked. A first benchmark run is required before this skill moves to
level 3.
