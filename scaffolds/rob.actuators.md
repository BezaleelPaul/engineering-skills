---
subdomain: rob.actuators
division: '11'
division_title: Robotics Engineering
title: Actuators and Drives
status: scaffold
prerequisites:
- ee.electric-machines
- mech.machine-design
sources:
- name: Electric Motors and Drives (Hughes, Drury)
  kind: textbook
- name: "Handbook of Modern Sensors (Fraden) \u2014 actuation context"
  kind: textbook
---

# Actuators and Drives (`rob.actuators`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain how DC motors, steppers and servos produce motion, and read torque/speed/current ratings.
- **L2 Intermediate** — Select a motor, gearbox and driver for a load, implement current/torque control, and measure thermal rise.
- **L3 Advanced** — Design actuation for backdrivability, efficiency and safety; model transmission compliance and friction.
- **L4 Expert** — Develop actuator or drive designs with measured torque-density or efficiency improvements.

## Prerequisites

- `ee.electric-machines`
- `mech.machine-design`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.actuators]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Electric Motors and Drives (Hughes, Drury) (textbook)
- Handbook of Modern Sensors (Fraden) — actuation context (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
