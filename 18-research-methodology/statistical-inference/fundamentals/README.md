# Fundamentals

## Error types

| Reality | Reject H0 | Fail to reject |
|---|---|---|
| H0 true | type I error (α) | correct |
| H1 true | correct (power) | type II error (β) |

Power = 1 − β. Conventionally α = 0.05, power = 0.8, but these are choices with
costs: a false positive may ship a regression, a false negative may abandon a
real improvement.

## What a p-value is

The probability of data at least as extreme as observed, **given H0**. It is not
the probability that H0 is true, and it says nothing about effect size.

## Sample size intuition

Detecting smaller effects costs quadratically more samples:

```
n ∝ (z_α/2 + z_β)² · variance / effect²
```

Halving the effect quadruples n. This is why "just run it longer" is not a
strategy unless the effect is large.

## Confidence intervals

A 95% CI is a range that would contain the true effect in 95% of repeated
experiments. Report it next to every estimate; it carries both size and
precision.

## Multiple comparisons

With 20 independent tests at α = 0.05, expect one false positive. Pre-register
one primary metric or correct with Holm/Bonferroni.
