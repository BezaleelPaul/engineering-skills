# Procedure: selecting an algorithm

1. Measure or estimate the real input sizes; write `n_min` and `n_max` down.
2. Write the constraint: p99 latency, peak RSS, or throughput target.
3. List candidates and their expected complexity at `n_max`.
4. Remove any candidate that cannot meet memory or correctness.
5. Build one harness that runs every candidate on identical inputs.
6. Collect `(n, seconds)` at four sizes spanning at least 8×.
7. Fit the exponent with `tools/bench_scale.py`.
8. Compare the slope with the predicted exponent (±0.3) and the absolute time at
   `n_max`.
9. Choose, and write a short decision record.

**Acceptance:** slope matches within ±0.3, r² ≥ 0.95, and the budget is met at
`n_max`.

**Stop:** candidates within 10% at `n_max` → prefer the simpler implementation.

**Rollback:** keep the old implementation behind a flag until correctness tests
pass; revert the flag, not the code.

**Invalidation:** re-run if the input distribution, hardware or data structure
changes.
