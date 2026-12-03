---
name: cpu-microarchitecture
description: Understand what a core does per cycle - pipeline stages and hazards, forwarding and stalls, superscalar and out-of-order execution, branch prediction cost, with a runnable CPI calculator. Use when a deeper pipeline stops helping, when branch-heavy code is slow, or when comparing cores at the same clock.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Microarchitecture turns an ISA into cycles. This skill models the pipeline, the
stalls that reduce its ideal speedup, and the branch cost that dominates
control-heavy code.

Taxonomy subdomain: `hw.cpu-microarchitecture` (prerequisite
`hw.computer-architecture`).

# 2. Prerequisite knowledge

- Instruction execution and registers
- Pipelining and latency
- Caches and memory latency
- Binary representation

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Describe a five-stage pipeline and a data hazard |
| 2 Intermediate | Compute speedup with stalls; reason about prediction and OoO |
| 3 Advanced | Design pipeline/issue trade-offs under power and area |
| 4 Expert | New microarchitectures with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/cpu.py    pipeline speedup and branch-prediction CPI cost
tests/test_cpu.py
```

Analytical CPI model. Real cores have out-of-order windows, multiple issue and
memory-level parallelism; the tool gives the terms those mechanisms improve.

# 5. Engineering methodology

1. **Count the stalls** by type: data, control, structural, memory.
2. **Compute effective CPI**, not ideal CPI.
3. **Compare depth against penalty**: a deeper pipeline raises both speedup and
   misprediction cost.
4. **Measure on the real workload**; branch behaviour is workload-specific.
5. **Watch power**: frequency and width both cost energy.

# 6. Practical implementation procedures

1. Pipeline speedup with stalls:

   ```sh
   python3 tools/cpu.py pipeline --depth 5 --stall-rate 0.2 --stall-cycles 2
   # speedup 3.571x  CPI 1.400
   ```

2. Branch cost:

   ```sh
   python3 tools/cpu.py branch --miss-rate 0.05 --penalty 15
   # branch CPI penalty 0.750  effective CPI 1.750
   ```

3. Reduce the dominant term: forwarding for data hazards, prediction for control,
   more ports for structural.
4. Check whether the workload is branch-heavy before tuning width.
5. Measure with hardware counters; correlate with the model.
6. Record the core configuration and counters.

**Acceptance:** stall sources named, effective CPI computed, change measured with
counters.

**Stop condition:** a deeper pipeline raises misprediction cost more than it raises
throughput for this workload — stop and keep the shallower design.
**Rollback:** keep the previous microarchitecture configuration.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Deeper pipeline, no gain | mispredict penalty grew | better prediction or shallower |
| Speedup below stage count | hazards | forwarding, scheduling |
| Branch-heavy code slow | prediction misses | restructure, cmov, profile |
| Same clock, different speed | CPI differs | compare IPC, not clock |
| Wide core underused | dependencies | ILP, unroll, vectorise |
| Thermal throttling | power density | lower frequency/width |

# 8. Real-world examples

A five-stage pipeline with 20% of instructions stalling two cycles gives
`CPI = 1 + 0.2×2 = 1.4` and `speedup = 5/1.4 = 3.57`. The ideal five is the
ceiling; the stalls are the engineering.

A 5% branch miss rate at a 15-cycle penalty adds 0.75 to CPI — a 75% increase over
an ideal 1.0. That is why branch prediction accuracy is worth silicon: each point
of miss rate costs about 0.15 CPI at that penalty.

# 9. Safety and reliability considerations

- Speculative execution can leak data through side channels; mitigate in software
  and microcode.
- Frequency/voltage changes need timing margin at all corners.
- Error detection (parity, ECC) costs area and cycles; decide by consequence.
- Thermal design must cover sustained, not burst, power.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a stall profile, the learner computes CPI and predicts a change.
- Hardware counters confirm the model on the workload.

# 11. Sources and attribution

- Hennessy & Patterson, *Computer Architecture* — pipelines and ILP.
- Shen & Lipasti, *Modern Processor Design* — superscalar and OoO.
- `hw.computer-architecture` — the performance equation.
- `hw.gpu-architecture` — the throughput-oriented alternative.

# 12. Competency requirements for progression

- **L1:** pipeline and a data hazard.
- **L2:** stall CPI, prediction, OoO basics.
- **L3:** pipeline/issue design under constraints.
- **L4:** new microarchitectures with measured gains.
