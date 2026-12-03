---
name: computer-architecture
description: Reason about computer performance from the instruction count down - CPU time, CPI, clock rate, pipelining and Amdahl's law, with a runnable performance calculator. Use when a benchmark is quoted without a workload, when a clock bump does not help, or when choosing between ISA-level options.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Computer architecture is the contract between software and hardware, and
performance is the product of three terms. This skill makes that product explicit
and stops the "faster clock means faster computer" shortcut.

Taxonomy subdomain: `hw.computer-architecture` (prerequisites `el.digital-logic`,
`cs.data-structures`).

# 2. Prerequisite knowledge

- Digital logic and registers
- Instruction sets and addressing
- Memory hierarchy
- Basic statistics for benchmarking

# 3. Level classification

| Level | Capability |
|------|-------------|
| 1 Basic | Explain ISA, CPI and the performance equation |
| 2 Intermediate | Compute time/CPI, reason about pipelines and caches |
| 3 Advanced | Design trade-offs across ISA, pipeline and memory |
| 4 Expert | New architectures or measurement methods adopted widely |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/arch.py    execution time, effective CPI, speedup
tests/test_arch.py
```

The performance equation and its terms. Real systems add memory stalls, power and
thermal limits; the tool gives the first-order arithmetic those effects enter.

# 5. Engineering methodology

1. **Name the workload** and the metric: latency, throughput or energy.
2. **Decompose time** into instructions × CPI ÷ clock.
3. **Change one term** and check the others; a clock bump can raise CPI via memory.
4. **Measure with a representative benchmark**, not a microkernel.
5. **Report the workload** with every number.

# 6. Practical implementation procedures

1. Compute execution time:

   ```sh
   python3 tools/arch.py time --instructions 1e9 --cpi 1.5 --clock-ghz 3
   # time 0.500000 s  (2000.0 MIPS)
   ```

2. Add stall cost:

   ```sh
   python3 tools/arch.py cpi --base 1 --stalls 0.2 --stall-cycles 10
   # effective CPI 3.000
   ```

3. Compare a change:

   ```sh
   python3 tools/arch.py speedup --old 10 --new 4
   # speedup 2.500x
   ```

4. Check the memory system: a faster clock with the same miss penalty raises the
   relative stall cost.
5. Benchmark with the real mix; report median and tail.
6. Record ISA, compiler, clock and memory configuration.

**Acceptance:** workload and metric stated, time decomposed, change measured on a
representative benchmark.

**Stop condition:** the improvement is below run-to-run noise — stop and increase
the sample or change the metric. **Rollback:** keep the previous configuration and
benchmark results.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Clock bump, no speedup | memory-bound | improve cache/bandwidth |
| MIPS quoted as performance | ignores workload | use time on a benchmark |
| Benchmark improves, product not | microbenchmark | representative workload |
| CPI below 1 expected | superscalar | measure, don't assume |
| Speedup below Amdahl | serial fraction | find and shrink it |
| Different results per run | noise/frequency scaling | pin clocks, repeat |

# 8. Real-world examples

One billion instructions at CPI 1.5 and 3 GHz take 0.5 s, or 2000 MIPS. Double the
clock and the time halves — unless the memory stalls double too, which is why
memory-bound workloads do not follow the clock.

A five-stage pipeline with 20% of instructions stalling two cycles has an effective
CPI of 1.4 and a speedup of 5/1.4 = 3.57, not 5. The ideal pipeline is a ceiling,
not a result.

# 9. Safety and reliability considerations

- Frequency and voltage scaling change timing margins; validate at the corners.
- Speculative execution has security implications (side channels).
- Thermal throttling makes "peak" performance a short burst.
- ECC and redundancy are architecture decisions with a cost.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a workload, the learner computes time and predicts a change.
- A benchmark on the target confirms the prediction.

# 11. Sources and attribution

- Hennessy & Patterson, *Computer Architecture: A Quantitative Approach*.
- Patterson & Hennessy, *Computer Organization and Design*.
- `el.digital-logic` — the logic underneath.
- `hw.cpu-microarchitecture` — inside the pipeline.

# 12. Competency requirements for progression

- **L1:** ISA, CPI, performance equation.
- **L2:** pipelines, caches, measured trade-offs.
- **L3:** architecture design across the stack.
- **L4:** new architectures or methods.
