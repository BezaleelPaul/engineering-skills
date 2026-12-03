# Procedure: evaluate a classifier

1. Freeze a held-out split; confirm no leakage from preprocessing.
2. Build the confusion matrix at the current threshold.
3. Compute the metrics: `tools/metrics.py report ...`.
4. State prevalence and the cost of FP vs FN.
5. Choose the metric that matches the cost; lead with it.
6. Sweep the threshold on validation data; pick by expected cost.
7. Report matrix, threshold, metric, prevalence, split.

**Acceptance:** all numbers reproducible from the matrix; metric justified by
cost; undefined ratios shown as n/a.

**Stop:** the chosen metric improves while the costly error worsens.

**Rollback:** keep the previous threshold until the new one is validated on the
same split.
