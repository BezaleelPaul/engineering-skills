# Example: a marginal project

```sh
python3 tools/econ.py npv --rate 0.08 --cashflow -1000,300,300,300,300
# NPV  -6.36 at 8.00%

python3 tools/econ.py irr --cashflow -1000,300,300,300,300
# IRR  7.72%

python3 tools/econ.py payback --cashflow -1000,300,300,300,300
# payback  3.33 years
```

At an 8% hurdle the project is slightly negative; at 7% it is positive. The
decision is not "yes" or "no" — it is a statement about the hurdle rate and the
confidence in 300/year.

## Sensitivity that matters

If annual savings are 320 instead of 300, NPV at 8% becomes positive. The
deliverable is a table of NPV vs annual saving, not a single number.

## A trap

Payback of 3.33 years sounds acceptable, but it ignores the year-4 cash flow and
the time value. Two options with the same payback can have very different NPV.
