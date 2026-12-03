---
name: surveying
description: Put points on the ground in coordinates - bearings and distances, traverse computation and closure, precision ratios, levels and GNSS, with a runnable calculator. Use when a traverse does not close, when coordinates from two sources disagree, or when setting out a structure.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Surveying turns geometry on the ground into coordinates and back. This skill
computes a traverse and its closure, which is the first check that the survey is
internally consistent.

Taxonomy subdomain: `civ.surveying` (prerequisite `ee.measurement`).

# 2. Prerequisite knowledge

- Angles, bearings and coordinates
- Traverse and closure
- Levelling and datums
- GNSS and total stations

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Convert bearing and distance to coordinates |
| 2 Intermediate | Traverse, closure, precision, setting out |
| 3 Advanced | Geodetic datums, network adjustment, deformation monitoring |
| 4 Expert | New methods or standards with measured accuracy |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/survey.py    traverse coordinates, closure and precision
tests/test_survey.py
```

Plane surveying arithmetic. Real work needs datum transformations, instrument
calibration and a network adjustment; the tool gives the closure and the geometry.

# 5. Engineering methodology

1. **Fix the datum and the coordinate system** before any measurement.
2. **Close the traverse**; a misclosure must be explained, not averaged away.
3. **Check the precision ratio** against the specification.
4. **Adjust** by a documented method if within tolerance.
5. **Set out** from control, and check back.

# 6. Practical implementation procedures

1. Traverse:

   ```sh
   python3 tools/survey.py traverse --legs "100:45,150:135"
   # dE 176.777  dN -35.355  closure 180.278
   ```

2. For a closed loop the sums of ΔE and ΔN should be zero.
3. Precision is perimeter / closure; a 1:5000 traverse is tighter than 1:1000.
4. Adjust within tolerance; reject and re-observe outside it.
5. Record the datum, the instrument and the closure.

**Acceptance:** datum stated, traverse closed or adjusted, precision reported.

**Stop condition:** the misclosure exceeds the specification — stop and re-observe;
an adjusted bad survey is still a bad survey. **Rollback:** keep the previous control
coordinates until the new survey is checked.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Traverse does not close | angle or distance error | re-observe |
| Coordinates differ between sources | datum/projection | transform explicitly |
| Setting-out error | prism constant or scale | calibrate |
| Levels drift | instrument error, refraction | close the level run |
| GNSS height off | geoid vs ellipsoid | apply the geoid model |
| Scale factor ignored | projection distortion | apply the grid factor |

# 8. Real-world examples

A traverse of 100 m at 45° and 150 m at 135° gives `ΔE = 176.8 m` and
`ΔN = −35.4 m`. The endpoint is not the start — that is the open traverse, and the
closure is the distance from start to end.

For a closed loop, the same sums should vanish. A 0.02 m closure on a 400 m
perimeter is 1:20,000, good for setting out; 0.2 m is 1:2,000, acceptable for a
topographic survey and not for a machine base.

# 9. Safety and reliability considerations

- Working near traffic and excavations needs a traffic management plan.
- GNSS and total stations need calibration and check shots.
- Control points must be protected and referenced.
- Coordinates are only as good as the datum they are in.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a traverse, the learner computes closure and precision.
- A check shot to a known point confirms the set-out.

# 11. Sources and attribution

- Ghilani, *Elementary Surveying*.
- `ee.measurement` — instrument accuracy and uncertainty.
- `civ.construction-management` — setting out on site.

# 12. Competency requirements for progression

- **L1:** bearing/distance to coordinates.
- **L2:** traverse, closure, set-out.
- **L3:** datums and adjustment.
- **L4:** new methods with measured accuracy.
