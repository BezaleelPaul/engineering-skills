---
name: magnetics
description: Size and check magnetic components - flux density, saturation, stored energy and buck-inductor selection with ripple and peak current, using a runnable calculator. Use when choosing an inductor for a converter, checking a core will not saturate, or explaining why a supply drops out under load.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Magnetics is where switching supplies fail quietly: the circuit is correct and
the core saturates. This skill computes the flux and current margins before the
part is ordered.

Taxonomy subdomain: `ee.magnetics` (prerequisite `ee.circuit-fundamentals`).

# 2. Prerequisite knowledge

- Faraday's law and inductance
- Magnetic flux, flux density, permeability
- Saturation and core loss
- Buck/boost operating principle

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute stored energy and basic inductance relations |
| 2 Intermediate | Size an inductor for ripple/peak current; check saturation |
| 3 Advanced | Optimise core/winding for loss, thermal and EMC |
| 4 Expert | New magnetic designs or materials with measured benchmarks |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/inductor.py    buck inductor sizing, energy, flux density
tests/test_inductor.py
```

Ideal inductor equations; core loss and winding loss need the core datasheet and
are separate steps.

# 5. Engineering methodology

1. **Start from ripple and peak current**, not just inductance.
2. **Check flux density against saturation** at the peak current, at the worst
   temperature.
3. **Check thermal**: winding loss at RMS current.
4. **Leave margin**: saturation falls with temperature in ferrites; 20–30% headroom
   is normal.
5. **Measure**: a current probe on the inductor is the only proof.

# 6. Practical implementation procedures

1. Choose the ripple fraction (20–40% typical).
2. Size the inductance:

   ```sh
   python3 tools/inductor.py buck --vin 24 --vout 12 --f 100e3 --iout 2 --ripple 0.3
   # duty 0.5000, delta I 0.6000, L required 100.00 uH, peak 2.3000 A
   ```

3. Compute flux density at peak current:

   ```sh
   python3 tools/inductor.py flux --n 40 --ae 100e-6 --l 100e-6 --i 2.3
   # B = 0.5750 T
   ```

4. Compare with the core's saturation at operating temperature (often 0.3–0.4 T
   for ferrite). If close, increase turns or core size.
5. Check winding loss at RMS current and the thermal rise.
6. Verify with a current probe and a thermal camera.

**Acceptance:** inductance meets ripple target, B_peak < B_sat with margin,
winding loss within thermal budget.

**Stop condition:** the core saturates at peak current — stop; more copper will
not fix it. **Rollback:** keep the previous magnetics until the new one is
measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Supply drops out at load | core saturation | more turns/larger core |
| Inductor hot at light load | core loss at high frequency | different material/thinner core |
| Ripple much larger than calculated | wrong inductance or saturation | measure L at bias, check core |
| Audible noise | magnetostriction/loose windings | varnish, frequency change |
| Peak current higher than design | insufficient inductance | recalculate with worst-case Vin |
| Efficiency drops at high temp | saturation falls, winding resistance rises | thermal margin |

# 8. Real-world examples

24 V → 12 V at 2 A, 100 kHz, 30% ripple:

```
duty 0.5, ΔI 0.6 A, L = 100 µH, I_peak = 2.3 A
```

With 40 turns on a 100 mm² core, peak flux is 0.575 T — above a typical ferrite
saturation of 0.4 T. The fix is more turns or a larger core; the inductance value
alone looked fine, which is exactly why the flux check is separate.

# 9. Safety and reliability considerations

- Saturation at high temperature can be sudden; derate from the datasheet curve.
- Winding insulation and creepage matter at mains voltages.
- A saturating inductor can destroy the switch in microseconds; add current limit.
- Measure, don't assume; core losses are hard to predict from first principles.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a converter specification, the learner sizes L, computes peak flux and
  confirms margin.
- A current-probe measurement matches the predicted ripple and peak.

# 11. Sources and attribution

- Erickson & Maksimovic, *Fundamentals of Power Electronics* — inductor design.
- Goldman, *Magnetic Components for Power Electronics* — practical magnetics.
- TDK/Ferroxcube application notes — saturation and core loss data.

# 12. Competency requirements for progression

- **L1:** energy and basic relations.
- **L2:** inductor sizing with saturation and thermal checks.
- **L3:** loss-optimal design and EMC.
- **L4:** new magnetic designs with measured benchmarks.
