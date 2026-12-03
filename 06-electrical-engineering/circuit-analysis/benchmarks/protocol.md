# Benchmark protocol — circuit analysis

Baseline: engineer with a calculator and no procedure.

## Tasks

- easy: 12 V → 3.3 V divider with 1% resistors and a stated load
- medium: sensor bias network with a 10 kΩ source-impedance limit
- hard: an RC timing circuit where tolerance and leakage make the nominal value
  fail the spec

## Metrics

| Metric | Definition |
|---|---|
| numerical correctness | within 2% of an independent solve |
| worst-case handling | tolerance and load included |
| power check | all resistors derated |
| build success | measured output inside the predicted band |

## Procedure

1. Score the written design before any build.
2. Build both arms if hardware is available; otherwise score the calculation.
3. Report errors by category, not just pass/fail.

## Status

Unbenchmarked. Hardware runs need a bench with a DMM and a scope.
