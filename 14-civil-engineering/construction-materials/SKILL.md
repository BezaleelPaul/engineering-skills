---
name: construction-materials
description: Specify concrete and aggregate that will last - water/cement ratio and strength, cement content, aggregate grading and fineness modulus, curing and durability, with a runnable calculator. Use when a mix is specified by habit, when workability and strength conflict, or when a durability exposure needs a maximum w/c.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Concrete is a mixture with two constraints: it must be workable when wet and durable
when hard. This skill computes the cement content and grading, and connects them to
strength and exposure.

Taxonomy subdomain: `civ.construction-materials` (prerequisite
`mech.materials-mechanics`).

# 2. Prerequisite knowledge

- Cement hydration
- Aggregate grading
- Water/cement ratio and strength
- Curing and durability

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Name the constituents and the w/c effect |
| 2 Intermediate | Mix design, grading, exposure limits, testing |
| 3 Advanced | Admixtures, supplementary cementitious materials, durability modelling |
| 4 Expert | New mixes or materials with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/materials.py    fineness modulus, cement content from water and w/c
tests/test_materials.py
```

Mix arithmetic. A full mix design also needs aggregate proportions, moisture
correction and trial batches; the tool sets the water and cement.

# 5. Engineering methodology

1. **Start from the exposure class** and its maximum w/c and minimum cement.
2. **Choose w/c for strength**, then check the durability limit.
3. **Fix the water content** for workability.
4. **Compute cement**, then aggregate by absolute volume.
5. **Test**: slump, air, cubes, and the durability indicators.

# 6. Practical implementation procedures

1. Grading:

   ```sh
   python3 tools/materials.py fm --retained "0,10,30,60,85,98"
   # fineness modulus ...
   ```

2. Cement content:

   ```sh
   python3 tools/materials.py mix --water 180 --wc 0.5
   # cement 360 kg/m3  paste 540
   ```

3. Lower w/c means more cement and higher strength; check the minimum cement for
   durability as well.
4. Adjust for aggregate moisture at batching.
5. Cure for the specified time; strength gain continues with moisture.
6. Record the mix, the exposure and the test results.

**Acceptance:** exposure and w/c stated, cement computed, grading and curing
specified, tests recorded.

**Stop condition:** the required strength needs a w/c below the durability limit and
the cement content becomes excessive — stop and use an admixture or a different
cement. **Rollback:** keep the previous mix until trial batches pass.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Strength low | w/c too high or poor curing | lower w/c, cure |
| Workability poor | water too low | admixture, not more water |
| Segregation | grading gap | blend aggregates |
| Cracking | shrinkage, heat | curing, cement content, joints |
| Durability failure | w/c above exposure limit | follow the limit |
| Batch variation | moisture not corrected | measure aggregate moisture |

# 8. Real-world examples

180 kg/m³ of water at `w/c = 0.5` needs 360 kg/m³ of cement. At `w/c = 0.4` it needs
450 kg/m³ — stronger and less permeable, and hotter and more shrinkage-prone. The
exposure class sets the maximum w/c, so the choice is not only about strength.

A fineness modulus around 2.5–3.0 for fine aggregate and 6–7 for coarse is typical;
a gap between them produces a harsh mix that segregates or bleeds.

# 9. Safety and reliability considerations

- Cement dust is hazardous; use respiratory protection.
- Alkali-silica reaction and chlorides need testing for durable structures.
- Curing failures are invisible until the surface dusts or cracks.
- Test cubes are a sample, not the structure; correlate with in-situ tests.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given an exposure and strength, the learner selects w/c and cement content.
- Trial batches and cube tests confirm the mix.

# 11. Sources and attribution

- Neville, *Properties of Concrete* — mix design and durability.
- `mech.materials-mechanics` — strength and failure.
- `civ.structural-design` — how the concrete is used.
- `quality-engineering` — testing and variation.

# 12. Competency requirements for progression

- **L1:** constituents and w/c.
- **L2:** mix design, grading, exposure, testing.
- **L3:** admixtures and durability.
- **L4:** new materials with measured performance.
