# Example: set lookup vs linear scan

Input: an allow-list of 50,000 strings; membership is checked once per request.

```sh
printf '1000,0.0008\n2000,0.0016\n4000,0.0033\n8000,0.0067\n' > samples.csv
python3 tools/bench_scale.py --csv samples.csv
```

Expected shape of the output:

```
samples: 4  slope: 1.02  r2: 0.9999
empirical class: linear
```

The same sizes with a `set` produce a slope near 0 and a much smaller absolute
time at 8000, which is the evidence for choosing the set. If the slope for the
list were near 0, the measurement would be wrong (empty list, cached result), not
the theory.

## Recording the decision

```md
Candidates: list scan O(n), set O(1) expected
n range: 1..50,000; budget: 1 ms p99
Measured: list slope 1.02 (r2 .9999); set slope 0.04 (r2 .98)
Decision: set, with a memory check at 50k (~4 MB)
Invalidated if: entries exceed ~5M or ordering must be preserved
```
