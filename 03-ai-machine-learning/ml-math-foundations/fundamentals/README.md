# Fundamentals

## Softmax

```
p_i = exp(z_i - max(z)) / sum_j exp(z_j - max(z))
```

Subtracting the maximum is not an optimisation; it is what keeps the
exponentiation finite. The result is unchanged mathematically.

## Cross-entropy

```
L = -log p_target
```

Computed from logits it is `logsumexp(z) - z_target`, which never takes
`log(0)`.

## Gradient

```
dL/dz_i = p_i - 1[i = target]
```

Two invariants follow: the gradient sums to zero, and it lies in `[-1, 1]`.

## Finite differences

```
dL/dz_i ≈ (L(z + eps·e_i) - L(z - eps·e_i)) / (2·eps)
```

Central differences have error O(eps²); too small an eps is dominated by
floating-point round-off. 1e-6 is the usual working value for float64.

## Why level 2

The derivation is standard; the engineering is verifying it on the actual code
path, with stability and invariants, before it enters a training loop.
