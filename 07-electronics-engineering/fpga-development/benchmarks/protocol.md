# Benchmark protocol — FPGA timing

Baseline: simulate, synthesise, and see whether it runs.

## Tasks

- easy: setup slack for a path and period
- medium: a design that meets at half the target frequency
- hard: a hold violation that slowing the clock does not fix

## Metrics

| Metric | Definition |
|---|---|
| budget | setup and hold computed separately |
| fix | pipelining or skew chosen correctly |
| CDC | synchroniser or FIFO at every crossing |
| constraints | no unconstrained paths |
| hardware | tested at the target clock |

## Procedure

1. Provide three designs, one with a hold failure.
2. Baseline vs treatment.
3. Score the fix and the CDC handling, not just the slack number.

## Status

Unbenchmarked. The hold case is the discriminating task.
