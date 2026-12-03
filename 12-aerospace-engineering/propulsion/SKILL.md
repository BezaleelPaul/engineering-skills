---
name: propulsion
description: Size a propulsion system from momentum and cycle - thrust from mass flow, specific fuel consumption, ideal Brayton efficiency, bypass and rocket delta-v, with a runnable calculator. Use when comparing engines, when thrust and efficiency are being confused, or when a cycle efficiency is quoted without its pressure ratio.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Propulsion converts energy into thrust. This skill computes thrust from the
momentum change, the fuel cost of that thrust, and the thermodynamic ceiling of the
cycle producing it.

Taxonomy subdomain: `aero.propulsion` (prerequisites `mech.thermodynamics`,
`aero.aerodynamics`).

# 2. Prerequisite knowledge

- Momentum and mass flow
- Brayton cycle and pressure ratio
- Specific fuel consumption
- Rocket equation and delta-v

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute thrust from mass flow and velocity change |
| 2 Intermediate | TSFC, Brayton efficiency, compare engine cycles |
| 3 Advanced | Component matching, off-design, rocket staging |
| 4 Expert | New propulsion concepts with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/propulsion.py    thrust, TSFC, ideal Brayton efficiency
tests/test_propulsion.py
```

Ideal relations. Real engines have component efficiencies, pressure losses and
cooling; the tool gives the ceiling and the trade between thrust and fuel.

# 5. Engineering methodology

1. **Thrust from momentum**: `F = ṁ (Ve − V0)`.
2. **Fuel cost**: TSFC = fuel flow / thrust.
3. **Cycle ceiling**: ideal Brayton from the pressure ratio.
4. **Compare at the same mission**, not the same static thrust.
5. **Rockets**: use the delta-v form of the same momentum argument.

# 6. Practical implementation procedures

1. Thrust:

   ```sh
   python3 tools/propulsion.py thrust --mdot 50 --ve 600 --v0 250
   # thrust 17500 N  eta_p ...
   ```

2. Brayton ceiling:

   ```sh
   python3 tools/propulsion.py brayton --pressure-ratio 20
   # ideal efficiency 57.51%
   ```

3. TSFC:

   ```sh
   python3 tools/propulsion.py tsfc --thrust 20000 --fuel-flow 0.5
   # TSFC 25.0 g/(kN s)
   ```

4. Higher bypass improves propulsive efficiency at low speed; higher pressure ratio
   improves thermal efficiency.
5. Check the mission: takeoff thrust, cruise TSFC, and the matching.
6. Record the cycle, the assumptions and the measured data.

**Acceptance:** thrust and TSFC computed, cycle ceiling stated, mission comparison
made.

**Stop condition:** the required thrust needs a cycle whose efficiency or
temperature exceeds material limits — stop and change the architecture.
**Rollback:** keep the previous engine model until tested.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Thrust compared without fuel | TSFC ignored | compare both |
| Static thrust used for cruise | different condition | use the mission point |
| Cycle efficiency > Carnot | wrong temperatures | check the reservoirs |
| Bypass ignored | propulsive efficiency | model the fan stream |
| Rocket delta-v from thrust alone | mass changes | rocket equation |
| Off-design assumed | only design point | component maps |

# 8. Real-world examples

`ṁ = 50 kg/s`, `Ve = 600 m/s`, `V0 = 250 m/s` gives 17.5 kN. The propulsive
efficiency is `2V0/(Ve+V0) ≈ 59%`: most of the jet energy leaves with the exhaust.

A pressure ratio of 20 at `γ = 1.4` gives an ideal Brayton efficiency of 57.5%. The
real engine is lower; the gap is component efficiency and losses, and it is where the
engineering lives.

# 9. Safety and reliability considerations

- Containment of high-energy rotors is a certification requirement.
- Fuel systems need isolation and fire protection.
- Icing and foreign-object damage are design cases.
- Rocket propulsion adds handling, storage and range-safety hazards.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a mission, the learner compares engines on thrust and TSFC.
- A test cell or flight test confirms the model.

# 11. Sources and attribution

- Mattingly, *Elements of Propulsion* — cycle analysis.
- Sutton & Biblarz, *Rocket Propulsion Elements*.
- `mech.thermodynamics` — the cycle.
- `aero.aerodynamics` — the flow.

# 12. Competency requirements for progression

- **L1:** momentum thrust.
- **L2:** TSFC and Brayton efficiency.
- **L3:** component matching and staging.
- **L4:** new concepts with measured performance.
