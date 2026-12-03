# Benchmark protocol — architecture review

Baseline: reviewer reading folders and a diagram.

## Tasks

- easy: identify the most-depended-on module in a 30-file package
- medium: find the cycle and propose the smallest seam
- hard: a cycle across a deployable boundary where the obvious fix is wrong

## Metrics

| Metric | Definition |
|---|---|
| cycle detection | true cycles found / total |
| seam quality | extracted module has low fan-out and a clear owner |
| regressions | tests broken by the refactor |
| ADR completeness | context, options, consequences present |

## Procedure

1. Seed a repository with 2 known cycles.
2. Baseline vs treatment on identical copies.
3. Score detection and seam quality independently.

## Status

Unbenchmarked. Pair with a real migration for a meaningful result.
