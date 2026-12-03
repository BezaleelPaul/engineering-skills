---
name: ml-math-foundations
description: The numerical core under learning - stable softmax, cross-entropy, analytic gradients verified by finite differences, and the linear algebra that makes them work. Use when implementing a loss or gradient by hand, when a model's loss is NaN or flat, or when checking a derivation before trusting a training run.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Every learning algorithm reduces to a function, a loss and a gradient. This skill
makes those three checkable in isolation, before a training loop hides the bug.

Taxonomy subdomain: `ai.math-foundations` (prerequisite `cs.discrete-mathematics`).

# 2. Prerequisite knowledge

- Vectors, matrices, dot products, matrix multiplication
- Partial derivatives and the chain rule
- Probability distributions and logarithms
- `discrete-mathematics` for the numeric hygiene

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute a softmax and cross-entropy by hand for small inputs |
| 2 Intermediate | Derive and verify the gradient; keep the computation numerically stable |
| 3 Advanced | Derive attention/backprop through a network; analyse conditioning and convergence |
| 4 Expert | New theory or numerical methods with measured impact |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/softmax.py    probs / ce / gradcheck / demo
tests/test_softmax.py
```

Pure standard library; `math.exp` and `math.log` only. The gradient check uses
central differences with `eps = 1e-6`.

# 5. Engineering methodology

1. **Write the forward function in the log domain** where possible.
2. **Shift by the maximum** before exponentiating; never exponentiate raw logits.
3. **Derive the gradient analytically**, then verify against finite differences.
4. **Check invariants**: probabilities sum to 1, gradient sums to 0, loss is
   non-negative.
5. **Only then** put it in a training loop.

# 6. Practical implementation procedures

1. Compute probabilities and loss:

   ```sh
   python3 tools/softmax.py probs --logits 2,1,0.1
   # [0.6590011389, 0.2424329707, 0.0985658905]

   python3 tools/softmax.py ce --logits 2,1,0.1 --target 0
   # 0.4170299541
   ```

2. Verify the gradient:

   ```sh
   python3 tools/softmax.py gradcheck --logits 2,1,0.1 --target 0
   # max_rel_diff 7.755e-11
   # PASS
   ```

3. If the check fails, inspect the sign and the subtracted one-hot term
   (`dl/dz = p - y`).
4. Only after PASS, wire the loss into training.

**Acceptance:** `PASS` from `gradcheck`, probabilities summing to 1 within 1e-12,
and finite values for logits up to ±1000.

**Stop condition:** NaN or infinite loss — stop; find the overflow before
tuning anything. **Rollback:** keep the last verified implementation; a failing
gradient check is not a tuning problem.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| `math.exp` overflow | exponentiated raw logits | subtract the max first |
| Loss NaN after a few steps | `log(0)` from underflow | compute CE from logits via log-sum-exp |
| Gradient check passes at one point only | accidental symmetry | test at least three logit vectors |
| Gradient sign inverted | used `y - p` | it is `p - y` |
| Softmax of all zeros not uniform | misshifted by a constant | shifting must not change probabilities |
| Finite differences noisy | eps too small (round-off) or too large (curvature) | 1e-6 is the working default |

# 8. Real-world examples

A three-class classifier with logits `[2, 1, 0.1]` and target class 0:

- probabilities `[0.659, 0.242, 0.099]`
- cross-entropy `0.417`
- analytic gradient `[-0.341, 0.242, 0.099]`, which sums to zero and matches the
  numeric gradient to 1e-10.

The sum-to-zero property is a free invariant test: a gradient that does not sum
to zero is wrong, regardless of the loss value.

# 9. Safety and reliability considerations

- Numerical stability is a correctness property: an unstable softmax can look
  fine on small tests and produce NaN in production.
- Do not tune hyperparameters to hide a failing gradient check.
- When porting to a framework, keep this reference implementation and compare
  outputs on fixed inputs.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- The learner implements softmax + CE from scratch and passes gradcheck on three
  inputs.
- A reviewer can reproduce the probabilities and the check with one command.

# 11. Sources and attribution

- Deisenroth, Faisal & Ong, *Mathematics for Machine Learning* — linear algebra
  and gradients.
- Goodfellow, Bengio & Courville, *Deep Learning*, Part I — numerical
  computation and backpropagation.
- Python `math` documentation — the floating-point primitives used here.

# 12. Competency requirements for progression

- **L1:** compute softmax and CE for a small vector.
- **L2:** derive and verify a gradient; keep it stable.
- **L3:** differentiate through a full network and diagnose conditioning.
- **L4:** contribute new numerical methods or theory.
