# Benchmark protocol — thermal and mechanical

Baseline: a heat sink chosen by size.

## Tasks

- easy: junction temperature for a resistance path
- medium: required sink resistance for a limit
- hard: a design that fails at nominal ambient before any margin

## Metrics

| Metric | Definition |
|---|---|
| path | all resistances stated |
| worst case | ambient and power at the extreme |
| budget | required sink computed |
| airflow | enclosure flow supports the sink |
| cycling | CTE mismatch considered |
| measurement | worst-case temperature recorded |

## Procedure

1. Provide three designs, one over the limit at nominal.
2. Baseline vs treatment.
3. Score the budget and the worst-case measurement.

## Status

Unbenchmarked. The nominal-ambient failure is the discriminating case.
