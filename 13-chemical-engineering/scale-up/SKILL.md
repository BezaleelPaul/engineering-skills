---
name: scale-up
description: Move a process from pilot to plant without losing the result - geometric similarity, constant tip speed versus power per volume, mixing and heat-transfer scale-up, and regime checks, with a runnable calculator. Use when a pilot works and the plant does not, when an impeller speed is scaled by ratio, or when mixing time is assumed constant.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Scale-up is the art of choosing which dimensionless group to hold constant. This
skill computes the impeller speed and power ratios for the three common rules, and
names what each one preserves.

Taxonomy subdomain: `chem.scale-up` (prerequisites `chem.reaction-engineering`,
`chem.separations`).

# 2. Prerequisite knowledge

- Dimensional analysis and similarity
- Mixing and impeller power
- Heat transfer correlations
- Residence time and regime

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain geometric similarity and the scale ratio |
| 2 Intermediate | Apply tip-speed and power/volume rules; check mixing and heat |
| 3 Advanced | Scale-up with reaction and mass transfer limits; numbering up |
| 4 Expert | Scale-up methodologies with measured plant performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/scaleup.py    impeller speed and power under three rules
tests/test_scaleup.py
```

Impeller arithmetic. Real scale-up needs mixing time, heat transfer, shear and
residence-time distribution; the tool gives the trade between the rules.

# 5. Engineering methodology

1. **Check geometric similarity**; if the aspect ratio changes, the rules change.
2. **Choose the rule** for what matters: shear, mixing, heat or mass transfer.
3. **Compute speed and power**; the ratios are dramatic.
4. **Check the regime**: laminar, transitional or turbulent.
5. **Pilot the limiting phenomenon**, not the whole plant.

# 6. Practical implementation procedures

1. Constant power per volume:

   ```sh
   python3 tools/scaleup.py impeller --d1 0.1 --d2 1 --n1 10 --mode power
   # n2 2.154  speed ratio 0.2154  power ratio 1000  (power)
   ```

2. Constant tip speed:

   ```sh
   python3 tools/scaleup.py impeller --d1 0.1 --d2 1 --n1 10 --mode tip
   # n2 1  speed ratio 0.1  power ratio 100  (tip)
   ```

3. Tenfold diameter with constant power per volume gives 1000× the power — check
   the motor and the heat.
4. With constant tip speed, power rises 100× and mixing time may lengthen.
5. Check heat transfer area per volume falls as the vessel grows.
6. Record the rule, the ratios and the limiting phenomenon.

**Acceptance:** rule chosen and justified, speed and power ratios computed, regime
and heat checked.

**Stop condition:** no single rule preserves both mixing and heat transfer — stop and
change the geometry or add internals/loops. **Rollback:** keep the pilot conditions
until the plant is characterised.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Plant slower than pilot | mixing time not preserved | power/volume or internals |
| Motor undersized | power ratio ignored | recompute P ∝ n³D⁵ |
| Shear damage at scale | tip speed too high | constant tip speed |
| Heat transfer short | area/volume fell | jacket, coil, external loop |
| Reaction yield drops | mass transfer limit | increase intensity or disperse |
| Same RPM at both scales | ratio not applied | use the rule |

# 8. Real-world examples

A tenfold diameter increase at constant power per volume: speed falls to 0.215×,
power rises 1000× for a 1000× volume. That keeps the mixing intensity but demands a
much larger motor and cooling system.

At constant tip speed: speed falls to 0.1×, power rises only 100×, but the mixing
time often increases and the large vessel may be poorly mixed. The choice is which
failure the process tolerates.

# 9. Safety and reliability considerations

- Motor and shaft sizing must cover the starting torque and the worst viscosity.
- Heat removal at scale is a safety issue for exothermic reactions.
- Mixing failure can create stagnant zones and runaway.
- Scale-up changes the relief scenario.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a pilot, the learner computes both rules and chooses.
- A plant run confirms the limiting phenomenon.

# 11. Sources and attribution

- Zlokarnik, *Scale-up in Chemical Engineering*.
- Paul, Atiemo-Obeng & Kresta, *Handbook of Industrial Mixing*.
- `chem.reaction-engineering` — the reaction at scale.
- `chem.separations` — the separation at scale.

# 12. Competency requirements for progression

- **L1:** similarity and ratio.
- **L2:** speed/power rules, mixing and heat checks.
- **L3:** reaction and mass-transfer-limited scale-up.
- **L4:** methodologies with measured performance.
