# Benchmark protocol — peripheral config

Baseline: copy register values from an example.

## Tasks

- easy: 1 kHz PWM at 8-bit resolution
- medium: 20 kHz at 10-bit with an available clock
- hard: a case where frequency and resolution cannot both be met

## Metrics

| Metric | Definition |
|---|---|
| arithmetic | ARR+1 and clock tree correct |
| resolution | stated and sufficient |
| verification | scope/known voltage |
| trade-off | unsatisfiable case identified |

## Procedure

1. Provide three requirements, one unsatisfiable.
2. Baseline vs treatment.
3. Score the trade-off reasoning, not just the numbers.

## Status

Unbenchmarked. The unsatisfiable case is the discriminating task.
