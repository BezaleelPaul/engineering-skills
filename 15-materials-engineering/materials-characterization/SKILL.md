---
name: materials-characterization
description: Choose and read a characterization technique before trusting a materials claim - Bragg/XRD geometry, peak indexing, SEM/EDS, thermal analysis and sample preparation, with a runnable diffraction calculator. Use when identifying a phase, checking a lattice parameter, interpreting a diffraction peak, or deciding which instrument can answer a question.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Characterization answers "what is this, really?" — and every technique has a
blind spot. This skill selects the technique for the question, computes the
geometry correctly, and states what the measurement cannot show.

Taxonomy subdomain: `mat.characterization` (prerequisites `mat.crystal-structure`,
`res.statistics`).

# 2. Prerequisite knowledge

- Crystal structures and Miller indices
- Wave diffraction and interference
- Electron microscopy basics
- Thermal analysis (DSC/TGA) basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Prepare a sample and acquire a usable pattern/image |
| 2 Intermediate | Index peaks, compute d-spacings, choose a technique, state limits |
| 3 Advanced | Combine techniques, quantify uncertainty and artefacts |
| 4 Expert | Develop methods or standards adopted by the community |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/xrd.py    Bragg's law and cubic d-spacing/2θ
tests/test_xrd.py
```

Geometry only. Peak identification against a database (ICDD/COD) and quantitative
phase analysis are separate, expert steps.

# 5. Engineering methodology

1. **State the question** before the technique: phase, composition, morphology,
   thermal event, or defect.
2. **Match technique to question**: XRD for phase/lattice, SEM-EDS for
   morphology/composition, DSC for transitions, optical for microstructure.
3. **Prepare for the technique**, not for convenience: flat, clean, representative.
4. **Compute the geometry** and check it against the pattern.
5. **Report the limit**: detection threshold, sampling volume, surface sensitivity.

# 6. Practical implementation procedures

1. Acquire the pattern/image with the instrument's calibration recorded.
2. Index the strongest peaks:

   ```sh
   python3 tools/xrd.py cubic --a 3.615 --hkl 111 --wavelength 1.5406
   # d-spacing  2.087121 A
   # 2-theta    43.3169 deg
   ```

3. Convert a measured 2θ to d-spacing with `xrd.py bragg` and compare with the
   reference.
4. For composition, pair EDS with a standard; a spectrum without standards is
   semi-quantitative at best.
5. State detection limits (XRD typically a few percent for a minor phase).
6. Keep raw data and instrument settings with the report.

**Acceptance:** peaks indexed, geometry consistent, technique limits stated,
raw data retained.

**Stop condition:** the pattern cannot be indexed with the candidate phases — stop
and consider a second technique before concluding. **Rollback:** none; keep the
raw data and report the failed identification.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Peaks shifted | sample displacement or stress | check alignment; distinguish strain |
| Extra peaks | second phase or impurity | index before declaring |
| "Amorphous" | poor signal or wrong range | longer scan, check detector |
| EDS overclaims composition | no standards, rough surface | polish, use standards |
| SEM image unrepresentative | one field of view | sample multiple areas |
| DSC event missed | wrong heating rate | rerun at a different rate |

# 8. Real-world examples

Copper FCC, `a = 3.615 Å`, Cu Kα `λ = 1.5406 Å`, (111) plane:

```
d = 3.615/√3 = 2.087 Å
2θ = 2·asin(λ/2d) = 43.32°
```

A measured peak at 43.3° with that d-spacing is consistent with FCC copper. A
shift of a few tenths of a degree may be strain or sample displacement — the
geometry alone does not tell you which, and the report should say so.

# 9. Safety and reliability considerations

- X-ray instruments: follow radiation safety procedures and interlocks.
- Sample preparation can change the sample (polishing strain, heating).
- EDS is surface-sensitive; a contaminated surface gives the wrong composition.
- Never report a phase identification from a single peak.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a pattern and a candidate phase, the learner indexes the main peaks and
  states the confidence and limits.
- A reviewer can recompute d-spacings from the reported wavelength and angle.

# 11. Sources and attribution

- Cullity & Stock, *Elements of X-ray Diffraction* — Bragg geometry and indexing.
- Leng, *Materials Characterization* — SEM, EDS and complementary techniques.
- Python `math` documentation — the numerics used here.

# 12. Competency requirements for progression

- **L1:** acquire a usable pattern or image.
- **L2:** index main peaks and state technique limits.
- **L3:** combine techniques and quantify artefacts.
- **L4:** methods or standards adopted by the community.
