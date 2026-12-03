# Example: second-order convergence

A solver whose exact answer is 2, with a second-order error term `3h²`:

```sh
python3 tools/convergence.py fit --h 0.1,0.05,0.025 \
    --value 2.03,2.0075,2.001875
```

```
observed order    p = 2.0
refinement ratio  r = 2.0
extrapolated      2
GCI (Fs=1.25)     0.1171%
trend             converging
```

Reading: the observed order matches a second-order scheme, the extrapolation
recovers 2.0 exactly, and the discretisation uncertainty is ~0.12%.

## A divergent case

```sh
python3 tools/convergence.py fit --h 0.1,0.05,0.025 --value 11,21,41
# observed order p = -1.0
# trend diverging
# exit 1
```

Refining the grid makes it worse. That is a solver or setup problem, not a
resolution problem; no amount of extra cells fixes a negative order.

## Reporting line

"Result 2.000 (GCI 0.12%, three grids h=0.1/0.05/0.025, observed order 2.0)."
The number, its uncertainty, and the evidence in one sentence.
