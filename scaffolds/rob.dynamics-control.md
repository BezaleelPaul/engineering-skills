---
subdomain: rob.dynamics-control
division: '11'
division_title: Robotics Engineering
title: Dynamics and Control
status: scaffold
prerequisites:
- rob.kinematics
- ee.electric-machines
sources:
- name: Modern Control Engineering (Ogata)
  kind: textbook
- name: 'Robotics: Modelling, Planning and Control (Siciliano et al.)'
  kind: textbook
---

# Dynamics and Control (`rob.dynamics-control`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain PID control, error, stability and feedforward, and tune a controller on a simple plant.
- **L2 Intermediate** — Model a robot's dynamics, design state feedback or PID with anti-windup, and validate step/ramp response.
- **L3 Advanced** — Design model-predictive, adaptive or robust controllers, and analyse stability margins under real disturbances.
- **L4 Expert** — Develop control methods with proven stability and measured performance on physical robots.

## Prerequisites

- `rob.kinematics`
- `ee.electric-machines`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.dynamics-control]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Modern Control Engineering (Ogata) (textbook)
- Robotics: Modelling, Planning and Control (Siciliano et al.) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
