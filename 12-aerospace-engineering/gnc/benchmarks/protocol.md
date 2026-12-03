# Benchmark protocol — GNC

Baseline: tune the guidance gain until the sim hits.

## Tasks

- easy: PN acceleration for a geometry
- medium: lead angle for a crossing target
- hard: a command that saturates the vehicle

## Metrics

| Metric | Definition |
|---|---|
| separation | nav, guidance, control distinct |
| command | law and limits checked |
| loop | bandwidth and noise considered |
| faults | detection and reversion |
| evidence | 6-DOF and flight test |

## Procedure

1. Provide three geometries, one saturating.
2. Baseline vs treatment.
3. Score the saturation check and the loop separation.

## Status

Unbenchmarked. The saturating case is the discriminating one.
