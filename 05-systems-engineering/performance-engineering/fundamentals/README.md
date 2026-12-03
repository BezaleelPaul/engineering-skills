# Fundamentals

## Latency and throughput

Latency is time per request; throughput is requests per time. Batching raises
throughput and often raises per-request latency. Neither is "better" without the
SLO.

## Percentiles

The mean hides the tail. Report p50, p95, p99 and the maximum, with the sample
count. A p99 of 2 s on 1% of a million requests is 10,000 slow users.

## Amdahl's law

```
S(n) = 1 / ((1 − p) + p/n)
```

`p` is the parallel fraction. The ceiling is `1/(1−p)`: at 90% parallel, no number
of workers exceeds 10×. The serial fraction is the target, not the worker count.

## Universal Scalability Law

```
C(n) = n / (1 + σ(n−1) + κ n(n−1))
```

`σ` is serialisation/contention; `κ` is coherency (cross-worker communication).
Positive `κ` produces retrograde scaling: beyond a peak, more workers reduce
throughput.

## Queueing (M/M/1)

```
ρ = λ/μ
W = 1/(μ − λ)
Lq = ρ/(1 − ρ)
```

As `ρ → 1`, both response time and queue length grow without bound. At 80%
utilisation a server is already queueing; at 95% it is five times worse. This is
the utilization knee, and it is why headroom is a capacity decision.

## Little's law

```
L = λ W
```

Requests in the system equal arrival rate times the time each spends. It connects
concurrency, throughput and latency and holds for any stable system.

## Coordinated omission

A closed-loop load generator waits for each response before sending the next. When
the server stalls, the generator stalls too, and the slow requests are never
counted. Open-loop load with a fixed schedule exposes the tail.

## Benchmark hygiene

- Warm up caches and JIT.
- Run long enough to see GC and background work.
- Repeat and report the spread.
- Keep hardware, governor and neighbours constant.
- Compare against a baseline on the same day.

## Profiling

Sampling profilers find hot functions; tracing finds latency chains. Neither tells
you the ceiling — that is the model's job.
