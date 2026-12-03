# Benchmark protocol — statistical inference

Baseline: analyst with no stated procedure.

## Tasks

- easy: size a two-proportion test for a 10 → 20% lift
- medium: fixed n, compute MDE, decide whether the test is worth running
- hard: an inconclusive result where the correct action is "do not ship"

## Metrics

| Metric | Definition |
|---|---|
| design correctness | alpha, power, n and metric stated before data |
| decision correctness | matches the CI-based rule |
| overclaim rate | reports a conclusion the design cannot support |
| reporting completeness | n, effect, CI, test all present |

## Procedure

1. Give both arms the same scenario; no skill vs skill loaded.
2. Score the design and the final report blind.
3. Repeat each task 3 times to see variance in the reasoning.

## Status

Unbenchmarked. Level 3 requires a measured reduction in overclaim rate.
