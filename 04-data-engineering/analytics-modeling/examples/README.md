# Example: the average of averages

```sh
python3 tools/metrics.py ratio --num "1,9" --den "1,99"
# correct 0.1000  mean of ratios 0.5455  error +0.4455
```

Group A converts 1 of 1 (100%); group B converts 9 of 99 (9.1%). The mean of the
two rates is 54.6%. The pooled rate is 10 of 100, or 10%. Reporting the first
number overstates conversion by 44 points, and it is not a rounding error — it is
a different question ("how does the average channel perform?") disguised as the
business question.

## Legal rollups

```sh
python3 tools/metrics.py check --type semi-additive --across time
# INVALID  semi-additive metrics cannot be summed across time
```

Summing an inventory balance over seven days produces a number with no meaning.
The tool refuses the rollup, which is the point: the semantic layer should refuse
it too, rather than trusting every dashboard author to remember.

## What the tool cannot do

It cannot tell you whether "revenue" means gross or net, which time zone the day
boundary uses, or whether refunds are subtracted. Those are definition decisions,
and they are where the real disagreements live.
