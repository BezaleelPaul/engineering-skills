# Benchmark protocol — characterization

Baseline: identify a phase from the strongest peak.

## Tasks

- easy: compute d from a measured 2θ
- medium: index three peaks of a cubic phase
- hard: a shifted pattern where strain and displacement are both plausible

## Metrics

| Metric | Definition |
|---|---|
| geometry | correct Bragg/d-spacing |
| indexing | peaks assigned consistently |
| limits stated | detection threshold and sampling |
| overclaim avoided | single-peak identification rejected |

## Procedure

1. Provide three patterns with seeded ambiguity.
2. Baseline vs treatment.
3. Score indexing and whether the report states what remains unknown.

## Status

Unbenchmarked. The shifted-pattern case is the discriminating task.
