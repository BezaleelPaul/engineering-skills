# Fundamentals

## SIMT

Single Instruction, Multiple Threads: a warp of threads executes the same
instruction. Divergence serialises the paths within a warp.

## Warps and blocks

Threads are grouped into warps (32 on NVIDIA, 64 on AMD), warps into blocks, blocks
onto streaming multiprocessors. Occupancy is active warps divided by the maximum.

## Latency hiding

A memory access takes hundreds of cycles. The scheduler switches to another ready
warp instead of waiting. More warps hide more latency, up to the resource limit.

## Coalescing

Threads in a warp should access adjacent addresses so the hardware issues one
transaction. Strided access multiplies the traffic even when the arithmetic is the
same.

## Roofline

```
achievable = min(peak_flops, bandwidth × intensity)
```

Intensity is FLOP per byte. The ridge point is `peak/bandwidth`; below it the kernel
is memory-bound.

## Memory hierarchy

Registers, shared memory / L1, L2, HBM. Shared memory is programmer-managed and
fast; use it to tile data and raise intensity.

## Tensor cores

Specialised matrix units trade generality for throughput. They need the right data
layout and precision; a kernel that cannot feed them stays on the general path.

## Programming model

Grids, blocks and threads; barriers only within a block; atomics for cross-block
communication. The mapping of work to threads decides coalescing and divergence.

## Power

Sustained throughput is limited by power and cooling; boost clocks are transient.
A benchmark shorter than the thermal time constant overstates the machine.
