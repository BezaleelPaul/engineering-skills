---
name: performance-engineering
description: Make systems faster by measuring the right thing - latency versus throughput, percentiles, Amdahl and the Universal Scalability Law, queueing and the utilization knee, and benchmark hygiene, with a runnable calculator. Use when a system "feels slow", when adding workers stops helping, or when a benchmark says 10x and production says 1.2x.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Performance is a measurement with a workload attached. This skill separates
latency from throughput, predicts scaling limits, and computes the queueing that
turns a 90%-utilised server into a slow one.

Taxonomy subdomain: `sys.performance-engineering` (prerequisites
`sys.linux-administration`, `cs.algorithms`).

# 2. Prerequisite knowledge

- Latency, throughput and concurrency
- Percentiles and distributions
- Profiling and sampling
- Queueing basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Measure latency and throughput; read a percentile |
| 2 Intermediate | Amdahl/USL, queueing, profiling, benchmark hygiene |
| 3 Advanced | Capacity planning, tail-latency control, load shedding |
| 4 Expert | New measurement methods or systems with demonstrated gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/perf.py    Amdahl, USL and M/M/1 queueing
tests/test_perf.py
```

Closed-form models. They predict limits; they do not profile. A profiler tells you
where the time goes, the model tells you how much is recoverable.

# 5. Engineering methodology

1. **Define the SLO**: which percentile, which workload, which duration.
2. **Measure before changing anything**; keep the baseline.
3. **Separate latency from throughput**; they trade against each other.
4. **Find the bottleneck** with a profiler, not by guessing.
5. **Predict the ceiling** with Amdahl or USL before adding hardware.
6. **Re-measure** with the same workload.

# 6. Practical implementation procedures

1. Compute the parallel ceiling:

   ```sh
   python3 tools/perf.py amdahl --parallel 0.9 --workers 8
   # speedup 4.706x  (limit 10.00x)
   ```

2. Model contention:

   ```sh
   python3 tools/perf.py usl --serial 0.05 --contention 0.001 --workers 16
   # capacity ...x at n=16
   ```

3. Check the queueing effect:

   ```sh
   python3 tools/perf.py queue --arrival 800 --service 1000
   # utilization 80.00%  response 5.000 ms  queue 4.00
   ```

4. Profile the hot path; optimise the largest attributable cost.
5. Re-run the baseline under the same conditions; report the delta and the noise.
6. Record the workload, hardware, commit and percentile.

**Acceptance:** SLO stated, baseline measured, bottleneck profiled, ceiling
modelled, change re-measured.

**Stop condition:** adding workers reduces throughput (retrograde scaling) — stop
and remove the contention; more capacity makes it worse. **Rollback:** keep the
previous build and the baseline numbers.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Benchmark 10x, prod 1.2x | different workload | benchmark the real mix |
| Adding workers plateaus | serial fraction or contention | Amdahl/USL, remove the serial part |
| Latency spikes at 80% util | queueing | capacity headroom or shedding |
| Mean looks fine, users unhappy | tail latency | measure p95/p99 |
| Improvement disappears | warmup/JIT/noise | warm up, repeat, report CI |
| Throughput up, latency down | batching | state the trade |
| Slow only in production | coordinated omission | open-loop load generation |

# 8. Real-world examples

A workload that is 90% parallel reaches 4.7× with 8 workers and can never exceed
10×. Adding a ninth worker cannot fix the serial 10%; removing it can. That is the
difference between scaling out and scaling up.

An M/M/1 server at 80% utilisation has 4 requests queued and a 5 ms response; at
95% it has 19 queued and 20 ms. The utilization knee is not linear, which is why
"we still have 5% headroom" is not a capacity plan.

# 9. Safety and reliability considerations

- Load tests can take down the system they test; isolate and rate-limit.
- Tail latency is a user-experience and timeout issue, not a cosmetic one.
- Optimisations can trade correctness for speed; test behaviour, not just timing.
- Keep the measurement environment stable; a noisy neighbour invalidates a result.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a workload, the learner predicts the scaling ceiling and the queueing
  response at a utilisation.
- A change is reported with baseline, delta and noise.

# 11. Sources and attribution

- Gunther, *Guerrilla Capacity Planning* — the USL.
- Gregg, *Systems Performance* — measurement and profiling.
- Little's law and M/M/1 queueing — response time under load.
- `cs.algorithms` — complexity of the hot path.

# 12. Competency requirements for progression

- **L1:** measure latency and throughput.
- **L2:** Amdahl/USL, queueing, profiling, hygiene.
- **L3:** capacity planning and tail control.
- **L4:** new methods with demonstrated gains.
