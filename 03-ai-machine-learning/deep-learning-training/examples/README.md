# Example: convergence and divergence on the same data

```sh
python3 tools/linreg.py fit --demo --epochs 1500
# w = 3.000000
# b = -2.000000
# epochs = 1500
# loss 1 -> 5.65873e-32
# converged
```

Raising the rate past the stability edge:

```sh
python3 tools/linreg.py fit --demo --lr 1000000 --epochs 50
# w = 6000000.000000
# b = -29999987.000000
# epochs = 2
# loss 1 -> 4e+12
# DIVERGED
# exit 1
```

The second run produced numbers; they are not a model. The exit code and the
`DIVERGED` line are the result.

## A realistic dataset

```csv
x,y
0,1
1,3
2,5
3,7
```

```sh
python3 tools/linreg.py fit --csv data.csv --lr 0.1 --epochs 1000
# w ≈ 2, b ≈ 1  (y = 2x + 1)
```

Recover the coefficients, then compare with a held-out split before claiming
predictive performance.
