# Fundamentals

## Fault models

- **Stuck-at**: a node fixed at 0 or 1.
- **Transition**: too slow to rise or fall.
- **Bridging**: two nets shorted.
- **Cell-aware**: defects inside a standard cell.

Coverage is always coverage *of a model*; a defect outside the model is not counted.

## Scan

Flops are chained in test mode, so the tester can shift in a state and observe the
result. Scan converts sequential test into combinational test, which ATPG can solve.

## Test time

```
cycles/pattern = ceil(flops/chains) + 1
time = patterns × cycles / shift_freq
```

The `+1` is the capture cycle. More chains or compression reduces shift time;
patterns set the rest.

## Coverage

```
coverage = detected / total
```

Report the model with the number. 99% stuck-at can coexist with poor transition
coverage.

## BIST

Built-in self-test generates patterns and checks signatures on-chip, useful for
memories and in-system test. It trades area for test access.

## Boundary scan

JTAG chains around the pins allow board-level interconnect test without probes.

## Compression

Broadcast/compactor schemes reduce test time and data volume at the cost of
diagnosis resolution.

## Escape rate

Coverage is a proxy; DPPM is the outcome. Correlate them, or the test plan is a
number without a consequence.
