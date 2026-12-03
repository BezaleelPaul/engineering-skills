# Fundamentals

## Pipeline stages

Classic five: fetch, decode, execute, memory, writeback. Each stage handles a
different instruction, so throughput approaches one instruction per cycle while
latency stays at the depth.

## Hazards

| Hazard | Cause | Mitigation |
|---|---|---|
| data | instruction needs a result not written yet | forwarding, stall |
| control | branch outcome unknown | prediction, delay slots |
| structural | two instructions need one resource | more ports, schedule |

## Speedup

```
speedup = depth / (base CPI + stall_rate × stall_cycles)
```

The ideal depth is the ceiling; stalls set the real number.

## Forwarding

Bypass the writeback path so a consumer gets the result earlier. It removes many
data stalls but not load-use latency.

## Superscalar

Issue multiple instructions per cycle. Requires independent instructions; the
width is limited by dependencies, ports and power.

## Out-of-order

Execute instructions as operands become ready, then retire in order. Register
renaming removes false dependencies; the reorder buffer preserves semantics.

## Branch prediction

Predict direction and target; speculation keeps the pipeline full. A misprediction
flushes and costs the pipeline refill:

```
added CPI = miss rate × penalty
```

Modern predictors exceed 95% accuracy on typical code; the remaining misses still
dominate control-heavy workloads.

## Simultaneous multithreading

Two threads share one core's execution units. It hides latency, not dependencies,
and shares caches.

## Power

Dynamic power grows with frequency and voltage squared; wider cores cost area and
leakage. Microarchitecture is a power decision as much as a speed one.
