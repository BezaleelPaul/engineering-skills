---
name: process-safety
description: Design and verify layers of protection - HAZOP and LOPA, initiating frequency and independent protection layers, SIL from PFD, relief and inherently safer design, with a runnable calculator. Use when a hazard needs a safeguard, when a SIL claim is quoted, or when a safeguard is assumed to work because it exists.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Process safety is the design of independent layers between a hazard and a
consequence, with a frequency that meets a target. This skill computes the LOPA
arithmetic and maps a PFD to a SIL.

Taxonomy subdomain: `chem.process-safety` (prerequisites
`chem.mass-energy-balances`, `ee.electrical-safety`).

# 2. Prerequisite knowledge

- Hazard and consequence analysis
- Failure rates and PFD
- Independence and common cause
- Relief system basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify a hazard and a layer of protection |
| 2 Intermediate | HAZOP participation, LOPA, SIL mapping, relief sizing input |
| 3 Advanced | Lead a LOPA, design SIL systems, manage change |
| 4 Expert | Safety cases or programmes with measured risk reduction |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/psafety.py    LOPA mitigated frequency, SIL from PFD
tests/test_psafety.py
```

Arithmetic for the LOPA. It does not identify hazards, assess independence or size a
relief device; those need a team and the standards.

# 5. Engineering methodology

1. **Identify hazards** and consequences; HAZOP the design.
2. **Define the scenario** and its initiating frequency.
3. **List independent protection layers** with their PFDs.
4. **Multiply** and compare with the target.
5. **Verify independence**: a common cause or a shared sensor is not a layer.
6. **Prefer inherent safety** to added layers.

# 6. Practical implementation procedures

1. LOPA:

   ```sh
   python3 tools/psafety.py lopa --initiating 0.1 --ipf "0.01,0.1" --target 1e-5
   # mitigated 1.00e-04  target 1.00e-05  GAP ×10
   ```

2. Map a PFD to a SIL:

   ```sh
   python3 tools/psafety.py sil --pfd 0.005
   # SIL2  PFD 5.0e-03  RRF 1:200
   ```

3. Close a gap with an independent layer, a lower initiating frequency, or a change
   in the process — in that order of preference, inherent safety first.
4. Check common cause: two transmitters on one impulse line are one layer.
5. Verify proof-test intervals match the assumed PFD.
6. Record the scenario, the layers and the assumptions.

**Acceptance:** hazard and scenario stated, layers with PFDs, target met, independence
and proof test addressed.

**Stop condition:** the gap can only be closed by a layer whose independence cannot
be demonstrated — stop and redesign the process; a non-independent layer is not a
safeguard. **Rollback:** keep the previous protection design until verified.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Two "layers" share a sensor | common cause | independent sensing |
| SIL claimed without proof test | PFD assumed | test interval and diagnostics |
| Alarm counted as protection | operator response not reliable | independent trip |
| Relief sized on normal case | wrong scenario | worst credible case |
| Gap closed by procedure only | human error rate | hardware layer or design change |
| MOC skipped | change invalidates LOPA | management of change |

# 8. Real-world examples

An initiating frequency of `0.1/year` with two layers at PFD `0.01` and `0.1` gives
`1e-4/year` against a target of `1e-5/year` — a factor of 10 short. Adding a third
independent layer at `0.1` meets the target; calling the existing alarm a layer
without data does not.

A PFD of `5e-3` is SIL2 with a risk reduction factor of 200. The proof-test
interval must be consistent with that PFD; a SIL2 claim with a ten-year test
interval is usually a documentation error.

# 9. Safety and reliability considerations

- Safety instrumented functions are independent of the control system.
- Proof tests must actually exercise the sensor, logic and final element.
- Common cause (power, impulse lines, software) defeats redundancy.
- Management of change is a safety control, not bureaucracy.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a scenario, the learner performs the LOPA and states the gap.
- The SIL claim is supported by proof-test records.

# 11. Sources and attribution

- CCPS, *Layer of Protection Analysis* — the method.
- IEC 61511 — safety instrumented systems for process industry.
- `ee.electrical-safety` — shock and isolation.
- `robot-safety` — PL/SIL concepts.

# 12. Competency requirements for progression

- **L1:** hazard and layer identification.
- **L2:** HAZOP, LOPA, SIL mapping.
- **L3:** lead LOPA and design SIS.
- **L4:** safety cases with measured risk reduction.
