# Example: stages from volatility

```sh
python3 tools/separations.py fenske --xd 0.95 --xb 0.05 --alpha 2.5
# minimum stages 6.43  (ratio 361.0)
```

The separation factor is `(0.95/0.05) × (0.95/0.05) = 361`. With `α = 2.5`, that
needs `ln 361 / ln 2.5 ≈ 6.4` theoretical stages at total reflux.

```sh
python3 tools/separations.py alpha --stages 10 --xd 0.95 --xb 0.05
# required alpha 1.8077
```

Ten stages can achieve the same separation at `α = 1.81`. If the real volatility is
1.5, ten stages are not enough — the column is short, and no reflux fixes it.

## The energy side

A real column at 1.3× minimum reflux and 1.2× minimum stages is eight trays. The
reboiler duty scales with reflux, so the "extra stages or more reflux" trade is an
energy decision. That is why the shortcut is not the design; it is the frame for the
design.
