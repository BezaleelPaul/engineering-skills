# Benchmark protocol — bring-up and validation

Baseline: test until it seems fine.

## Tasks

- easy: coverage of a two-stage plan
- medium: residual defects at a stated rate
- hard: a marginal board that passes bench and fails at temperature

## Metrics

| Metric | Definition |
|---|---|
| order | power, clock, reset, boot, bus, memory, firmware |
| isolation | one change per step |
| coverage | cumulative, with time |
| escapes | DPPM measured |
| qualification | temperature and cycling |

## Procedure

1. Provide three boards, one marginal at temperature.
2. Baseline vs treatment.
3. Score the ordered bring-up and the escape accounting.

## Status

Unbenchmarked. The temperature-marginal board is the discriminating case.
