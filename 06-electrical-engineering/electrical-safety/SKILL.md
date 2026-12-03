---
name: electrical-safety
description: Identify and control electrical hazards before work starts - shock current thresholds, fault current, isolation and lock-out/tag-out, approach boundaries and PPE, with a runnable estimate. Use when planning work near energised equipment, writing a safe procedure, or training on why low voltage is not automatically safe.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Electrical safety is about energy, not voltage labels. This skill makes the hazard
explicit and the controls auditable. It is educational: a real assessment needs
NFPA 70E/IEEE 1584 procedures, measured fault levels and a qualified person.

Taxonomy subdomain: `ee.electrical-safety` (prerequisites
`ee.circuit-fundamentals`, `ee.power-electronics`).

# 2. Prerequisite knowledge

- Voltage, current, resistance and power
- AC vs DC effects on the body
- Protective devices and earthing
- Arc flash as a distinct hazard from shock

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify shock, arc and thermal hazards; explain isolation |
| 2 Intermediate | Apply LOTO, select PPE, write a safe procedure, estimate fault energy |
| 3 Advanced | Perform arc-flash and coordination studies; audit a facility |
| 4 Expert | Contribute to standards or forensic methods with evidence |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/shock.py    body-current estimate, fault current
tests/test_shock.py
```

**Not a compliance tool.** It uses approximate 60 Hz thresholds. Arc-flash
incident energy requires IEEE 1584/NFPA 70E with real system data.

# 5. Engineering methodology

1. **De-energise first**; live work is the exception, not the plan.
2. **Isolate and verify**: LOTO, test for dead, prove the tester.
3. **Assume capacitors are charged**; discharge and verify.
4. **Bound the energy**: fault current and clearing time define arc-flash risk.
5. **PPE matches the hazard**, not the habit.
6. **Emergency plan before work**: who calls, who isolates, where the AED is.

# 6. Practical implementation procedures

1. Write the task and the energy sources.
2. Isolate, lock, tag, and verify dead with a proven tester.
3. Estimate body current for any residual exposure:

   ```sh
   python3 tools/shock.py current --voltage 120 --resistance 1000
   # 120.00 mA through the body
   # severe: defibrillation required
   ```

4. Estimate fault current from the source impedance:

   ```sh
   python3 tools/shock.py fault --voltage 230 --impedance 0.5
   # fault current 460.0 A
   ```

5. Select PPE and boundaries per NFPA 70E tables for the actual voltage and
   equipment class.
6. Brief the team and confirm the emergency plan.

**Acceptance:** de-energised and verified, LOTO applied, PPE and boundaries per
standard, emergency plan stated.

**Stop condition:** the work cannot be de-energised and no justified live-work
permit exists — stop. **Rollback:** re-energise only after the area is clear and
the procedure is closed out.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "It's only 48 V" | ignoring energy and body resistance | estimate current; wet skin is far lower resistance |
| Capacitor shock after power off | stored energy | discharge, verify, wait |
| Wrong PPE | habit, not hazard | match to NFPA 70E category |
| No verify-dead step | assumed isolation | test with a proven meter |
| Arc flash ignored | focused on shock only | fault current and clearing time |
| Lone working | no rescue path | second person or monitored alone-work |

# 8. Real-world examples

120 V across a 1 kΩ hand-to-hand path gives ~120 mA — above the fibrillation
threshold. The same 120 V through dry, intact skin can be far less; the point is
that "low voltage" does not bound the hazard.

A 230 V system with 0.5 Ω loop impedance has ~460 A available. The protective
device must clear the fault quickly, and the arc-flash energy depends on that
clearing time — not on the nominal voltage alone.

# 9. Safety and reliability considerations

- This skill cannot certify safety. Use qualified persons and current standards.
- DC and high-frequency sources have different thresholds from 60 Hz.
- Arc flash can occur without contact; treat approach boundaries seriously.
- Report near misses; they are free evidence.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a task, the learner writes an isolation, PPE and emergency plan and
  identifies the dominant hazard.
- A reviewer can check every control against the standard.

# 11. Sources and attribution

- NFPA 70E — electrical safety in the workplace.
- IEEE 1584 — arc-flash hazard calculation.
- IEC 60479 — effects of current on human beings.

# 12. Competency requirements for progression

- **L1:** identify hazards and isolation.
- **L2:** LOTO, PPE, boundaries, safe procedure.
- **L3:** arc-flash and coordination studies.
- **L4:** standards or forensic contributions.
