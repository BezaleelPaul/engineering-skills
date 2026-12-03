---
subdomain: rob.kinematics
division: '11'
division_title: Robotics Engineering
title: Kinematics
status: scaffold
prerequisites:
- mech.statics-dynamics
- ai.math-foundations
sources:
- name: 'Introduction to Robotics: Mechanics and Control (Craig)'
  kind: textbook
- name: Modern Robotics (Lynch, Park)
  kind: open-textbook
  url: http://modernrobotics.org/
---

# Kinematics (`rob.kinematics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Describe position, orientation and frames; perform 2D/3D transforms and compute forward kinematics for a simple arm.
- **L2 Intermediate** — Derive DH parameters, solve inverse kinematics, and handle singularities and joint limits.
- **L3 Advanced** — Analyse workspace, redundancy and calibration; implement numerical IK for a real manipulator.
- **L4 Expert** — Develop kinematic formulations or calibration methods with measured accuracy improvements.

## Prerequisites

- `mech.statics-dynamics`
- `ai.math-foundations`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.kinematics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Introduction to Robotics: Mechanics and Control (Craig) (textbook)
- Modern Robotics (Lynch, Park) (open-textbook) — http://modernrobotics.org/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
