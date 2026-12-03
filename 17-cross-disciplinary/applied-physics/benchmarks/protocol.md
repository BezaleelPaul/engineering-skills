# Benchmark protocol — applied physics

Baseline: engineer with a calculator and no dimensional check.

## Tasks

- easy: convert 57.6 kWh to joules
- medium: catch a kW/kWh error in a cooling calculation
- hard: a multi-unit design (psi, hp, BTU) where one conversion is wrong

## Metrics

| Metric | Definition |
|---|---|
| error detection | seeded unit errors found / total |
| conversion accuracy | relative error vs reference |
| time | minutes to a verified result |
| explanation | states the assumption that dominates |

## Procedure

1. Seed 10 calculations with known unit defects.
2. Run baseline and treatment on identical sheets.
3. Score detection and false positives.

## Status

Unbenchmarked. A 10-item unit-error set is enough for a first run.
