---
name: lean-manufacturing
description: Design a line around demand instead of habit - takt time, line balancing and idle loss, OEE and its three factors, pull systems and waste, with a runnable calculator. Use when output misses demand, when a line has one overloaded station, or when "efficiency" is quoted without availability and quality.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Lean is demand-driven flow with the waste removed. This skill computes the pace the
line must keep, the balance that achieves it, and the OEE that says whether it
actually did.

Taxonomy subdomain: `ind.lean-manufacturing` (no prerequisites).

# 2. Prerequisite knowledge

- Process steps and cycle times
- Capacity and demand
- Variation and buffers
- Basic statistics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute takt and identify the seven wastes |
| 2 Intermediate | Balance a line, compute OEE, design a pull loop |
| 3 Advanced | Value-stream redesign, variation reduction, TOC |
| 4 Expert | Lean systems adopted across a value stream with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/lean.py    takt, first-fit line balance, OEE
tests/test_lean.py
```

Arithmetic for a deterministic line. Real lines have variation, breakdowns and
changeovers; the procedure says how to include them, and the OEE decomposition is
where they appear.

# 5. Engineering methodology

1. **Start from demand**: takt is available time divided by units required.
2. **Measure the work content** at each step; do not trust the routing.
3. **Balance to takt**, not to the slowest station's habit.
4. **Decompose OEE** into availability, performance and quality; fix the largest.
5. **Pull, do not push**: cap WIP and let the downstream signal start work.

# 6. Practical implementation procedures

1. Compute takt:

   ```sh
   python3 tools/lean.py takt --available-min 480 --demand 240
   # takt 2.000 min/unit
   ```

2. Balance the tasks to takt:

   ```sh
   python3 tools/lean.py balance --tasks "5,3,4,2" --takt 6
   # stations 3  idle 4.00 min  loss 22.2%
   ```

3. Decompose OEE:

   ```sh
   python3 tools/lean.py oee --availability 0.9 --performance 0.95 --quality 0.98
   # OEE 83.79%
   ```

4. Fix the largest OEE factor first; improving quality when availability is the
   constraint changes little.
5. Cap WIP at the constraint; a full buffer hides the problem and lengthens flow.
6. Standardise the improved method before the next change.

**Acceptance:** takt stated, balance computed, OEE decomposed, constraint and pull
policy identified.

**Stop condition:** a task exceeds takt — stop; the line cannot meet demand
without splitting the task or adding a parallel station. **Rollback:** keep the
previous standard work until the new one is proven.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Output below demand | takt not computed | pace the line to demand |
| One station always behind | unbalanced work content | rebalance or split |
| "Efficiency" high, output low | utilisation ≠ throughput | measure OEE and flow |
| WIP grows | push scheduling | pull and cap WIP |
| OEE 95% claimed | only performance counted | multiply all three factors |
| Improvement reverts | no standard work | document and train |
| Local optima | department metrics | optimise the value stream |

# 8. Real-world examples

A 480-minute shift needs 240 units: takt is 2 minutes. If a station takes 5
minutes, no scheduling trick meets demand — the work must be split or duplicated.

Balancing `[5, 3, 4, 2]` to a takt of 6 gives three stations, 4 minutes of idle
time and 22% balance loss. Re-sequencing to `[5, 2, 3, 4]` still gives three
stations; only splitting the 5-minute task changes the station count, which is why
line balancing is a work-content problem, not a sorting problem.

# 9. Safety and reliability considerations

- Pace must not override safety; takt that requires unsafe shortcuts is wrong.
- Buffers hide quality problems until they surface as a recall.
- OEE improvements by running faster can raise defects; check quality.
- Standard work is a safety control as well as a quality one.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given demand and tasks, the learner computes takt and a feasible balance.
- OEE is decomposed and the dominant loss is identified from data.

# 11. Sources and attribution

- Womack & Jones, *Lean Thinking* — value, flow, pull, perfection.
- Rother & Shook, *Learning to See* — value-stream mapping.
- Nakajima, *Introduction to TPM* — OEE and its factors.
- `ind.production-planning` — inventory and scheduling.

# 12. Competency requirements for progression

- **L1:** takt and the seven wastes.
- **L2:** balance, OEE, pull loop.
- **L3:** value-stream redesign and variation reduction.
- **L4:** lean systems with measured gains.
