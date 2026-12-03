---
name: packaging
description: Connect the die to the world and survive the thermal cycles - wire bond and flip-chip, CTE mismatch, solder-joint fatigue life, package thermal path and reliability tests, with a runnable calculator. Use when a package cracks in temperature cycling, when a die-to-package mismatch is being ignored, or when choosing between wire bond and flip-chip.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Packaging is electrical, thermal and mechanical at once. This skill computes the
thermal-cycle strain that fatigue-cracks joints, and names the trades behind the
package choice.

Taxonomy subdomain: `semi.packaging` (prerequisites `semi.cmos-process`,
`hw.thermal-mechanical`).

# 2. Prerequisite knowledge

- Thermal expansion and CTE
- Solder alloys and creep
- Thermal resistance
- Transmission lines for high-speed pins

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Name package types and the die-attach path |
| 2 Intermediate | Compute thermal strain and fatigue life; choose bond vs flip-chip |
| 3 Advanced | Co-design of thermal, mechanical and signal integrity |
| 4 Expert | New package architectures with measured reliability |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/package.py    solder shear strain and Coffin-Manson cycles
tests/test_package.py
```

First-order fatigue estimate. Real joints have creep, intermetallics, voids and
complex geometry; the tool shows the scaling and the dominant terms.

# 5. Engineering methodology

1. **List the CTE stack**: die, attach, substrate, board.
2. **Compute the shear strain** from the mismatch and the joint height.
3. **Estimate cycles** with Coffin-Manson; compare with the qualification.
4. **Check the thermal path** with `hw.thermal-mechanical`.
5. **Check the electrical path** for high-speed pins.

# 6. Practical implementation procedures

1. Compute strain and life:

   ```sh
   python3 tools/package.py solder --length 10 --dalpha 12e-6 --dt 100 --height 0.5
   # strain 0.02400  cycles 156
   ```

2. Shorten the die edge, increase joint height, or add underfill to reduce strain.
3. Compare with the qualification profile: the target is thousands of cycles.
4. Check the junction temperature with the package thermal resistance.
5. Verify with temperature cycling and a failure analysis.

**Acceptance:** CTE stack stated, strain and life computed, thermal path checked,
qualification planned.

**Stop condition:** the predicted life is below the qualification requirement and
geometry cannot fix it — stop and change the package family. **Rollback:** keep the
previous package until qualification passes.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Joint cracks in cycling | CTE mismatch, tall stack | underfill, shorter die, compliant joint |
| Warpage at reflow | CTE and moisture | bake, balance stack |
| Thermal limit hit | package theta | heat spreader, better TIM |
| High-speed pins ring | package inductance | flip-chip, ground pins |
| Popcorn cracking | moisture | dry pack and bake |
| Early field failures | fatigue not qualified | life test, derate |

# 8. Real-world examples

A 10 mm die edge with a 12 ppm/K mismatch, 100 K swing and 0.5 mm joint height
gives a shear strain of 0.024. With `εf = 0.3` and `c = 0.44`, Coffin-Manson
predicts about 156 cycles — far below a qualification target of 1,000.

Halve the die edge or double the joint height and the strain halves; cycles rise by
`2^(1/c) ≈ 4.8×`. That is why package geometry is a reliability parameter, not a
mechanical detail.

# 9. Safety and reliability considerations

- Moisture-induced cracking needs dry-pack handling and bake-out.
- Thermal interface degradation raises Tj over life.
- Solder fatigue is a wear-out mechanism; design for the mission profile.
- Package warpage affects board assembly yield.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a stack, the learner computes strain and cycles and proposes a fix.
- Temperature cycling confirms the predicted life order.

# 11. Sources and attribution

- Lau, *Semiconductor Packaging* — technologies and reliability.
- Tummala, *Fundamentals of Microsystems Packaging*.
- `hw.thermal-mechanical` — the thermal path.
- `semi.cmos-process` — the die being packaged.

# 12. Competency requirements for progression

- **L1:** package types and die attach.
- **L2:** strain, fatigue, bond vs flip-chip.
- **L3:** co-design across thermal, mechanical and SI.
- **L4:** new architectures with measured reliability.
