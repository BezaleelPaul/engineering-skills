# Example: validate before you trust

```sh
python3 tools/sim.py queue --arrival 0.8 --service 1.0 --customers 50000 --seed 1
# sim wait 3.6940  theory 4.0000  util 0.795
```

M/M/1 at `ρ = 0.8` predicts a 4.0 mean wait. The simulation gives 3.69 with
utilisation 0.795 — a 7% gap, consistent with sampling error and a slightly low
utilisation estimate over a finite run. That agreement is what licenses the model
to be extended.

## Converging

Run 5,000, 50,000 and 500,000 customers. The estimate should move toward 4.0 and
the spread across seeds should shrink. If it does not, the model or the
implementation is wrong, and more runs will only make the wrong answer more
precise.

## Comparing scenarios

To test whether a second server helps, run both scenarios with the same seed
stream. The shared randomness cancels, and the difference is the effect. Comparing
scenario A on seed 1 with scenario B on seed 2 measures the seeds as much as the
change.

## The interval is the result

A single run of 3.69 is not "wait is 3.69". It is one sample from a distribution
whose mean is near 4.0. Reporting the interval is the difference between a
measurement and a number.
