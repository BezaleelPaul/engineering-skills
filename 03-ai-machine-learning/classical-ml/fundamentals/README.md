# Fundamentals

## The matrix

```
              predicted +
          ┌──────────┬──────────┐
actual +  │    TP    │    FN    │
          ├──────────┼──────────┤
actual -  │    FP    │    TN    │
          └──────────┴──────────┘
```

Every metric is a ratio over these four cells; the only difference is which
errors it weights.

## The ratios

| Metric | Formula | Answers |
|---|---|---|
| precision | TP/(TP+FP) | when it says positive, how often is it right? |
| recall | TP/(TP+FN) | of the real positives, how many did it catch? |
| specificity | TN/(TN+FP) | of the real negatives, how many did it leave alone? |
| accuracy | (TP+TN)/total | overall, but blind to base rate |
| balanced accuracy | (recall+specificity)/2 | per-class average, robust to imbalance |
| F1 | 2PR/(P+R) | harmonic mean; hides the trade-off |
| MCC | (TP·TN−FP·FN)/√((TP+FP)(TP+FN)(TN+FP)(TN+FN)) | one number in [−1,1] |

Undefined denominators return `None`. Precision with no positive predictions is
undefined, not zero: the model made no claim.

## Base rate

Prevalence changes what accuracy means. With 1% positives, a model that always
says "negative" is 99% accurate and useless. Report prevalence with every score.

## Thresholds

A classifier outputs a score; the threshold turns it into a decision. The right
threshold minimises expected cost:

```
cost = FP_rate · C_fp + FN_rate · C_fn
```

Set the costs first, then pick the threshold.
