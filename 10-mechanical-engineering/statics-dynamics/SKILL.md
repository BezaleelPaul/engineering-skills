---
name: statics-dynamics
description: Solve equilibrium and beam problems correctly - free-body diagrams, reactions, bending moment, stress and deflection, with a runnable simply-supported beam calculator. Use when sizing a beam or bracket, checking a deflection limit, explaining a reaction force, or reviewing a hand calculation before manufacture.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Statics is the discipline of not guessing. This skill makes the free-body diagram
explicit and checks the numbers that decide whether a part holds.

Taxonomy subdomain: `mech.statics-dynamics` (prerequisite `xd.applied-physics`).

# 2. Prerequisite knowledge

- Force, moment, couple, equilibrium
- Free-body diagrams and supports (pin, roller, fixed)
- Second moment of area and bending stress
- Elastic modulus and deflection limits

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Draw a free-body diagram and solve a determinate beam |
| 2 Intermediate | Compute moment, stress and deflection; size a section to a limit |
| 3 Advanced | Analyse indeterminate and dynamic systems; vibration and fatigue |
| 4 Expert | New analytical or experimental methods in mechanics |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/beam.py    simply supported, central point load: R, M, σ, δ, required I
tests/test_beam.py
```

Closed-form for one standard case. Other loadings need superposition or a
structural solver; the procedure does not change.

# 5. Engineering methodology

1. **Draw the free-body diagram** and mark every reaction.
2. **Check determinacy** before solving; an over-constrained support needs
   compatibility, not just equilibrium.
3. **Solve reactions**, then shear and moment.
4. **Check stress** against yield with a safety factor.
5. **Check deflection** against a serviceability limit (often L/250–L/360).
6. **State units** at every step.

# 6. Practical implementation procedures

1. Identify span, load and support type.
2. Compute reactions and maximum moment.
3. Compute stress with the section modulus.
4. Compute deflection with `E` and `I`.
5. Compare with limits; iterate the section if needed:

   ```sh
   python3 tools/beam.py point --span 4 --load 2000 --e 210e9 --i 8e-6 --c 0.1
   # reaction 1000 N
   # max moment 2000 N m
   # max deflection 1.5873 mm (L/2520)
   # bending stress 25 MPa
   ```

6. If deflection governs, solve for the required inertia:

   ```sh
   python3 tools/beam.py required --span 4 --load 2000 --e 210e9 --deflection 0.005
   ```

**Acceptance:** reactions satisfy equilibrium, stress ≤ allowable/FoS,
deflection ≤ limit, units stated.

**Stop condition:** the section cannot meet both stress and deflection — stop and
change geometry or material. **Rollback:** none; the calculation is the artifact.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Reactions don't sum to load | missed a reaction or sign | redraw the FBD |
| Deflection 8× too small | used half-span or wrong case | check the formula for the support type |
| Stress near yield | safety factor omitted | apply allowable stress |
| Moment units wrong | N·mm vs N·m | convert before dividing by I |
| Beam "strong enough" but bounces | deflection not checked | add a serviceability limit |
| Over-constrained model | treated as simply supported | use compatibility or a solver |

# 8. Real-world examples

A 4 m simply supported beam, 2 kN central load, steel `E = 210 GPa`,
`I = 8×10⁻⁶ m⁴`, extreme fibre `c = 0.1 m`:

```
R = 1 kN, M = 2 kN·m, σ = 25 MPa, δ = 1.59 mm (L/2520)
```

Deflection is comfortable; stress is well below a 250 MPa yield with a factor of
2. If the span doubled, deflection would rise 8× to 12.7 mm — deflection, not
strength, then governs the design.

# 9. Safety and reliability considerations

- A static calculation is not a fatigue or buckling check.
- Real joints are not ideal pins; add appropriate factors.
- Dynamic loads can exceed static by several times; identify them explicitly.
- For lifting or structural safety, require an independent check by a qualified
  engineer.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a beam and limits, the learner produces reactions, stress, deflection and
  a section decision.
- A reviewer can reproduce every number from the FBD and the formulas.

# 11. Sources and attribution

- Hibbeler, *Engineering Mechanics: Statics and Dynamics* — equilibrium and beam
  formulas.
- Shigley, *Mechanical Engineering Design* — stress, deflection and factors.
- MIT OCW 8.01 — mechanics fundamentals.

# 12. Competency requirements for progression

- **L1:** solve determinate beams with a correct FBD.
- **L2:** check stress and deflection and size a section.
- **L3:** indeterminate, dynamic and fatigue analysis.
- **L4:** new methods with measured validation.
