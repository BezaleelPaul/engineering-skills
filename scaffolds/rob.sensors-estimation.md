---
subdomain: rob.sensors-estimation
division: '11'
division_title: Robotics Engineering
title: Sensors and State Estimation
status: scaffold
prerequisites:
- res.statistics
- ee.measurement
sources:
- name: Probabilistic Robotics (Thrun, Burgard, Fox)
  kind: textbook
- name: State Estimation for Robotics (Barfoot)
  kind: textbook
---

# Sensors and State Estimation (`rob.sensors-estimation`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain encoders, IMUs, cameras and range sensors, and convert raw readings into calibrated units.
- **L2 Intermediate** — Implement a Kalman filter for a linear system, calibrate sensors, and characterise noise and drift.
- **L3 Advanced** — Design EKF/UKF or factor-graph estimators, handle outliers and latency, and validate against ground truth.
- **L4 Expert** — Develop estimation methods or sensor fusion architectures with measured accuracy/robustness gains.

## Prerequisites

- `res.statistics`
- `ee.measurement`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.sensors-estimation]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Probabilistic Robotics (Thrun, Burgard, Fox) (textbook)
- State Estimation for Robotics (Barfoot) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
