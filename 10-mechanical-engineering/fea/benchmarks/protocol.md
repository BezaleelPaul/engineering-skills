# Benchmark protocol — finite element analysis

Baseline: run the solver and trust the colour plot.

## Tasks

- easy: reproduce an exact 1D bar case
- medium: mesh convergence for a stressed plate
- hard: a re-entrant corner where peak stress never converges

## Metrics

| Metric | Definition |
|---|---|
| verification | exact/hand case reproduced |
| equilibrium | reactions balance loads |
| convergence | quantity of interest stabilises |
| singularity | reported as nominal + factor, not peak |
| record | model, mesh and version kept |

## Procedure

1. Provide three models, one with an unverifiable singularity.
2. Baseline vs treatment.
3. Score the verification and the singularity handling.

## Status

Unbenchmarked. The singularity case is the discriminating task.
