---
name: flight-dynamics
description: Predict how an aircraft moves - forces in climb and turn, load factor and stall speed, stability and the flight envelope, with a runnable calculator. Use when sizing power for a climb, checking a turn radius, or explaining why a bank increases stall speed.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Flight dynamics connects forces to motion. This skill computes climb performance,
turn radius and load factor, and names the limits that bound the envelope.

Taxonomy subdomain: `aero.flight-dynamics` (prerequisites `aero.aerodynamics`,
`rob.dynamics-control`).

# 2. Prerequisite knowledge

- Lift, drag, thrust and weight
- Newtonian mechanics
- Stability and control
- Load factor and stall

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Balance forces in level flight and climb |
| 2 Intermediate | Climb rate, turn performance, load factor, stall speed |
| 3 Advanced | Stability derivatives, envelope expansion, handling qualities |
| 4 Expert | New configurations with measured flight data |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/flight.py    climb rate, turn radius and load factor
tests/test_flight.py
```

Point-mass performance. Real flight dynamics needs stability derivatives and a
6-DOF model; the tool gives the performance and the load-factor intuition.

# 5. Engineering methodology

1. **Draw the force balance** for the flight condition.
2. **Climb**: excess thrust times speed over weight.
3. **Turn**: load factor from bank; radius from speed and load factor.
4. **Stall**: `Vs = √(2W/(ρ S CLmax))`, increasing with load factor.
5. **Check the envelope**: speed, altitude, load factor and buffet limits.

# 6. Practical implementation procedures

1. Climb:

   ```sh
   python3 tools/flight.py climb --thrust 20000 --drag 15000 --v 100 --weight 50000
   # ROC 10.00 m/s  excess power 500000 W
   ```

2. Turn:

   ```sh
   python3 tools/flight.py turn --v 100 --bank 60
   # load factor 2.000  radius 588.7 m
   ```

3. A 60° bank doubles the load factor and raises stall speed by `√2`.
4. Check structural limit and thrust available at the turn condition.
5. Record the condition, mass and configuration.

**Acceptance:** force balance, climb and turn computed, load factor and stall
considered.

**Stop condition:** the required load factor exceeds the structural or thrust limit
— stop and change the manoeuvre. **Rollback:** keep the previous envelope until
flight-tested.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Turn radius optimistic | load factor ignored | use n in the radius |
| Stall in turn | Vs rises with √n | margin for bank |
| Climb rate too high | thrust at static, not climb | use net thrust |
| Envelope exceeded | speed/altitude limits | check the diagram |
| Handling poor near limits | stability derivatives | control law and margin |

# 8. Real-world examples

A 50 kN aircraft with 20 kN thrust and 15 kN drag at 100 m/s climbs at 10 m/s: the
excess power is 500 kW, divided by weight.

At 60° bank the load factor is 2 and the turn radius is 589 m at 100 m/s. The same
bank doubles the lift required, so stall speed rises by 41% — the reason steep turns
near the stall are dangerous.

# 9. Safety and reliability considerations

- Load-factor limits are structural; exceeding them is cumulative damage.
- Stall margin shrinks in turns, gusts and icing.
- Envelope expansion needs flight test, not simulation alone.
- Control authority must cover the worst case, including failure modes.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a condition, the learner computes climb, turn and stall speed.
- Flight test confirms the performance and the envelope.

# 11. Sources and attribution

- Anderson, *Introduction to Flight* — performance.
- Etkin & Reid, *Dynamics of Flight* — stability and control.
- `aero.aerodynamics` — the forces.
- `rob.dynamics-control` — control theory.

# 12. Competency requirements for progression

- **L1:** force balance.
- **L2:** climb, turn, load factor, stall.
- **L3:** stability and envelope.
- **L4:** new configurations with flight data.
