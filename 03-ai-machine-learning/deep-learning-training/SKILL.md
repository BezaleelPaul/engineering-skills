---
name: deep-learning-training
description: Train a model and know whether it actually learned - gradient descent from scratch, learning-rate and feature-scaling effects, loss-curve diagnosis and divergence detection. Use when a loss is flat or NaN, when tuning a learning rate, when a training run looks fine but the model is useless, or before scaling a loop to a real dataset.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Training is an optimisation loop with failure modes that look like success. This
skill runs a small, transparent loop, reads the loss curve, and refuses to call a
diverged run "trained".

Taxonomy subdomain: `ai.deep-learning` (prerequisites `ai.math-foundations`,
`cs.algorithms`).

# 2. Prerequisite knowledge

- Loss functions and gradients (`ml-math-foundations`)
- Gradient descent and the learning rate
- Feature scaling and why it changes conditioning
- Train/validation split (`statistical-inference` for the evaluation side)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Implement gradient descent for a linear model |
| 2 Intermediate | Scale features, choose a learning rate, diagnose curves, detect divergence |
| 3 Advanced | Design training regimes under compute/memory budgets; diagnose instability in deep networks |
| 4 Expert | New optimisation or training methods with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/linreg.py    gradient descent with standardisation, loss curve, divergence flag
tests/test_linreg.py
```

Pure standard library. The model is deliberately small: the point is the loop and
its diagnosis, not the model.

# 5. Engineering methodology

1. **Scale features before optimising.** Standardisation turns an ill-conditioned
   problem into a well-conditioned one.
2. **Start with a learning rate that is small but not zero**; increase until the
   loss stops decreasing monotonically, then back off.
3. **Read the curve in three parts**: initial drop (learning), plateau
   (convergence or capacity limit), rise (divergence or too-high LR).
4. **Compare train and validation**, never train alone.
5. **Record hyperparameters with the result**; a metric without them is not
   reproducible.

# 6. Practical implementation procedures

1. Fit the reference model:

   ```sh
   python3 tools/linreg.py fit --demo --epochs 1500
   # w = 3.000000  b = -2.000000
   # loss 1 -> 5.66e-32
   # converged
   ```

2. Raise the learning rate until it diverges, to find the ceiling:

   ```sh
   python3 tools/linreg.py fit --demo --lr 1000000 --epochs 50
   # DIVERGED (exit 1)
   ```

3. Choose a rate an order of magnitude below the divergence point.
4. Confirm the final loss is below the initial loss by at least 100×.
5. Evaluate on held-out data; report train and validation together.
6. Save the hyperparameters and the data split reference with the result.

**Acceptance:** converged (`exit 0`), final loss < initial/100, recovered
parameters within tolerance on synthetic data, validation reported.

**Stop condition:** `DIVERGED`, NaN, or a loss that does not decrease in 10
epochs — stop and fix the rate/scaling, do not add epochs. **Rollback:** return to
the last converged configuration; keep the divergence case as a regression test.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Loss NaN | learning rate too high or unstable loss | lower LR, check stability |
| Loss flat from the start | LR near zero or features unscaled | scale, raise LR |
| Loss decreases then explodes | LR at the stability edge | halve it |
| Train loss falls, validation rises | overfitting | regularise, get more data |
| "Converged" at a bad value | capacity or wrong model | check the residual structure |
| Results not reproducible | no seed, no split recorded | record both |

# 8. Real-world examples

Fitting `y = 3x − 2` with standardisation and `lr = 0.1`:

```
w = 3.000000, b = -2.000000
loss 1 -> 5.66e-32
converged
```

The same data with `lr = 1e6` reaches a loss of 4e12 in two epochs and is
flagged `DIVERGED` with exit 1. That flag is the difference between a tool and a
number generator: the tool will not hand back `w = 6e6` as a model.

# 9. Safety and reliability considerations

- Divergence is a configuration error, not a data property; do not "fix" it by
  clipping the reported loss.
- Never evaluate on the training split and call it performance.
- Keep runs reproducible: seed, split hash, hyperparameters, library versions.
- Training on sensitive data requires the governance controls from
  `de.data-quality-governance`.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- The learner recovers known parameters within tolerance and produces a
  divergence case deliberately.
- A reviewer can rerun the exact command and get the same numbers.

# 11. Sources and attribution

- Goodfellow, Bengio & Courville, *Deep Learning* — optimisation and training
  practice.
- Karpathy, *micrograd* — a minimal autograd/training loop for intuition.
- PyTorch documentation — optimisation and learning-rate guidance.
- ESR taxonomy: `ai.deep-learning`.

# 12. Competency requirements for progression

- **L1:** implement and run gradient descent.
- **L2:** scale, tune, diagnose and report honestly.
- **L3:** design training for real budgets and instability.
- **L4:** contribute optimisation methods with measured gains.
