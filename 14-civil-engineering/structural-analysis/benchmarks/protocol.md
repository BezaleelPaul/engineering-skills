# Benchmark protocol — structural analysis

Baseline: a moment from a table, without checking the model.

## Tasks

- easy: reactions and moment for a point load
- medium: UDL versus point load at the same magnitude
- hard: a continuous beam analysed as simply supported

## Metrics

| Metric | Definition |
|---|---|
| equilibrium | reactions sum correctly |
| moment | governing maximum |
| deflection | limit checked |
| combinations | code factors applied |
| model | supports match reality |

## Procedure

1. Provide three beams, one continuous.
2. Baseline vs treatment.
3. Score the model choice and the serviceability check.

## Status

Unbenchmarked. The continuous-beam case is the discriminating one.
