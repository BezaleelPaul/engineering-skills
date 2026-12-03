# Benchmark protocol — simulation verification

Baseline: report the finest-grid value with no study.

## Tasks

- easy: run a three-grid study on a second-order solver
- medium: catch a solver whose order is below theory
- hard: a case with a singular point where pointwise order misleads

## Metrics

| Metric | Definition |
|---|---|
| order agreement | observed vs theoretical |
| GCI reported | uncertainty stated with the value |
| divergence caught | negative order identified |
| reproducibility | inputs allow exact rerun |

## Procedure

1. Provide three synthetic solvers with known exact answers.
2. Baseline vs treatment on the same outputs.
3. Score whether a GCI is reported and whether a divergent case is caught.

## Status

Unbenchmarked. The singular-point case is the discriminating task.
