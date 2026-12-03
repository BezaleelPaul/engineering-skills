# Benchmark protocol — motherboard design

Baseline: rails sized on average current.

## Tasks

- easy: VRM per-phase current and margin
- medium: rail budget and the dominant rail
- hard: a transient droop that a bigger average rating does not fix

## Metrics

| Metric | Definition |
|---|---|
| budget | rails and worst-case currents |
| phases | per-phase margin at temperature |
| sequencing | order and monitoring |
| PDN | target impedance from droop |
| measurement | ripple, droop, temperature |

## Procedure

1. Provide three boards, one transient-limited.
2. Baseline vs treatment.
3. Score the PDN reasoning and the measurement.

## Status

Unbenchmarked. The transient-droop case is the discriminating one.
