---
name: lab-safety
description: Plan and audit lab work before it starts - hazard identification, likelihood/severity scoring, controls, PPE, isolation and emergency readiness, with a runnable risk-assessment checker. Use when setting up a bench, supervising a student, or reviewing a procedure that uses energy, chemicals, lasers or machinery.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Lab safety is a written argument that the work is acceptable, with controls that
survive a bad day. This skill makes the assessment complete and checkable.

Taxonomy subdomain: `tool.lab-safety` (prerequisite `ee.electrical-safety`).

# 2. Prerequisite knowledge

- Hazard classes: electrical, chemical, thermal, mechanical, laser, biological
- Risk = likelihood × severity
- Hierarchy of controls
- Emergency response basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify hazards and use the required PPE |
| 2 Intermediate | Write a complete risk assessment; select controls; audit a setup |
| 3 Advanced | Design a safe lab layout and energy-isolation scheme; lead investigations |
| 4 Expert | Set institutional standards with audited compliance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/risk_assessment.py    completeness, controls and blocker audit of a JSON assessment
tests/test_risk_assessment.py
```

Checks that the assessment is complete and internally consistent. It cannot judge
whether the controls are adequate for the specific hazard — that needs the
responsible person.

# 5. Engineering methodology

1. **List hazards by energy type**, not by equipment name.
2. **Score likelihood and severity** honestly; optimism is the main failure.
3. **Apply the hierarchy**: eliminate, substitute, engineer, administer, PPE.
4. **Define isolation** for every stored-energy source.
5. **Write the emergency plan** before the first switch is thrown.
6. **Review with someone who will be in the room.**

# 6. Practical implementation procedures

1. Write the assessment JSON: activity, assessor, PPE, isolation, emergency,
   hazards with likelihood/severity/controls.
2. Audit it:

   ```sh
   python3 tools/risk_assessment.py audit assessment.json
   # 2 hazard(s), max score 8
   #   8  electric shock (L2xS4, 2 controls)
   #   6  capacitor discharge (L2xS3, 2 controls)
   ```

3. Fix missing fields, uncontrolled high risks and blockers (score > 12).
4. Walk the bench: isolation points, barriers, PPE location, first aid.
5. Brief everyone, including the stop-work trigger.
6. Re-audit after any change to the setup.

**Acceptance:** no errors, every score ≥ 8 controlled, max score ≤ 12, isolation
and emergency stated.

**Stop condition:** a residual score above 12 or an uncontrolled high risk — stop;
redesign the activity. **Rollback:** the assessment is versioned with the setup;
a change re-opens it.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Assessment done after the work | paperwork culture | assess before energising |
| All scores low | optimism | use worst credible case |
| PPE-only controls | habit | engineer the hazard out first |
| No stored-energy plan | only mains considered | capacitors, batteries, springs, pressure |
| Emergency plan absent | assumed | name who calls, where the kit is |
| No stop-work authority | hierarchy | anyone can stop the activity |

# 8. Real-world examples

A 48 V bench test:

```
8  electric shock (L2xS4, 2 controls)
6  capacitor discharge (L2xS3, 2 controls)
```

Both hazards are controlled. Raise the shock likelihood to 4 and the score
becomes 16 — a blocker until the activity is redesigned or better controlled.
That is the tool doing its job: it forces the conversation before the bench is
powered.

# 9. Safety and reliability considerations

- A completed form is not a safe lab; walk the setup.
- Chemical, laser and pressure hazards need specialist assessments beyond this
  template.
- Emergency equipment must be accessible, tested and known.
- Report near misses; they are the cheapest safety data.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a procedure, the learner produces an assessment that audits clean and
  walk the bench to confirm the controls exist.
- A reviewer can check each control on site, not just on paper.

# 11. Sources and attribution

- OSHA Laboratory Standard (29 CFR 1910.1450) — the assessment requirement.
- IEC 61010-1 — safety requirements for electrical test equipment.
- Institutional lab safety guidance — hierarchy of controls and review.

# 12. Competency requirements for progression

- **L1:** identify hazards and use PPE.
- **L2:** complete assessment, controls and audit.
- **L3:** lab design and incident investigation.
- **L4:** institutional standards with audited compliance.
