---
name: crystal-structure
description: Reason from atomic arrangement to material properties - unit cells, coordination, atomic packing factor, lattice parameter and density for SC/BCC/FCC/HCP, with a runnable calculator. Use when explaining density or ductility differences, checking a lattice parameter, or connecting processing to structure before choosing a material.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Structure at the atomic scale sets density, slip behaviour and, eventually,
strength. This skill makes the geometry exact and the vocabulary precise.

Taxonomy subdomain: `mat.crystal-structure` (prerequisite `xd.applied-physics`).

# 2. Prerequisite knowledge

- Atomic bonding (metallic, ionic, covalent)
- Unit cells and Miller indices
- Atomic radius and atomic weight
- Density and Avogadro's number

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Name SC/BCC/FCC/HCP and their coordination numbers |
| 2 Intermediate | Compute lattice parameter, APF and density; relate to properties |
| 3 Advanced | Relate defects, texture and processing to structure and behaviour |
| 4 Expert | Establish new structure–property relationships experimentally |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/lattice.py    lattice parameter, atoms/cell, APF, density for SC/BCC/FCC/HCP
tests/test_lattice.py
```

Assumes hard spheres and the ideal HCP `c/a = 1.633`. Real metals deviate
slightly; report the assumption.

# 5. Engineering methodology

1. **Identify the structure** from the material or the diffraction pattern.
2. **Compute the geometry**: `a` from `r`, atoms per cell, APF.
3. **Check density** against the handbook value; a large gap means the structure
   or the radius is wrong (or the material is not single-phase).
4. **Connect to behaviour**: FCC has 12 slip systems and is ductile; HCP has fewer
   and is brittle; BCC is strong but has a ductile–brittle transition.
5. **State assumptions**: pure element, ideal spheres, room temperature.

# 6. Practical implementation procedures

1. Look up structure, atomic radius and atomic weight.
2. Compute:

   ```sh
   python3 tools/lattice.py analyse --structure fcc --radius 0.128 --weight 63.55
   # lattice parameter 0.3620 nm
   # packing factor     0.7405
   # density            8.895 g/cm^3
   ```

3. Compare the computed density with the handbook (Cu ≈ 8.96 g/cm³). Agreement
   within a few percent validates the structure and radius.
4. Use the result to explain a property difference (ductility, density,
   alloying behaviour).
5. Record the assumptions and the source of the radius.

**Acceptance:** density within a few percent of the reference, structure and
assumptions stated.

**Stop condition:** computed density disagrees by more than ~5% — stop; the
structure, radius or purity assumption is wrong. **Rollback:** none; the
calculation is the artifact.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Density 20% off | wrong atoms per cell | SC 1, BCC 2, FCC 4, HCP 6 |
| Lattice parameter 2× off | used diameter as radius | halve it |
| HCP density off | assumed c/a = 1 | include 1.633 |
| Ductility explained by density | wrong property link | slip systems, not packing alone |
| All metals "FCC" | assumption | check the actual structure |
| Units wrong | nm vs cm | convert before cubing |

# 8. Real-world examples

Copper, FCC, `r = 0.128 nm`, `A = 63.55 g/mol`:

```
a = 0.3620 nm
atoms/cell = 4, coordination = 12
APF = 0.7405
density = 8.895 g/cm^3   (handbook 8.96)
```

The 0.7% gap is expected from the rounded radius. The same computation for iron
(BCC, `r = 0.124`, `A = 55.85`) gives ≈7.9 g/cm³, matching the handbook — and the
FCC/BCC difference is the starting point for explaining why austenite and ferrite
have different densities and slip behaviour.

# 9. Safety and reliability considerations

- Structure–property links are trends, not guarantees; alloying and defects
  dominate real behaviour.
- Do not use density agreement alone to certify a material; it is a consistency
  check.
- For high-temperature or irradiated service, the room-temperature structure may
  not apply.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a material, the learner computes density from structure and compares it
  with a reference, explaining any gap.
- A reviewer can reproduce every number from `r`, `A` and the structure.

# 11. Sources and attribution

- Callister & Rethwisch, *Materials Science and Engineering: An Introduction* —
  unit cells, APF, density.
- Shackelford, *Introduction to Materials Science for Engineers* — structure and
  properties.
- Python `math` documentation — the geometry used here.

# 12. Competency requirements for progression

- **L1:** identify structures and coordination.
- **L2:** compute geometry and density; connect to properties.
- **L3:** defects, texture and processing relationships.
- **L4:** new structure–property results.
