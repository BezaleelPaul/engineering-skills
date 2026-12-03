# Procedure: exact discrete computation

1. Identify the structure: divisibility, modular ring, or counting.
2. Write the preconditions (modulus positive, gcd = 1 for inverses, k ≤ n).
3. Estimate the magnitude (powers of two are a good mental unit).
4. Compute with `tools/discrete.py`.
5. Interpret the number in one sentence: what it counts, under which model.
6. Recompute with an independent formula if the result gates a decision.

**Acceptance:** exact result, preconditions checked, interpretation stated.

**Stop:** precondition fails (e.g. non-coprime modulus) — re-model instead of
forcing the operation.

**Rollback:** none; record the failed precondition as a finding.

**Handoff:** for complexity bounds and algorithm choice, continue to
`algorithm-selection`.
