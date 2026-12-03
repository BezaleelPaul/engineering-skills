---
name: polymers
description: Design with polymers from the chain up - degree of polymerisation, glass transition and the Fox equation, crystallinity from density, viscoelasticity and processing limits, with a runnable calculator. Use when a plastic part is brittle in winter, when a copolymer's service temperature is unclear, or when choosing between amorphous and semi-crystalline grades.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Polymer properties follow from chain length, architecture and crystallinity, not
from a single density number. This skill computes the three quantities that explain
most of the behaviour and connects them to processing.

Taxonomy subdomain: `mat.polymers` (prerequisite `mat.phase-thermodynamics`).

# 2. Prerequisite knowledge

- Covalent bonds and chain conformation
- Molecular weight and distribution
- Amorphous versus semi-crystalline structure
- Viscoelasticity: creep, relaxation, temperature dependence

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain thermoplastic vs thermoset and Tg |
| 2 Intermediate | Compute DP, Tg and crystallinity; select a grade |
| 3 Advanced | Viscoelastic design, ageing, processing simulation |
| 4 Expert | New polymers or formulations with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/polymer.py    DP, Fox copolymer Tg, crystallinity from density
tests/test_polymer.py
```

Idealised relations. Real grades have additives, fillers, moisture and orientation;
the tool explains the trend, not the datasheet.

# 5. Engineering methodology

1. **Identify the service temperature** relative to Tg and Tm.
2. **Compute chain length** from molecular weight; short chains embrittle.
3. **Estimate copolymer Tg** before assuming a blend behaves like either component.
4. **Use crystallinity** to explain stiffness, barrier and shrinkage.
5. **Design for viscoelasticity**: time and temperature are not separable.

# 6. Practical implementation procedures

1. Degree of polymerisation:

   ```sh
   python3 tools/polymer.py dp --mn 100000 --monomer 104
   # DP 961.5
   ```

2. Copolymer Tg:

   ```sh
   python3 tools/polymer.py fox --w1 0.4 --tg1 373 --w2 0.6 --tg2 243
   # Tg 282.4 K  (9.2 C)
   ```

3. Crystallinity from density:

   ```sh
   python3 tools/polymer.py crystallinity --rho 0.95 \
     --rho-amorphous 0.85 --rho-crystal 1.0
   # crystallinity 70.2%
   ```

4. Compare the service temperature with Tg (and Tm for semi-crystalline grades).
5. Account for creep: a part that passes a short test can sag over a year.
6. Check processing: moisture, shrinkage and weld-line strength.

**Acceptance:** service temperature relative to Tg/Tm, chain length and
crystallinity stated, viscoelastic risk addressed.

**Stop condition:** the service temperature is within ~20 K of Tg for a load-bearing
part — stop and change grade or design. **Rollback:** keep the previous grade until
the new one is tested at temperature and time.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Brittle in cold | service near/below Tg | tougher grade, impact modifier |
| Sag over months | creep | lower stress, thicker section, fibre |
| Warp after moulding | crystallinity/shrinkage gradient | uniform cooling, grade choice |
| Copolymer softer than expected | Fox weighting | compute Tg, do not average |
| Part fails at a weld line | weak interface | gate location, higher melt temp |
| Moisture bubbles | un-dried resin | dry per datasheet |
| "Same plastic" behaves differently | MW or additive difference | specify grade, not family |

# 8. Real-world examples

A copolymer of 40% by weight component A (Tg 373 K) and 60% component B (Tg 243 K)
has, by the Fox equation, `Tg = 282 K (9 °C)`. Neither homopolymer would suggest
that; the weighted reciprocal is what matters. A part used outdoors in winter is
then below its Tg and behaves glassy — brittle, not tough.

## Crystallinity

A polyethylene sample at 0.95 g/cm³ with amorphous 0.85 and crystal 1.00 is about
70% crystalline. That explains its stiffness and barrier, and its shrinkage: the
same part moulded with faster cooling is less crystalline and dimensionally
different.

# 9. Safety and reliability considerations

- Tg is a service limit, not a suggestion; impact strength drops sharply below it.
- Creep failures are slow and quiet; design for the life, not the test.
- Additives and fillers can change flammability and toxicity.
- Recycling changes molecular weight; do not assume virgin properties.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a service, the learner computes Tg and crystallinity and chooses a grade.
- A test at temperature and time confirms creep behaviour.

# 11. Sources and attribution

- Callister & Rethwisch, *Materials Science and Engineering* — polymer structure.
- Osswald & Menges, *Materials Science of Polymers for Engineers* — processing.
- Fox equation (Fox, 1956) — copolymer Tg.
- `mat.phase-thermodynamics` — phase behaviour and transitions.

# 12. Competency requirements for progression

- **L1:** thermoplastic/thermoset, Tg.
- **L2:** DP, copolymer Tg, crystallinity, grade selection.
- **L3:** viscoelastic design and ageing.
- **L4:** new polymers or formulations with measured gains.
