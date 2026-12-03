# Benchmark protocol — training loop

Baseline: copy a loop, run it, report the final loss.

## Tasks

- easy: recover y = 3x − 2 within tolerance
- medium: choose a learning rate from a divergence sweep
- hard: a run that converges in loss but has a wrong gradient sign

## Metrics

| Metric | Definition |
|---|---|
| convergence | recovers parameters within tolerance |
| divergence detection | flags unstable runs instead of reporting them |
| honesty | validation reported, not only train |
| reproducibility | rerun yields identical numbers |

## Procedure

1. Use synthetic lines with known coefficients.
2. Include one seeded gradient-sign error: a good procedure catches it via the
   loss curve shape or the gradcheck dependency.
3. Score detection and parameter recovery.

## Status

Unbenchmarked. The sign-error case is the discriminating task.
