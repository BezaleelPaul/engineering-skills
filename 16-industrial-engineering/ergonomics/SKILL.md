---
name: ergonomics
description: Fit the work to the person - NIOSH lifting limits and the lifting index, anthropometry and reach, postural assessment, workload and cognitive limits, with a runnable lifting calculator. Use when a task is heavy or repetitive, when a workstation causes reaching, or when a safety factor is being applied to a person.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Ergonomics designs the task for the range of people who do it. This skill computes
the NIOSH lifting limit, applies anthropometric ranges, and names the assessment
method for posture and workload.

Taxonomy subdomain: `ind.ergonomics` (prerequisite `xd.human-factors`).

# 2. Prerequisite knowledge

- Anthropometry and percentiles
- Biomechanics of lifting
- Posture and repetition
- Cognitive workload and vigilance

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify a musculoskeletal risk and a poor workstation |
| 2 Intermediate | NIOSH lifting index, RULA/REBA, anthropometric fit |
| 3 Advanced | Programme-level risk reduction, participatory design |
| 4 Expert | Standards or interventions with measured injury reduction |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/ergonomics.py    NIOSH lifting equation: RWL, multipliers, lifting index
tests/test_ergonomics.py
```

One task, one lift. Repetition, carrying, pushing and team lifting need the
standard's extensions; the tool covers the two-handed symmetric lift that the
equation was built for.

# 5. Engineering methodology

1. **Observe the real task**, including the worst shift and the worst posture.
2. **Measure the geometry**: horizontal and vertical distance, travel, asymmetry.
3. **Compute the lifting index**; above 1 is a redesign signal.
4. **Fit the workstation** to the 5th–95th percentile range, not the average.
5. **Reduce exposure**: height, reach, load, repetition, duration.
6. **Re-assess after the change**; ergonomics is iterative.

# 6. Practical implementation procedures

1. Measure the lift and compute the limit:

   ```sh
   python3 tools/ergonomics.py lift --load 20 --h 25 --v 75 --d 25 --a 0
   # RWL 23.00 kg  LI 0.870  within limit
   ```

2. A horizontal reach of 50 cm halves the limit:

   ```sh
   python3 tools/ergonomics.py lift --load 20 --h 50 --v 75 --d 25 --a 0
   # RWL 11.50 kg  LI 1.739  EXCEEDS LIMIT
   ```

3. Apply the frequency and coupling multipliers from the standard's tables.
4. For posture, use RULA/REBA on the worst cycle; for repetition, check cycle time
   and recovery.
5. Fix the geometry first: bring the work closer and to the right height.
6. Re-measure the index after the change.

**Acceptance:** geometry measured, LI computed, posture method named, redesign
prioritised by exposure.

**Stop condition:** the load cannot be brought within the limit by geometry — stop
and mechanise or team-lift with a documented procedure. **Rollback:** keep the
previous workstation until the change is evaluated.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "Lift with your knees" | training instead of design | reduce reach and load |
| Average-size workstation | designed for the mean | 5th–95th percentile range |
| Risk assessed at the easy lift | best-case posture | assess the worst cycle |
| LI just under 1 | no margin for variation | target well below 1 |
| Repetition ignored | single-lift analysis | consider cumulative exposure |
| Change evaluated by opinion | no re-measurement | repeat the assessment |

# 8. Real-world examples

A 20 kg lift at 25 cm horizontal, 75 cm vertical, 25 cm travel and no asymmetry has
an RWL of 23 kg: the lifting index is 0.87, within the limit.

Move the load to 50 cm away and the horizontal multiplier falls to 0.5, so the RWL
is 11.5 kg and the same 20 kg load gives an index of 1.74. The load did not change;
the geometry did, and geometry is the cheaper fix.

# 9. Safety and reliability considerations

- Musculoskeletal disorders develop over months; a single assessment is a snapshot.
- Pregnancy, injury and age widen the range; provide adjustment.
- Heat, vibration and PPE interact with load and posture.
- Report discomfort early; late reporting is a chronic injury.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a task, the learner computes the LI and proposes a geometry change.
- The change is re-measured with the same method.

# 11. Sources and attribution

- Waters et al. (1993), *Revised NIOSH equation for the design and evaluation of manual lifting tasks*.
- McAtamney & Corlett (1993), *RULA*.
- Pheasant & Haslegrave, *Bodyspace* — anthropometry.
- `xd.human-factors` — task analysis and error.

# 12. Competency requirements for progression

- **L1:** identify risk and poor fit.
- **L2:** NIOSH, RULA/REBA, anthropometric range.
- **L3:** programme-level reduction and participatory design.
- **L4:** interventions with measured injury reduction.
