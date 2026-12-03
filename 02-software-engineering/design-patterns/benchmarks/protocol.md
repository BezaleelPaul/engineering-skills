# Benchmark protocol — design quality

Baseline: reviewer reading a diff.

## Tasks

- easy: reduce a 12-branch function below 10 with tests green
- medium: decide whether two similar modules should be abstracted
- hard: refactor a god function whose tests are weak, without changing behaviour

## Metrics

| Metric | Definition |
|---|---|
| complexity delta | before/after for touched functions |
| behaviour preserved | full suite green |
| abstraction cost | new concepts introduced vs branches removed |
| review time | minutes to approve |

## Procedure

1. Use a real historical refactor as ground truth.
2. Compare baseline and treatment on the same diff.
3. Penalise refactors that add concepts without removing branches.

## Status

Unbenchmarked. A 5-diff set from the repository's own history is the first run.
