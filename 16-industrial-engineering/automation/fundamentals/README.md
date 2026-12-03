# Fundamentals

## Scan cycle

A PLC reads inputs, executes the program, writes outputs, repeats. The scan time
bounds the response to an input change and the resolution of a timer. Determinism
comes from a fixed cycle, not from raw speed.

## Periodic tasks

Each task has period `T`, worst-case execution `C`, and deadline (often `T`).
Rate-monotonic assigns priority by period: shorter period, higher priority.

## Utilisation bound

```
U = Σ C_i / T_i
bound = n(2^(1/n) − 1)
```

`U ≤ bound` guarantees schedulability under RM. It is sufficient, not necessary:
`n = 3` gives 0.7798, and many sets above it are still schedulable.

## Response-time analysis

Exact test for the first job of each task:

```
R_i = C_i + Σ_{j<i} ceil(R_i / T_j) C_j
```

Iterate to a fixed point. Schedulable if `R_i ≤ T_i` for every task.

## Blocking and jitter

Shared resources add blocking time; networks add latency; clock jitter adds
uncertainty. Add them to `C` or to the interference term, and measure the worst case
rather than the average.

## Interlocks and safety

An interlock prevents an unsafe action. When a person can be exposed to a hazard,
the interlock is a safety function and needs a performance level (see
`robot-safety`), independent hardware and a proof test.

## Alarms

An alarm is an operator action request. Prioritise: safety, then process, then
advisory. Every condition as an alarm produces a flood that operators silence,
which is a safety problem, not a nuisance.

## Industrial networks

Modbus, Profinet, EtherCAT, OPC UA differ in determinism and semantics. A
non-deterministic network in a control loop makes the schedule an assumption rather
than a guarantee.

## Commissioning

Test the failure modes: disconnected sensor, welded contact, lost network, power
cycle. The normal sequence working is the least informative result.
