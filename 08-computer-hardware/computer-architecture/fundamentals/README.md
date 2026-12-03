# Fundamentals

## The performance equation

```
CPU time = instruction count × CPI / clock rate
```

All three terms matter. A faster clock with more instructions or a higher CPI can
be slower.

## ISA

The instruction set defines what software can express: registers, addressing modes,
instruction widths, memory model. RISC favours simple fixed-width instructions;
CISC favours denser encoding. Modern cores blur the line by translating to
micro-ops.

## CPI

Cycles per instruction. Ideal is below 1 for superscalar cores; real is higher due
to stalls:

```
CPI = base + stall rate × stall cost
```

## Pipelining

Split instruction execution into stages so several are in flight. Ideal speedup is
the depth; hazards reduce it.

## Memory hierarchy

Registers → L1 → L2 → L3 → DRAM. Each level trades latency for size. Average
memory access time:

```
AMAT = hit time + miss rate × miss penalty
```

## Amdahl

```
speedup = 1 / ((1 − p) + p/n)
```

The serial part bounds every parallel improvement. Architecture improvements are
subject to the same arithmetic.

## Benchmarks

Use a representative workload; report the metric (time, throughput, energy) and the
configuration. A microbenchmark measures the microbenchmark.

## Roofline

```
achievable = min(peak, bandwidth × intensity)
```

Whether a workload is compute- or memory-bound follows from its arithmetic
intensity, not from the marketing number.
