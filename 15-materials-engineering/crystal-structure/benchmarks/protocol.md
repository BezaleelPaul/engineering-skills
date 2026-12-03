# Benchmark protocol — structure check

Baseline: look up density without checking consistency.

## Tasks

- easy: packing factor for FCC
- medium: compute density from radius and compare with handbook
- hard: a wrong structure assignment that density exposes

## Metrics

| Metric | Definition |
|---|---|
| geometry | lattice parameter and APF correct |
| density agreement | within a few percent of reference |
| diagnosis | wrong assumption identified |
| assumption stated | pure, ideal spheres |

## Procedure

1. Provide three materials, one with a seeded structure error.
2. Baseline vs treatment.
3. Score density agreement and whether the error was diagnosed, not just reported.

## Status

Unbenchmarked. The seeded-structure case is the discriminating task.
