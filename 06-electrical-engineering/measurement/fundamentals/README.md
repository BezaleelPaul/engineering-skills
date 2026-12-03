# Fundamentals

## Accuracy, precision, resolution

- **Accuracy**: closeness to the true value (a budget property).
- **Precision**: spread of repeated readings (a statistical property).
- **Resolution**: the smallest display increment; half of it is a rectangular
  uncertainty, not zero.

## Type A and type B

| Type | Source | Standard uncertainty |
|---|---|---|
| A | repeated observations | standard error of the mean |
| B | datasheet, assumption | bound ÷ divisor |

Divisors: rectangular √3, triangular √6, normal (k given) divide by k.

## Combination

Independent components combine in root-sum-square:

```
u_c = sqrt(u1² + u2² + ...)
U = k · u_c
```

Correlated components must not be RSS'd blindly; that requires a covariance term.

## Coverage factor

`k = 2` gives roughly 95% for a normal distribution. State `k`; an unqualified
"±" is ambiguous.

## Reporting

```
V = 4.98 V ± 0.03 V (k = 2)
```

with the budget (repeatability, instrument, resolution, temperature) available.
