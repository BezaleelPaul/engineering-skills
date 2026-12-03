---
name: structural-design
description: Turn member forces into a safe section - ultimate and serviceability combinations, singly reinforced concrete, steel section checks and detailing, with a runnable calculator. Use when sizing reinforcement, when a section needs compression steel, or when a design is checked against a code.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Structural design checks a section against factored loads and then details it so it
can be built. This skill computes the combinations and the reinforcement area.

Taxonomy subdomain: `civ.structural-design` (prerequisites
`civ.structural-analysis`, `civ.construction-materials`).

# 2. Prerequisite knowledge

- Load combinations and factors
- Reinforced concrete behaviour
- Steel section classification
- Detailing and anchorage

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Apply a load combination and size simple reinforcement |
| 2 Intermediate | RC beam/slab design, steel member checks, detailing |
| 3 Advanced | Seismic, prestressed and composite design |
| 4 Expert | New systems or code methods with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/design.py    ULS/SLS combination, singly reinforced section
tests/test_design.py
```

Simplified RC design. Real design needs the full code: minimum steel, shear,
anchorage, deflection and fire. The tool gives the bending steel and the signal that
compression steel is needed.

# 5. Engineering methodology

1. **Combine loads** for ultimate and serviceability.
2. **Check bending** and compute the steel area.
3. **Check shear** and detailing.
4. **Check serviceability** (deflection, crack width).
5. **Detail** for buildability and durability.

# 6. Practical implementation procedures

1. Combination:

   ```sh
   python3 tools/design.py combo --dead 10 --live 5
   # ULS 22.0  SLS 15.0
   ```

2. RC section:

   ```sh
   python3 tools/design.py rc --moment 150 --b 300 --d 500 --fck 30 --fy 500
   # K 0.0667  z 475 mm  As 726 mm2
   ```

3. If `K > 0.167`, the section needs compression steel or a larger depth.
4. Check minimum and maximum steel, bar spacing and cover.
5. Check shear and deflection; bending steel is not the whole design.
6. Record the code, factors and assumptions.

**Acceptance:** combinations and section checks documented, detailing complete.

**Stop condition:** `K` exceeds the singly reinforced limit — stop and change the
section or add compression steel. **Rollback:** keep the previous design until
checked.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Section overstressed | wrong combination | use the code factors |
| Cracks at service | deflection/crack width | check SLS |
| Compression steel omitted | K above limit | add steel or depth |
| Shear failure | bending-only design | shear links |
| Poor buildability | congested bars | detailing and bar sizes |
| Durability | cover too small | exposure-class cover |

# 8. Real-world examples

A 300 × 500 mm section with 150 kN·m at `fck = 30` and `fy = 500` has `K = 0.067`,
well below the 0.167 limit, and needs about 726 mm² of steel — three 20 mm bars.
At 600 kN·m, `K` exceeds 0.167 and the section needs compression steel or more
depth; adding tension steel alone is not a valid answer.

# 9. Safety and reliability considerations

- Design codes are safety documents; follow the factors and detailing rules.
- Shear and punching failures are brittle; they need their own checks.
- Fire and seismic requirements change the detailing.
- Construction tolerances affect cover and effective depth.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given forces, the learner combines loads and sizes reinforcement.
- A checker or a second engineer reviews the design.

# 11. Sources and attribution

- Mosley, Bungey & Hulse, *Reinforced Concrete Design*.
- EN 1992 / ACI 318 — concrete design codes.
- `civ.structural-analysis` — the forces.
- `civ.construction-materials` — the concrete.

# 12. Competency requirements for progression

- **L1:** combinations and simple steel.
- **L2:** RC and steel member checks.
- **L3:** seismic and prestressed design.
- **L4:** new systems with measured performance.
