# Benchmark protocol — pipe flow

Baseline: guess a friction factor and size the pump.

## Tasks

- easy: Reynolds number and regime
- medium: pressure drop with major and minor losses
- hard: a duty point where cavitation, not head, is the limit

## Metrics

| Metric | Definition |
|---|---|
| regime | Re computed, `f` method matches |
| losses | major and minor both included |
| duty | pump curve matched to the system curve |
| NPSH | margin checked at the hottest case |
| measurement | flow and pressure confirmed |

## Procedure

1. Provide three lines, one fitting-dominated.
2. Baseline vs treatment.
3. Score the loss accounting and the NPSH check.

## Status

Unbenchmarked. The cavitation case is the discriminating task.
