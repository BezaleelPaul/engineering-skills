---
name: aerodynamics
description: Estimate lift and drag before the wind tunnel - lift equation, induced drag and aspect ratio, L/D, the standard atmosphere and stall, with a runnable calculator. Use when sizing a wing, comparing configurations, or explaining why induced drag dominates at low speed.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Aerodynamics is force from flow. This skill computes lift and drag from the
coefficients, and the density the aircraft actually flies in.

Taxonomy subdomain: `aero.aerodynamics` (prerequisite `mech.fluid-mechanics`).

# 2. Prerequisite knowledge

- Bernoulli and dynamic pressure
- Boundary layers and separation
- Reynolds and Mach numbers
- Airfoil coefficients

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute lift from q, S and CL |
| 2 Intermediate | Induced drag, L/D, atmosphere, stall margin |
| 3 Advanced | Compressibility, high-lift devices, CFD and wind tunnel |
| 4 Expert | New configurations with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/aero.py    lift, induced drag, ISA atmosphere
tests/test_aero.py
```

Coefficient-based estimates. Real performance needs the drag polar, Reynolds and
Mach effects, and a tunnel or flight test; the tool gives the first numbers.

# 5. Engineering methodology

1. **Compute dynamic pressure** from density and speed.
2. **Lift** from `q S CL`; check the stall margin.
3. **Drag** from `CD0 + CL²/(πAR e)`; find the best L/D.
4. **Check density altitude**: the same CL at altitude needs more speed.
5. **Verify with a polar**, not a single point.

# 6. Practical implementation procedures

1. Lift:

   ```sh
   python3 tools/aero.py lift --rho 1.225 --v 50 --s 16 --cl 1.2
   # lift 29400.0 N  q 1531.3 Pa
   ```

2. Drag and L/D:

   ```sh
   python3 tools/aero.py drag --cd0 0.02 --cl 0.6 --ar 8 --e 0.8
   # CD ...  CDi ...  L/D ...
   ```

3. Atmosphere:

   ```sh
   python3 tools/aero.py isa --altitude 10000
   # T 223.3 K  p 26436 Pa  rho 0.4127 kg/m3
   ```

4. At 10 km the density is a third of sea level: the same lift needs ~1.7× the
   speed.
5. Check the stall margin; a CL near CLmax has no gust margin.
6. Record the polar and the conditions.

**Acceptance:** lift and drag computed, density altitude considered, stall margin
stated.

**Stop condition:** the required CL exceeds the available CLmax with margin — stop
and change the wing or the speed. **Rollback:** keep the previous configuration
until measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Performance better than flight test | ideal polar | use measured drag |
| Stall in gust | no margin | lower CL or add high lift |
| Induced drag ignored | low-speed design | include CDi, aspect ratio |
| Density altitude ignored | hot/high airfield | recompute at density |
| Compressibility drag | near critical Mach | sweep, thinner airfoil |
| L/D quoted at one CL | single point | report the polar |

# 8. Real-world examples

A 16 m² wing at 50 m/s and CL 1.2 at sea level lifts 29.4 kN — about 3 tonnes. The
dynamic pressure is 1.53 kPa; lift is that times area times coefficient.

At 10 km the density falls to 0.41 kg/m³, so the same CL and area need about 86 m/s
for the same lift. That is why high-altitude aircraft have large wings or high
cruise CL, and why takeoff and cruise are different design points.

# 9. Safety and reliability considerations

- Stall margin is a safety margin; gusts and icing consume it.
- Icing changes both CLmax and drag.
- Flutter is a structural-aeroelastic limit, not a performance one.
- Density altitude affects takeoff distance and climb.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a wing, the learner computes lift, drag and L/D at two altitudes.
- Wind-tunnel or flight data confirms the polar.

# 11. Sources and attribution

- Anderson, *Introduction to Flight* — lift, drag, atmosphere.
- Abbott & von Doenhoff, *Theory of Wing Sections* — airfoil data.
- `mech.fluid-mechanics` — the flow.
- `aero.flight-dynamics` — using the forces.

# 12. Competency requirements for progression

- **L1:** lift equation.
- **L2:** induced drag, L/D, atmosphere, stall.
- **L3:** compressibility and high lift.
- **L4:** new configurations with measured data.
