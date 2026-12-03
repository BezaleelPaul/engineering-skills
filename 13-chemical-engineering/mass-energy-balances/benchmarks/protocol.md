# Benchmark protocol — mass and energy balances

Baseline: a flowsheet that "looks right".

## Tasks

- easy: mix two streams and check the composition
- medium: recycle conversion with the feasibility constraint
- hard: an inert accumulating in a loop with no purge

## Metrics

| Metric | Definition |
|---|---|
| basis | stated and consistent |
| closure | total and component balances |
| recycle | feasibility checked |
| energy | enthalpies, not temperatures |
| DOF | counted before solving |

## Procedure

1. Provide three flowsheets, one with an infeasible recycle.
2. Baseline vs treatment.
3. Score the closure and the recycle constraint.

## Status

Unbenchmarked. The infeasible recycle is the discriminating case.
