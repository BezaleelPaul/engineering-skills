# Example: the ceiling and the knee

```sh
python3 tools/perf.py amdahl --parallel 0.9 --workers 8
# speedup 4.706x  (limit 10.00x)
```

Eight workers on a 90%-parallel workload give 4.7×, and no number of workers
exceeds 10×. The remaining 10% is the project.

```sh
python3 tools/perf.py queue --arrival 800 --service 1000
# utilization 80.00%  response 5.000 ms  queue 4.00
```

At 80% utilisation the queue holds 4 requests and each waits 5 ms. Push to 95%:

```sh
python3 tools/perf.py queue --arrival 950 --service 1000
# utilization 95.00%  response 20.000 ms  queue 19.00
```

The arrival rate rose 19%; the response time quadrupled. That is the knee, and it
is why "we have 5% headroom" is not a capacity plan.

## What the model excludes

Real service times are not exponential, and real servers are not a single queue.
The M/M/1 numbers are a lower bound with the right shape: the non-linearity is
real even when the constants are not. Measure the curve, use the model to know
which end you are on.
