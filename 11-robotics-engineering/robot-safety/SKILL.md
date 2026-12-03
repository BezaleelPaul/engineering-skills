---
name: robot-safety
description: Specify and check a robot safety function - risk assessment (ISO 12100), required performance level from the S/F/P graph, Category/MTTFd/DCavg versus achieved PL, and stopping functions, with a runnable PL calculator. Use when designing a cell, choosing an e-stop architecture, or explaining why a guard needs a monitored circuit.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Safety is a function with a required integrity. This skill connects the hazard to
a required performance level and checks whether the proposed circuit reaches it,
instead of accepting "we fitted an e-stop".

Taxonomy subdomain: `rob.safety-standards` (prerequisites `rob.dynamics-control`,
`ee.electrical-safety`).

# 2. Prerequisite knowledge

- Hazard identification and risk assessment (ISO 12100)
- Stopping categories and protective stop
- Redundancy, diagnostics and common-cause failure
- Performance levels (ISO 13849-1) and SIL (IEC 62061)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify hazards and explain a protective stop |
| 2 Intermediate | Derive a required PL, check an architecture reaches it |
| 3 Advanced | Design and validate safety functions for a cell or cobot |
| 4 Expert | Safety concepts or validated systems adopted by others |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/pl.py    S/F/P risk graph, MTTFd bands, achieved PL, gap check
tests/test_pl.py
```

A simplified implementation of the ISO 13849-1 design aid. It does not replace
the standard, the risk assessment, or a competent reviewer; it makes the
arithmetic and the gap visible early.

# 5. Engineering methodology

1. **Assess the risk first** (ISO 12100): severity, exposure, avoidance.
2. **Derive the required PL** from the S/F/P graph for each safety function.
3. **Design the architecture**: category, redundancy, diagnostics.
4. **Estimate MTTFd and DCavg** from component data.
5. **Compare achieved PL with required**; close the gap by architecture, not by
   optimistic numbers.
6. **Validate the function** by test, including the failure modes.

# 6. Practical implementation procedures

1. List safety functions (e-stop, guard interlock, safe speed, safe torque off).
2. For each, derive the required PL:

   ```sh
   python3 tools/pl.py risk --severity S2 --frequency F2 --avoidance P2
   # required PL e
   ```

3. Convert component life to a band:

   ```sh
   python3 tools/pl.py band --mttfd 25
   # medium
   ```

4. Check the architecture:

   ```sh
   python3 tools/pl.py check --required e --category 3 --mttfd medium --dcavg medium
   # required e  achieved d  GAP of 1 level(s)
   ```

5. Close the gap: raise the category (add redundancy/monitoring), raise DCavg, or
   change the components. A gap is a design finding, not a paperwork problem.
6. Validate with a functional test and a fault-injection test.

**Acceptance:** every safety function has a required PL, a documented achieved PL,
and a test that demonstrates the stop.

**Stop condition:** the required PL cannot be achieved with the chosen
architecture — stop and redesign; do not document around the gap. **Rollback:**
keep the previous validated safety function until the new one passes.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| E-stop assumed sufficient | one channel, no monitoring | category/redundancy per required PL |
| PL claimed from a datasheet | component PL, not the function | compute the whole architecture |
| Reset inside the guarded area | reachable reset | reset outside, with full view |
| Guards defeatable | no interlock monitoring | monitored interlock, tamper detection |
| Common-cause ignored | shared power or connector | diversity, separate routing |
| Only normal operation tested | no fault injection | test the failure modes |
| Cobot treated as always safe | speed/force limits unverified | measure per ISO/TS 15066 |

# 8. Real-world examples

A robot cell where a person can reach the hazard and avoidance is not possible:

```
S2 (serious, irreversible) + F2 (frequent) + P2 (not avoidable) → required PL e
```

Proposed architecture: Category 3, MTTFd medium, DCavg medium → achieved PL d.

```sh
python3 tools/pl.py check --required e --category 3 --mttfd medium --dcavg medium
# required e  achieved d  GAP of 1 level(s)
```

One level short. The fix is architectural — Category 4 with high diagnostics, or
better components — not a note claiming "practically e". The calculator turns a
disagreement into a specific, checkable gap.

# 9. Safety and reliability considerations

- This tool is a design aid; the standard and a competent person govern.
- Risk assessment precedes PL selection; a wrong S/F/P gives a wrong target.
- Validate by test, including loss of power, welded contact and broken sensor.
- Safety functions must fail safe: loss of power stops, it does not coast.
- Document the rationale, not just the number.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a hazard, the learner derives the required PL and checks an architecture.
- A functional test demonstrates the protective stop, including a fault case.

# 11. Sources and attribution

- ISO 12100 — risk assessment and risk reduction.
- ISO 13849-1 — safety-related parts of control systems, PL.
- ISO 10218-1/2 and ISO/TS 15066 — industrial robots and collaborative operation.
- `ee.electrical-safety` — shock and isolation fundamentals.

# 12. Competency requirements for progression

- **L1:** identify hazards; explain protective stop.
- **L2:** required PL, achieved PL, gap closure, functional test.
- **L3:** full cell/cobot safety function design and validation.
- **L4:** safety concepts adopted across a product line.
