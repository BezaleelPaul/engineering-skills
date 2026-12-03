# Benchmark protocol — ML math

Baseline: implement from memory, trust the first training run.

## Tasks

- easy: compute softmax + CE for three logits
- medium: derive the gradient and pass a finite-difference check
- hard: a subtly wrong gradient that still trains, but worse

## Metrics

| Metric | Definition |
|---|---|
| gradient check | relative error < 1e-6 |
| stability | finite output at logits ±1000 |
| invariant checks | sum-to-zero, probability sum |
| time | minutes to a verified implementation |

## Procedure

1. Seed a sign error in the gradient of a reference implementation.
2. Baseline: run training and judge by loss. Treatment: run gradcheck first.
3. Compare how often the error is caught before training.

## Status

Unbenchmarked. The seeded-sign-error task is a 10-minute first run.
