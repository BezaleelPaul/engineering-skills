---
name: transportation
description: Design a road that can stop and carry - stopping sight distance, reaction and braking, grade effects, horizontal and vertical geometry, capacity and pavement, with a runnable calculator. Use when a curve needs a sight line, when a downgrade is being ignored, or when capacity is quoted without the level of service.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Transportation design is geometry matched to human reaction and vehicle capability.
This skill computes stopping sight distance, the first constraint on vertical and
horizontal alignment.

Taxonomy subdomain: `civ.transportation` (prerequisites `res.statistics`,
`civ.hydraulics`).

# 2. Prerequisite knowledge

- Kinematics and friction
- Geometric design elements
- Traffic flow and capacity
- Pavement structures

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute stopping sight distance |
| 2 Intermediate | Geometry, capacity and pavement for a road class |
| 3 Advanced | Network design, traffic modelling, safety analysis |
| 4 Expert | New designs with measured safety or capacity gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/transport.py    stopping sight distance
tests/test_transport.py
```

SSD arithmetic. Real design needs the full standards for crest/sag curves, super-
elevation and capacity; the tool gives the distance those elements must provide.

# 5. Engineering methodology

1. **Choose the design speed** from the road class and context.
2. **Compute SSD** from reaction time, friction and grade.
3. **Provide the sight line** on crest curves and around obstructions.
4. **Check capacity** at the target level of service.
5. **Design the pavement** for the traffic and the subgrade.

# 6. Practical implementation procedures

1. Sight distance:

   ```sh
   python3 tools/transport.py ssd --speed 100 --friction 0.35
   # SSD 181.8 m  (reaction 69.4 + braking 112.4)
   ```

2. On a downgrade the braking term grows; on an upgrade it shrinks.
3. Check the crest curve provides at least the SSD.
4. Check horizontal curves for lateral friction and superelevation.
5. Check capacity with the traffic volume and the level of service.
6. Record the design speed, friction and grade.

**Acceptance:** design speed and SSD computed, sight line and capacity checked,
pavement designed.

**Stop condition:** the alignment cannot provide the SSD within the constraints —
stop and reduce the design speed or realign. **Rollback:** keep the previous
alignment until reviewed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Crest hides a stopped vehicle | SSD not provided | flatten the curve |
| Wet-road crashes | friction assumed dry | use wet friction |
| Downgrade crashes | grade ignored | increase SSD |
| Congestion | capacity not checked | add lanes or manage demand |
| Rutting | pavement under-designed | traffic and subgrade |
| Drainage failure | crossfall and ditches | hydraulic design |

# 8. Real-world examples

At 100 km/h with `f = 0.35` and a 2.5 s reaction, the SSD is 181.8 m: 69.4 m of
reaction and 112.4 m of braking. On a 5% downgrade the braking distance grows by
about 15%, and the crest curve must be flatter to keep the same sight line.

A road designed with a dry friction coefficient looks safe in the calculation and
fails in rain, which is when most loss-of-control crashes happen.

# 9. Safety and reliability considerations

- Design speed and actual operating speed differ; consistency matters.
- Wet friction and night visibility are design cases.
- Vulnerable road users need lower speeds and separation.
- Drainage failures undermine pavements and create aquaplaning.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a design speed, the learner computes SSD and checks the alignment.
- A road safety audit reviews the design independently.

# 11. Sources and attribution

- AASHTO, *A Policy on Geometric Design of Highways and Streets*.
- `civ.hydraulics` — drainage.
- `res.statistics` — traffic data.
- `civ.construction-materials` — pavement materials.

# 12. Competency requirements for progression

- **L1:** SSD.
- **L2:** geometry, capacity, pavement.
- **L3:** network and safety analysis.
- **L4:** designs with measured gains.
