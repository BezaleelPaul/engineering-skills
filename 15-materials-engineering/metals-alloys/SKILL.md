---
name: metals-alloys
description: Choose and join metals with the numbers attached - carbon equivalent and weldability, alloying effects on strength and corrosion, phase and strengthening mechanisms, and heat treatment, with a runnable calculator. Use when selecting a steel, deciding whether a weld needs preheat, or explaining why a stronger alloy cracked.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A metal is a composition plus a process history. This skill connects composition
to weldability and properties, and refuses to quote a strength without the
conditioning that produced it.

Taxonomy subdomain: `mat.metals-alloys` (prerequisites `mat.phase-thermodynamics`,
`mat.mechanical-behavior`).

# 2. Prerequisite knowledge

- Phase diagrams and the iron-carbon system
- Strengthening: solid solution, precipitation, work hardening, grain size
- Hardness, toughness and the ductile-brittle transition
- Corrosion basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Name common alloys and their typical properties |
| 2 Intermediate | Select an alloy and condition; check weldability; specify heat treatment |
| 3 Advanced | Design against corrosion, fatigue and hydrogen; qualify a procedure |
| 4 Expert | New alloys or processing routes with measured property gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/alloy.py    carbon equivalent for weldability; rule-of-mixtures density
tests/test_alloy.py
```

Empirical guidance. The carbon-equivalent thresholds are a screening aid; a
qualified welding procedure and the governing standard decide acceptance.

# 5. Engineering methodology

1. **State the service**: load, environment, temperature, joining.
2. **Select by property and process**, not by name alone.
3. **Check weldability** before designing a welded joint.
4. **Specify the condition**: hot-rolled, normalised, quenched and tempered.
5. **Verify with the mill certificate** and a test where it matters.

# 6. Practical implementation procedures

1. Compute the carbon equivalent:

   ```sh
   python3 tools/alloy.py ce --c 0.2 --mn 1.0
   # CE 0.367  readily weldable
   ```

2. Above 0.45, require preheat and a qualified procedure; the number is a
   screening flag, not an approval.
3. Estimate a mixture density for a composite or two-phase alloy:

   ```sh
   python3 tools/alloy.py mix --phase "0.7:7.8,0.3:2.7"
   # density 6.270 g/cm3
   ```

4. Select the condition: a 0.2% carbon steel at 400 MPa hot-rolled is not the same
   product quenched and tempered.
5. Check the environment: chloride, hydrogen, temperature and galvanic couples.
6. Require the mill certificate and, for critical joints, a procedure test.

**Acceptance:** service stated, alloy and condition specified, weldability checked,
corrosion and certificate addressed.

**Stop condition:** the required strength needs a condition that makes the joint
unweldable — stop and change the alloy or the joint design. **Rollback:** keep the
previous material specification until the new one is qualified.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Weld cracks | high CE, no preheat | preheat, low-hydrogen, procedure |
| Strong alloy brittle in service | toughness ignored | check transition temperature |
| Corrosion at a weld | sensitisation or galvanic couple | stabilised alloy, coating, isolation |
| Properties from the datasheet, not the part | condition unspecified | specify heat treatment |
| Hydrogen cracking days later | diffusible hydrogen | low-hydrogen consumables, bake-out |
| Fatigue failure at a notch | surface and detail ignored | finish, radius, peening |

# 8. Real-world examples

A 0.2% C, 1.0% Mn steel has `CE = 0.2 + 1.0/6 = 0.367`, readily weldable. Raise
carbon to 0.35% and CE becomes 0.517 — preheat and a qualified procedure are now
required. The strength gain is real; so is the cracking risk, and the two cannot be
separated.

## Condition matters

The same chemistry delivers very different yield strengths depending on whether it
is hot-rolled, normalised or quenched and tempered. A specification that names only
the alloy is incomplete; the condition is part of the material.

# 9. Safety and reliability considerations

- Welded structures fail at joints; the procedure and the welder qualification are
  safety items.
- Hydrogen embrittlement can fail hours or days after assembly.
- Galvanic couples accelerate corrosion of the less noble metal.
- Elevated temperature changes strength and creep behaviour; do not extrapolate.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a service, the learner selects alloy and condition and checks weldability.
- A mill certificate and, where required, a procedure test confirm the choice.

# 11. Sources and attribution

- Callister & Rethwisch, *Materials Science and Engineering* — structure/property.
- Ashby, *Materials Selection in Mechanical Design* — selection method.
- AWS D1.1 / ISO 3834 — welding qualification.
- `mat.phase-thermodynamics` — the phase behaviour behind heat treatment.

# 12. Competency requirements for progression

- **L1:** common alloys and properties.
- **L2:** selection, condition, weldability, corrosion.
- **L3:** fatigue, hydrogen, procedure qualification.
- **L4:** new alloys or routes with measured gains.
