---
name: algorithm-selection
description: Choose an algorithm by measured growth rather than intuition - derive candidate complexity bounds, benchmark across sizes, and accept the choice only when the log-log slope matches the claim. Use when picking between algorithms or data structures, reviewing a complexity claim, or diagnosing why a workload degrades at scale.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Select the algorithm that meets a stated constraint (time, memory, correctness)
for the input sizes that actually occur, and prove the choice with a measurement
rather than a hunch. Taxonomy subdomain: `cs.algorithms`.

Objectives: rule out candidates early with bounds, then confirm the survivor with
sizes that span at least one order of magnitude.

# 2. Prerequisite knowledge

- Big-O/Θ/Ω notation and how it abstracts constants
- Basic data structures and their operation costs (`cs.data-structures`)
- Reading a timing measurement without fooling yourself (warm-up, variance,
  cache effects)
- Python 3.10+ for the bundled tool

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | State the complexity of a known algorithm and implement it correctly |
| 2 Intermediate | Compare candidates with bounds and confirm the choice with measured growth |
| 3 Advanced | Design a new algorithm or hybrid for a constraint the standard set does not meet |
| 4 Expert | Prove a new bound or publish an algorithm with reproducible benchmarks |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/bench_scale.py     fits log(time) vs log(n); --demo or --csv
tests/test_bench_scale.py
```

No third-party packages. For real workloads, use the language's profiler
(`cProfile`, `perf`, `py-spy`) in addition to wall-clock timing.

# 5. Engineering methodology

1. **Bound the problem first.** If `n ≤ 200`, an O(n²) algorithm may be the
   correct engineering choice; complexity only matters where the curve bends.
2. **Name the constraint.** Latency at p99, memory ceiling, code simplicity, or
   throughput. An algorithm that wins on one can lose on another.
3. **Derive, then measure.** A benchmark without a predicted slope is just a
   number; a prediction without a benchmark is a guess.
4. **Measure across regimes.** Four sizes spanning ≥ 8×, on the target hardware,
   with the same build flags as production.
5. **Accept only if the slope matches** and the constant is acceptable at the
   largest realistic size.

# 6. Practical implementation procedures

1. Write the input-size range from production data (`n_min`, `n_max`).
2. List 2–4 candidates and their expected complexity at `n_max`.
3. Eliminate candidates that exceed the memory ceiling or violate correctness.
4. Implement a benchmark harness that runs each candidate on identical inputs.
5. Capture `(n, seconds)` for at least four sizes and fit the exponent:

   ```sh
   python3 tools/bench_scale.py --csv samples.csv
   ```

6. Accept the candidate whose fitted slope matches its claim (r² ≥ 0.95) and
   whose absolute time at `n_max` is lowest.
7. Record the decision: candidates, measurements, chosen algorithm, and the
   condition that would invalidate it.

**Acceptance:** the chosen algorithm's measured slope is within ±0.3 of its
derived exponent, and it meets the stated latency/memory budget at `n_max`.

**Stop condition:** if two candidates are within 10% at `n_max`, stop optimising
and choose the simpler one. **Rollback:** keep the previous implementation behind
a feature flag until the new one has passed the same correctness tests.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "O(n log n) won" at n=1000 | constants dominate in the measured range | extend to sizes where the slope separates |
| Slope 1.9 for "linear" code | hidden nested loop or allocation per iteration | profile; inspect the inner loop |
| r² < 0.9 | workload changes regime or measurement noise | more repetitions, median, isolate setup cost |
| Benchmark faster than production | debug build, warm cache, tiny inputs | match build flags and data distribution |
| Memory blow-up at scale | complexity counted time only | add peak-RSS to the harness |

# 8. Real-world examples

Choosing membership tests for a 50k-item allow-list:

```sh
python3 tools/bench_scale.py --csv samples.csv
# samples: 6  slope: 0.04  r2: 0.98  -> constant
```

A slope near 0 for `set` lookups versus ~1.0 for a linear scan across the same
sizes is the evidence that the set is the right structure; the absolute times
confirm the constant is acceptable at 50k.

# 9. Safety and reliability considerations

- Never benchmark against production traffic or data stores; use a replica or a
  synthetic distribution with the same shape.
- Cap memory in the harness so an accidental O(n²) allocation fails fast instead
  of taking down the machine.
- Record the hardware and build flags with the results; a benchmark without
  context is not evidence.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a new workload, the learner produces a table of four sizes, a fitted
  slope, and a decision memo.
- The chosen implementation passes the existing correctness tests unchanged.

# 11. Sources and attribution

- CLRS, *Introduction to Algorithms* (4th ed.) — complexity definitions and
  amortised analysis.
- Python documentation, *TimeComplexity* wiki — operation costs of built-in
  containers used in the examples.
- ESR taxonomy: `cs.algorithms`, with prerequisites `cs.discrete-mathematics`
  and `cs.data-structures`.

# 12. Competency requirements for progression

- **L1:** implement and explain a known algorithm's complexity.
- **L2:** run the procedure above and defend the choice with measurements.
- **L3:** design a hybrid or new algorithm for a constraint the standard set
  fails, and show it wins on the target workload.
- **L4:** prove a bound or publish a reproducible benchmark that changes what
  practitioners choose.
