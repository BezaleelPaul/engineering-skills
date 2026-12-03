# Benchmark protocol — test quality

Baseline: suite with no assertion audit.

## Tasks

- easy: find the one vacuous test in a 20-test file
- medium: convert a flaky sleep-based test to deterministic
- hard: given a bug fix with no test, write a regression that fails on revert

## Metrics

| Metric | Definition |
|---|---|
| vacuous tests removed | count, verified by rerun |
| mutation score | mutants killed by the suite on a small module |
| flake rate | failures per 50 runs |
| regression quality | test fails when the fix is reverted |

## Procedure

1. Measure mutation score before and after the skill is applied.
2. Run each suite 50 times to estimate flake rate.
3. Use a real reverted fix as the regression task.

## Status

Unbenchmarked. Mutation score needs `mutmut` installed; the rest runs with the
bundled tool.
