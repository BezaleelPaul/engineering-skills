# Example: clearance stack

Two contributions, `10 ± 0.1` and `−5 ± 0.05`, minimum clearance 0.2:

```sh
python3 tools/stack.py analyse --dim 10:0.1 --dim -5:0.05 --target 0.2
# nominal            5
# worst case         4.85 .. 5.15  (PASS)
# statistical (RSS)  4.8882 .. 5.1118  (PASS)
# target minimum     0.2
```

Both pass, so the design is safe at any volume.

## A case where only RSS passes

```sh
python3 tools/stack.py analyse --dim 10:0.3 --dim -9.5:0.3 --target 0
# nominal            0.5
# worst case         -0.1 .. 1.1  (FAIL)
# statistical (RSS)  0.0758 .. 0.9242  (PASS)
```

At prototype volume there is no statistical assurance: a single worst-case part
can violate the clearance. Tighten the dominant tolerance instead of relying on
RSS.

## Fit note

A 10 mm shaft in a 10 mm bore is not a fit; the tolerance class decides. Pick
`H7/g6` for a sliding fit and verify with the stack once the actual deviations
are known.
