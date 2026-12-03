# Benchmark protocol — flight dynamics

Baseline: performance from a pilot report.

## Tasks

- easy: climb rate from excess thrust
- medium: turn radius and load factor
- hard: a turn near the stall or the structural limit

## Metrics

| Metric | Definition |
|---|---|
| condition | mass, altitude, speed stated |
| balance | forces consistent |
| climb/turn | computed with the right equations |
| stall | Vs at the load factor |
| envelope | V-n checked |

## Procedure

1. Provide three conditions, one near the envelope.
2. Baseline vs treatment.
3. Score the load-factor and stall reasoning.

## Status

Unbenchmarked. The near-envelope case is the discriminating one.
