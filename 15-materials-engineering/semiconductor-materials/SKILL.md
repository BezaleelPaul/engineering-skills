---
name: semiconductor-materials
description: Reason about semiconductor materials from carriers to junctions - intrinsic concentration, doping and majority carriers, mobility and resistivity, depletion width and bandgap, with a runnable calculator. Use when choosing a doping level, explaining why a layer is too resistive, or comparing silicon with a wide-bandgap material.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A semiconductor's behaviour follows from bandgap, doping and mobility. This skill
computes the carrier concentrations and resistivity that set device behaviour, and
the junction width that sets capacitance and breakdown.

Taxonomy subdomain: `mat.semiconductor-materials` (prerequisite
`mat.crystal-structure`).

# 2. Prerequisite knowledge

- Crystal structure and defects
- Band theory and the bandgap
- Fermi level and carrier statistics
- Drift, diffusion and mobility

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain doping, majority carriers and the bandgap |
| 2 Intermediate | Compute carrier concentrations, resistivity and junction width |
| 3 Advanced | Wide-bandgap materials, defects, lifetime and process integration |
| 4 Expert | New materials or processes with measured device gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/semi.py    carrier concentrations, resistivity, depletion width
tests/test_semi.py
```

Room-temperature, non-degenerate, complete-ionisation assumptions. Real devices
add Fermi-Dirac statistics, compensation, defects and temperature dependence; the
tool establishes the design point.

# 5. Engineering methodology

1. **State the temperature and the material**; `ni`, mobility and `εr` all depend
   on both.
2. **Choose doping for the target resistivity**, not the other way round.
3. **Check mass action** `n·p = ni²` to catch a wrong assumption.
4. **Compute the junction width** for the capacitance and breakdown budget.
5. **Compare with a wide-bandgap alternative** when temperature or voltage is
   demanding.

# 6. Practical implementation procedures

1. Carriers from doping:

   ```sh
   python3 tools/semi.py carriers --ni 1e10 --doping 1e16 --type n
   # n 1.000e+16  p 1.000e+04  (electrons)
   ```

2. Resistivity:

   ```sh
   python3 tools/semi.py resistivity --n 1e16 --p 1e4 \
     --mu-n 1350 --mu-p 480
   # resistivity 0.4624 ohm cm
   ```

3. Junction depletion width:

   ```sh
   python3 tools/semi.py depletion --na 1e16 --nd 1e16 --vbi 0.7
   # depletion width 0.4255 um
   ```

4. Check the doping against the process capability; a target resistivity may need
   an implant dose and anneal that the line can hold.
5. For high temperature or high voltage, compare SiC/GaN: wider bandgap, higher
   breakdown field, lower intrinsic carrier concentration.
6. Record the material, temperature and assumptions.

**Acceptance:** material and temperature stated, doping and resistivity consistent,
junction width computed, mass action checked.

**Stop condition:** the required resistivity needs a doping level that the process
cannot control — stop and change the design. **Rollback:** keep the previous
process split until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Resistance higher than predicted | mobility degraded or wrong doping | measure Hall/resistivity |
| Device leaks at temperature | intrinsic carriers rise | wide-bandgap or cooling |
| Junction capacitance wrong | width or area wrong | compute `W`, check area |
| Doping target not met | activation or compensation | anneal, check dose |
| Using 300 K values at 150 °C | `ni` rises steeply | recompute at temperature |
| Resistivity from a table only | ignores the actual mobility | use measured mobility |
| Breakdown early | field crowding at the edge | guard rings, field plates |

# 8. Real-world examples

Phosphorus at `1e16 cm⁻³` in silicon at 300 K gives `n ≈ 1e16` and
`p = ni²/n = 1e4 cm⁻³`. With `μn = 1350` and `μp = 480`, the conductivity is
`q(nμn + pμp) ≈ 2.16 S/cm`, so `ρ ≈ 0.46 Ω·cm`. That is a typical moderately
doped layer.

A symmetric junction with `Na = Nd = 1e16` and `Vbi = 0.7 V` has a depletion width
of about 0.43 µm, split equally between the two sides. Raise the doping tenfold and
the width falls by about `√10 ≈ 3.2` — which is why heavily doped layers make thin,
high-capacitance junctions.

# 9. Safety and reliability considerations

- High-temperature operation raises `ni` exponentially; leakage is a design limit.
- Wide-bandgap devices switch faster and need careful gate drive and layout.
- Defects and contamination dominate yield; process control is part of the design.
- Radiation and latch-up matter in space and harsh environments.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a target resistivity, the learner computes the doping and checks mass action.
- A Hall measurement or CV profile confirms the calculated values.

# 11. Sources and attribution

- Sze & Ng, *Physics of Semiconductor Devices* — carriers, junctions.
- Pierret, *Semiconductor Device Fundamentals* — worked relations.
- `mat.crystal-structure` — the lattice and defects behind the band structure.
- `el.microcontrollers` — where the devices are used.

# 12. Competency requirements for progression

- **L1:** doping, majority carriers, bandgap.
- **L2:** carrier concentration, resistivity, junction width.
- **L3:** wide-bandgap, defects and lifetime.
- **L4:** new materials or processes with measured gains.
