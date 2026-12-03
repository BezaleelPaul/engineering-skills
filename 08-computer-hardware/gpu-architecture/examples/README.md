# Example: which side of the roof

```sh
python3 tools/gpu.py roofline --peak-tflops 20 --bandwidth-gbs 900 --intensity 5
# 4.50 TFLOP/s  (memory-bound)
```

20 TFLOP/s of compute, 900 GB/s of memory, 5 FLOP per byte. The memory system
delivers only 4.5 TFLOP/s, so the kernel runs at 22% of peak and the compute units
idle.

```sh
python3 tools/gpu.py roofline --peak-tflops 20 --bandwidth-gbs 900 --intensity 100
# 20.00 TFLOP/s  (compute-bound)
```

Raise the intensity to 100 FLOP/byte and the kernel reaches the compute roof. The
ridge point is `20 / 0.9 ≈ 22.2` FLOP/byte; the design question is which side the
algorithm is on.

```sh
python3 tools/gpu.py occupancy --active-warps 48 --max-warps 64
# occupancy 75.0%
```

Seventy-five percent may be enough to hide latency, or may not, depending on the
dependency structure. Occupancy is a means, not a score; the profiler says whether
latency is actually hidden.
