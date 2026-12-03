# Benchmark protocol — fatigue checks

Baseline: compare peak stress to yield only.

## Tasks

- easy: life from amplitude and Basquin constants
- medium: Miner damage for a two-block spectrum
- hard: a spectrum that passes peak-stress but fails in fatigue

## Metrics

| Metric | Definition |
|---|---|
| mode selection | fatigue considered when cyclic |
| life accuracy | matches S-N curve |
| damage | Miner sum correct |
| margin | design factor applied and stated |

## Procedure

1. Provide three load histories, one static-only trap.
2. Baseline vs treatment.
3. Score whether fatigue was checked and the margin stated.

## Status

Unbenchmarked. The static-trap case is the discriminating task.
