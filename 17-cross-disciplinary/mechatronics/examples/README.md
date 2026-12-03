# Example: a 10 ms loop budget

```sh
python3 tools/budget.py check --period 10 --sensor 1 --compute 2 --actuation 1
# latency 4.00 ms of 10.00 ms (40.0%)
# budget 5.00 ms, margin 1.00 ms
# OK
```

Adding a 2 ms vision step:

```sh
python3 tools/budget.py check --period 10 --sensor 1 --compute 4 --actuation 1
# latency 6.00 ms of 10.00 ms (60.0%)
# OVER BUDGET
```

The fix is architectural — move vision off the critical loop or run the control at
5 ms — not "buy a faster CPU" alone. The budget makes the decision concrete.

## What the budget does not include

Jitter, worst-case execution time and interrupt latency. Measure a GPIO toggle at
the loop boundaries; the average is the optimistic number.
