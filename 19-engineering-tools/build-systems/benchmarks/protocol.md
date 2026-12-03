# Benchmark protocol — build reproducibility

Baseline: one build, no comparison.

## Tasks

- easy: build from a lockfile twice and compare
- medium: find and fix a timestamp embedded in an artifact
- hard: a build that reads the network or `$HOME` implicitly

## Metrics

| Metric | Definition |
|---|---|
| identical rebuild | hash comparison passes |
| inputs declared | toolchain, deps, env pinned |
| leaks found | hidden inputs identified |
| cache efficiency | key is input-derived |

## Procedure

1. Use a small C or Python project with seeded non-determinism.
2. Baseline vs treatment.
3. Score identical rebuild and whether the leak was found, not just ignored.

## Status

Unbenchmarked. The hidden-input case is the discriminating task.
