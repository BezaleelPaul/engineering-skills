# Procedure: verify a loss and its gradient

1. Write softmax with the max-shift.
2. Write cross-entropy from logits (log-sum-exp), not from probabilities.
3. Assert probabilities sum to 1 and loss >= 0.
4. Derive the gradient on paper; implement it.
5. Run `tools/softmax.py gradcheck` on at least three logit vectors.
6. Confirm the gradient sums to zero for every case.
7. Only then connect to the training loop.

**Acceptance:** `PASS` (relative error < 1e-6) on three inputs, invariants hold.

**Stop:** NaN/inf — fix stability before continuing.

**Rollback:** revert to the last passing implementation; keep the check as a
test so it cannot regress.
