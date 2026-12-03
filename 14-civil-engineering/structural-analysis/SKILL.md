---
name: structural-analysis
description: Find the forces and deflections in a structure - reactions, shear and moment, simply supported and cantilever beams, deflection limits and indeterminacy, with a runnable calculator. Use when sizing a beam, checking a deflection limit, or before a structural design check.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Structural analysis produces the internal forces that design checks consume. This
skill computes reactions, maximum moment and deflection for the common beam cases.

Taxonomy subdomain: `civ.structural-analysis` (prerequisite `mech.statics-dynamics`).

# 2. Prerequisite knowledge

- Equilibrium and free-body diagrams
- Shear and bending moment
- Elastic deflection
- Support conditions

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Reactions and moment for a simply supported beam |
| 2 Intermediate | Shear/moment diagrams, deflection, load combinations |
| 3 Advanced | Indeterminate structures, frames, influence lines |
| 4 Expert | New analysis methods or validated models for complex structures |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/beam.py    point load and UDL: reactions, moment, deflection
tests/test_beam.py
```

Closed-form beam cases. Real structures need load combinations, second-order
effects and a frame analysis; the tool gives the member forces.

# 5. Engineering methodology

1. **Define the geometry, supports and loads.**
2. **Compute reactions** from equilibrium.
3. **Draw shear and moment**; find the maximum.
4. **Check deflection** against the serviceability limit.
5. **Pass the forces to the design check** (steel, concrete or timber).

# 6. Practical implementation procedures

1. Point load:

   ```sh
   python3 tools/beam.py point --load 10 --span 6 --ei 20000
   # R 5.0  M 15.0  delta 0.0022
   ```

2. UDL:

   ```sh
   python3 tools/beam.py udl --w 10 --span 6 --ei 20000
   # R 30.0  M 45.0  delta 0.0040
   ```

3. Check the deflection against `L/250` or the project limit.
4. Combine loads with the code factors before design.
5. Record the model, loads and assumptions.

**Acceptance:** reactions and moment computed, deflection checked, loads combined.

**Stop condition:** the deflection limit cannot be met with the section — stop and
change the section or the span. **Rollback:** keep the previous analysis until
reviewed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Reaction sum wrong | missing load or support | equilibrium check |
| Moment underestimated | load pattern | use the governing pattern |
| Deflection ignored | strength-only check | serviceability limit |
| Units mixed | kN and N | consistent units |
| Indeterminate treated as simple | wrong support model | frame analysis |
| Second-order ignored | slender column | amplify moments |

# 8. Real-world examples

A 10 kN point load at midspan of a 6 m simply supported beam gives 5 kN reactions
and a 15 kN·m maximum moment. With `EI = 20,000 kN·m²` the deflection is 2.2 mm — a
`L/2700` ratio, comfortably within a `L/250` limit.

A 10 kN/m UDL on the same beam gives 30 kN reactions, 45 kN·m and 4.0 mm. The UDL
governs here, which is why load pattern matters more than a single point load.

# 9. Safety and reliability considerations

- Analysis assumptions (supports, continuity) are safety assumptions.
- Deflection limits protect finishes and services, not only appearance.
- Dynamic and fatigue loads need their own factors.
- Redundancy changes the consequence of a local failure.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a beam, the learner computes reactions, moment and deflection.
- A frame analysis or test confirms the member forces.

# 11. Sources and attribution

- Hibbeler, *Structural Analysis* — beams and frames.
- `mech.statics-dynamics` — equilibrium.
- `civ.structural-design` — the checks that follow.

# 12. Competency requirements for progression

- **L1:** simple beam reactions.
- **L2:** diagrams, deflection, combinations.
- **L3:** indeterminate frames.
- **L4:** new methods for complex structures.
