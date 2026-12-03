# Example: sizing a conversion test

Baseline conversion is 10%. The team will act only on a lift of 5 points or more.

```sh
python3 tools/power.py two-proportions --p1 0.10 --p2 0.15
# n per group: 686 (total 1372)
```

If traffic allows only 200 per group, ask what is detectable:

```sh
python3 tools/power.py mde --p1 0.10 --n 200
# minimum detectable difference: 0.1173 absolute (11.73 points)
# meaning: with n=200 per group you can only detect 0.100 -> 0.217
```

Conclusion: 200 per group cannot detect the 5-point lift that matters; running
the test would produce a false "no effect". The correct decision is to wait for
traffic or change the metric, not to run an underpowered experiment.

## Report shape

```
Metric: checkout conversion; alpha .05, power .8, two-sided
n: 686/group (planned 700, 2% over)
Result: 10.4% vs 12.1%, +1.7 pts, 95% CI [-0.1, +3.5]
Decision: inconclusive for the 5-pt threshold; do not ship
```
