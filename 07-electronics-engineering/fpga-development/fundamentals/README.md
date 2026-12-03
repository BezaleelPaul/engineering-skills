# Fundamentals

## Hardware is concurrent

An `always`/`process` block describes logic that runs every cycle in parallel with
every other block. Sequential-looking code is a convenience, not a program counter.

## Setup

Data launched at one edge must arrive before the next capture edge:

```
setup slack = period + skew − tco − tcomb − tsu − jitter
```

Positive slack means the path meets timing. Negative slack is a frequency limit.

## Hold

Data must remain stable after the capture edge:

```
hold slack = tco + tcomb_min − thold − skew
```

Hold is checked at the shortest path at any frequency; slowing the clock does not
fix it.

## Maximum frequency

```
fmax = 1 / (tco + tcomb + tsu + jitter − skew)
```

Setup and hold constrain from opposite sides, which is why skew is a trade-off
rather than a free improvement.

## Clock-domain crossing

A signal from another clock is asynchronous. Two flip-flops reduce metastability
for a single bit. A bus needs a handshake or an asynchronous FIFO, because its bits
can be captured on different cycles.

## Pipelining

Insert registers to split a long combinational path. Each stage adds a cycle of
latency and removes logic delay from the critical path. That is usually the
cheapest way to raise `fmax`.

## Constraints

Timing analysis is only as good as the constraints. An unconstrained path is not
reported as failing; it is ignored. Write the clock, input/output delays and false
paths explicitly.

## Resources

Logic cells, DSP blocks, block RAM and routing are separate budgets. A design can
fit in LUTs and fail on routing, or fit and fail timing because of congestion.
