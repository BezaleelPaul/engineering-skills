---
name: fluid-mechanics
description: Check pipe flow before it is built - Reynolds number and regime, laminar versus turbulent friction, Darcy-Weisbach pressure drop, minor losses, pump power and cavitation margin, with a runnable calculator. Use when sizing a pump, explaining a pressure drop, or deciding why a line that works on paper loses head.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Pipe flow is decided by the regime, the friction factor and the losses that are
not in the straight length. This skill computes all three and returns a pump
duty that can be checked against a curve.

Taxonomy subdomain: `mech.fluid-mechanics` (prerequisites `mech.thermodynamics`,
`mech.statics-dynamics`).

# 2. Prerequisite knowledge

- Continuity and Bernoulli
- Viscosity and density
- Laminar and turbulent flow
- Pump curves and system curves

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute Reynolds number and identify the regime |
| 2 Intermediate | Friction factor, pressure drop, pump power, minor losses |
| 3 Advanced | Network analysis, transients, cavitation and two-phase flow |
| 4 Expert | New designs or methods with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/pipe.py    Reynolds, Swamee-Jain friction, pressure drop, pump power
tests/test_pipe.py
```

Steady, single-phase, incompressible flow in a circular pipe. Minor losses and
non-circular ducts are handled by the same equations with the right inputs, which
the procedure explains.

# 5. Engineering methodology

1. **Compute the Reynolds number** first; everything else depends on the regime.
2. **Get the friction factor** from 64/Re (laminar) or Colebrook/Swamee-Jain
   (turbulent), never by guessing 0.02.
3. **Sum major and minor losses**; fittings often dominate a short line.
4. **Match the pump** to the system curve at the duty point.
5. **Check NPSH** against the fluid's vapour pressure.

# 6. Practical implementation procedures

1. Reynolds:

   ```sh
   python3 tools/pipe.py re --density 1000 --velocity 2 --diameter 0.05 \
     --viscosity 0.001
   # Re 100000.0  turbulent
   ```

2. Friction factor:

   ```sh
   python3 tools/pipe.py friction --re 100000 --roughness 0.000045 --diameter 0.05
   # f 0.0180  turbulent
   ```

3. Pressure drop:

   ```sh
   python3 tools/pipe.py drop --friction 0.018 --length 10 --diameter 0.05 \
     --density 1000 --velocity 2
   # pressure drop ... Pa
   ```

4. Pump power:

   ```sh
   python3 tools/pipe.py power --flow 0.004 --drop 18000 --efficiency 0.7
   # hydraulic 72.0 W  shaft 102.9 W
   ```

5. Add minor losses as `ΣK ρv²/2`, using the velocity in the fitting.
6. Check NPSH: `NPSHa = (p_atm − p_vap)/(ρg) + z − h_f`.

**Acceptance:** regime established, friction factor computed, major and minor
losses summed, pump duty and NPSH checked.

**Stop condition:** NPSHa is below NPSHr — stop; the pump will cavitate and no
throttle fixes it. **Rollback:** keep the previous line size until the new one is
measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Flow lower than predicted | minor losses ignored | add fittings and valves |
| Friction factor guessed | 0.02 everywhere | compute from Re and roughness |
| Pump cavitates | NPSH margin too small | raise suction head, lower temperature |
| Pressure drop doubles unexpectedly | velocity doubled | drop scales with v² |
| Wrong regime | viscosity or diameter units | check SI, compute Re |
| Pump runs off curve | system curve mismatch | measure the duty point |
| Air lock | high point without vent | vent or re-route |

# 8. Real-world examples

Water at 2 m/s in a 50 mm pipe: `Re = 1000 × 2 × 0.05 / 0.001 = 100 000`,
turbulent. With roughness 45 µm and diameter 50 mm, Swamee-Jain gives `f ≈ 0.018`.

Over 10 m, `Δp = f (L/D) (ρv²/2) = 0.018 × 200 × 2000 = 7200 Pa`. At 4 L/s the
hydraulic power is `0.004 × 7200 = 28.8 W`; at 70% efficiency the shaft needs
41 W. Double the velocity and the pressure drop quadruples — the reason a line
that "just needs a bigger pump" usually needs a bigger pipe.

# 9. Safety and reliability considerations

- Cavitation destroys impellers; keep an NPSH margin above the vapour pressure.
- Water hammer from fast valve closure can exceed the design pressure; add
  surge protection.
- Relief and isolation are safety functions, not accessories.
- Verify the duty point with a flow meter, not the pump nameplate.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a line and a duty, the learner computes Re, `f`, `Δp` and pump power.
- A measured flow and pressure confirm the prediction within tolerance.

# 11. Sources and attribution

- White, *Fluid Mechanics* — pipe flow and losses.
- Munson et al., *Fundamentals of Fluid Mechanics* — pump and system curves.
- `mech.thermodynamics` — properties and energy balance.
- `mech.machine-design` — pumps, seals and bearings.

# 12. Competency requirements for progression

- **L1:** Reynolds number and regime.
- **L2:** friction, losses, pump power, NPSH.
- **L3:** networks, transients, cavitation, two-phase.
- **L4:** new designs with measured performance.
