# Example: a failing gradient, then a passing one

Correct gradient (`p - onehot`):

```sh
python3 tools/softmax.py gradcheck --logits 2,1,0.1 --target 0
# max_abs_diff 1.1e-10
# max_rel_diff 7.8e-11
# PASS
```

A common wrong derivation (`onehot - p`) flips the sign. The check would report a
relative error near 2.0, not a small number — that magnitude is the tell.

## Stability check

```sh
python3 tools/softmax.py probs --logits 1000,1001
# [0.2689414214, 0.7310585786]
```

Without the max-shift, `math.exp(1001)` raises `OverflowError`. The shift makes
the same probabilities computable.

## Sum-to-zero invariant

```sh
python3 tools/softmax.py gradcheck --logits -3,5,2,0.5 --target 3
# PASS
```

For every passing case, `sum(analytic) == 0`. Add it as an assertion in tests;
it catches sign and normalisation errors that a single-point comparison can miss.
