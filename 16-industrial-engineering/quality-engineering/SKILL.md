---
name: quality-engineering
description: Control and prove process quality - variation, control charts, process capability (Cp/Cpk), measurement systems and corrective action, with a runnable SPC calculator. Use when a process drifts, when a customer asks for capability evidence, when a gauge is suspect, or before tightening a tolerance.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Quality is variation made visible and reduced deliberately. This skill computes
control limits and capability, and keeps the two questions separate: is the
process stable, and is it capable?

Taxonomy subdomain: `ind.quality-engineering` (prerequisite `res.statistics`).

# 2. Prerequisite knowledge

- Mean, standard deviation, normal distribution
- Common vs special-cause variation
- Sampling and subgrouping
- Specification limits vs control limits

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Plot a run chart; distinguish common from special causes |
| 2 Intermediate | Set control limits, compute Cp/Cpk, run MSA, close corrective action |
| 3 Advanced | DOE, tolerance design, reliability and six-sigma methods |
| 4 Expert | Quality systems or statistical methods with measured defect reduction |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/spc.py    control limits (individuals, X-bar) and capability (Cp/Cpk)
tests/test_spc.py
```

Assumes a stable process and approximately normal data. Non-normal data needs a
transformation or an attribute chart; state it.

# 5. Engineering methodology

1. **Stability first**: control limits describe the process, not the spec.
2. **Never mix the two**: a capable process can be unstable, and a stable process
   can be incapable.
3. **Fix special causes before computing capability** — capability on an unstable
   process is meaningless.
4. **Measurement system first**: a gauge that cannot repeat cannot measure
   improvement.
5. **Close the loop** with a corrective action and a verification run.

# 6. Practical implementation procedures

1. Collect subgroups with a defined sampling plan.
2. Plot and check stability; remove out-of-control points only with a cause.
3. Compute limits:

   ```sh
   python3 tools/spc.py limits --mean 10 --sigma 0.2 --n 5
   # individual 9.4 .. 10.6
   # x-bar (n=5) 9.73 .. 10.27
   ```

4. Compute capability against the specification:

   ```sh
   python3 tools/spc.py capability --mean 10 --sigma 0.15 --usl 10.5 --lsl 9.5
   # Cp 1.111, Cpk 1.111 (marginal)
   ```

5. Run a gauge R&R; if it exceeds ~10–30% of tolerance, fix the measurement.
6. Act: reduce variation or recentre; re-measure after the change.

**Acceptance:** stable process, capability ≥ 1.33 (or the customer's target),
measurement system adequate, action verified.

**Stop condition:** process unstable — stop; capability is not defined until
special causes are removed. **Rollback:** changes to a process are versioned with
the data that justified them.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Capability computed on drifting data | special cause ignored | stabilise first |
| Cpk high, customer complaints | wrong spec or gauge error | verify measurement and spec |
| Limits drawn from specifications | control vs spec confusion | limits come from the process |
| Cp high, Cpk low | process off-centre | recentre before reducing spread |
| Gauge R&R unknown | assumed reliable | run MSA |
| Improvement not sustained | no standard work | document and audit |

# 8. Real-world examples

Mean 10, sigma 0.15, spec 9.5–10.5:

```
Cp 1.111, Cpk 1.111 (marginal)
```

The process spread is acceptable but the margin is thin. At sigma 0.1 the same
spec gives Cp 1.667 and Cpk 1.667 (capable); at sigma 0.2 it gives 0.833 (not
capable). The number tells you whether to reduce variation or recentre — they are
different projects.

# 9. Safety and reliability considerations

- Capability on a non-normal process underestimates tails; use the right model.
- Never delete data without a documented cause.
- A gauge with poor R&R can make a good process look bad, or vice versa.
- Regulatory environments require traceable measurement and records.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a dataset, the learner checks stability, computes capability and states
  whether the gauge is adequate.
- A reviewer can recompute Cp/Cpk from the raw data.

# 11. Sources and attribution

- Montgomery, *Introduction to Statistical Quality Control* — charts, capability,
  MSA.
- ISO 9001 — quality management requirements.
- AIAG MSA manual — gauge R&R practice.

# 12. Competency requirements for progression

- **L1:** read variation and run charts.
- **L2:** control limits, capability, MSA, corrective action.
- **L3:** DOE and tolerance design.
- **L4:** systems with measured defect reduction.
