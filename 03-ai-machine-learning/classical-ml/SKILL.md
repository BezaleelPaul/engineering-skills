---
name: classical-ml
description: Evaluate a classifier honestly - confusion matrices, precision/recall trade-offs, imbalance-aware metrics, and thresholds chosen from the decision's cost. Use when reporting model quality, when accuracy looks great but the model is useless, when choosing an operating threshold, or before comparing two models.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A model is a decision rule, and a metric is a claim about it. This skill computes
the metrics from the confusion matrix, refuses to invent a number when a ratio is
undefined, and ties the threshold to what a false positive and false negative
actually cost.

Taxonomy subdomain: `ai.classical-ml` (prerequisite `ai.math-foundations`).

# 2. Prerequisite knowledge

- Confusion matrix: TP, FP, FN, TN
- Precision vs recall as competing errors
- Class imbalance and base rates
- Cross-validation and leakage

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a confusion matrix and compute accuracy, precision, recall |
| 2 Intermediate | Choose metrics and thresholds from costs; detect leakage; handle imbalance |
| 3 Advanced | Calibration, cost-sensitive and sequential evaluation; confidence intervals |
| 4 Expert | New evaluation methods or benchmark design |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/metrics.py    precision, recall, specificity, F1, accuracy, balanced acc, MCC
tests/test_metrics.py
```

Undefined ratios print `n/a` and return `None`; a missing class cannot masquerade
as a perfect score.

# 5. Engineering methodology

1. **Start from the decision**: what does a false positive cost, what does a
   false negative cost?
2. **Pick the metric that reflects that cost**, not the one that looks best.
3. **Report the base rate** next to the score; 99% accuracy on a 1% positive
   rate is zero information.
4. **Choose the threshold from the cost**, not the library default of 0.5.
5. **Compare on the same split**, with the same preprocessing.

# 6. Practical implementation procedures

1. Build the matrix on a held-out set:

   ```sh
   python3 tools/metrics.py report --tp 40 --fp 10 --fn 5 --tn 45
   # precision 0.8000  recall 0.8889  specificity 0.8182
   # f1 0.8421  accuracy 0.8500  balanced 0.8535  mcc 0.7035
   ```

2. Compare with the base rate: prevalence 0.45 here, so accuracy is not inflated
   by a rare class.
3. If the classes are imbalanced, lead with balanced accuracy, MCC or per-class
   recall — not accuracy.
4. Move the threshold and re-print the matrix until the FP/FN mix matches the
   cost.
5. Report the metric, the threshold, the split and the base rate together.

**Acceptance:** the report includes prevalence, a threshold, and a metric that
matches the stated cost; undefined ratios are n/a.

**Stop condition:** a metric improves while the confusion matrix shows the
failure mode you care about getting worse — stop and re-read the matrix.
**Rollback:** keep the previous threshold until the new one is evaluated on the
same split.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| 99% accuracy, useless model | 1% positive rate | report prevalence and recall |
| precision n/a | no positive predictions | report it as undefined, not 0 |
| F1 high, both errors bad | F1 hides the FP/FN split | report precision and recall separately |
| Train score ≫ test score | leakage or overfit | audit features and split |
| Threshold 0.5 chosen by default | library default, not a decision | tune on validation data |
| Different splits compared | optimistic comparison | freeze the split |

# 8. Real-world examples

A screening model with 45% prevalence:

```
tp=40  fp=10  fn=5  tn=45
precision .800   recall .889   specificity .818
accuracy .850    balanced .854   MCC .704
```

If a missed case (FN) costs ten times a false alarm (FP), this threshold is
reasonable. If the cost is reversed, raise the threshold to trade recall for
precision — and say so in the report.

The same matrix with prevalence 1% would need per-class recall to be meaningful;
accuracy alone would be misleading no matter how high it is.

# 9. Safety and reliability considerations

- A metric computed on the training set is a description, not an evaluation.
- Never tune the threshold on the test set; use validation data, then report once.
- For safety-critical screening, report the confusion matrix itself, not a
  composite score.
- State the population and time window; a model evaluated on last year's data may
  not transfer.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a cost statement, the learner picks a metric and threshold and defends it.
- A reviewer can recompute every number from the matrix.

# 11. Sources and attribution

- Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning* —
  classification and evaluation.
- scikit-learn user guide — metric definitions and edge-case behaviour.
- ESR taxonomy: `ai.classical-ml`, prerequisite `ai.math-foundations`.

# 12. Competency requirements for progression

- **L1:** compute the basic metrics correctly.
- **L2:** choose metrics and thresholds from costs; detect leakage.
- **L3:** calibration and cost-sensitive evaluation with intervals.
- **L4:** new evaluation methods or benchmark design.
