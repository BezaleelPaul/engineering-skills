# Example: life and spectrum damage

```sh
python3 tools/fatigue.py sn --amplitude 200 --sigma-f 900 --b -0.1
# cycles to failure  1.70253e+06
# reversals          3.40506e+06
```

```sh
python3 tools/fatigue.py miner --block 10000:200000 --block 5000:50000
#   10000 / 200000 = damage 0.0500
#   5000 / 50000 = damage 0.1000
# total damage  0.1500 (limit 1)
# safe
```

Interpretation: the spectrum consumes 15% of the damage budget. Adding
`--block 90000:50000` raises damage to 1.95 and the tool exits 1 with
`FAILURE PREDICTED`.

## Margin, not certainty

A damage of 0.15 looks comfortable, but Miner's rule ignores order and
interaction. Apply a life factor of 2–10 for safety-relevant parts; the computed
number is a screening estimate.
