---
subdomain: aero.gnc
division: '12'
division_title: Aerospace Engineering
title: Guidance, Navigation and Control
status: scaffold
prerequisites:
- aero.flight-dynamics
- rob.sensors-estimation
sources:
- name: 'Small Unmanned Aircraft: Theory and Practice (Beard, McLain)'
  kind: textbook
- name: Optimal State Estimation (Simon)
  kind: textbook
---

# Guidance, Navigation and Control (`aero.gnc`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain the guidance/navigation/control split, and implement a PID attitude controller in simulation.
- **L2 Intermediate** — Design a navigation solution from IMU/GPS, tune attitude and path-following controllers, and verify in Monte Carlo.
- **L3 Advanced** — Design guidance laws and fault-tolerant navigation, analyse robustness to sensor failure and wind, and validate with hardware-in-the-loop.
- **L4 Expert** — Develop GNC architectures or algorithms demonstrated in flight or high-fidelity test.

## Prerequisites

- `aero.flight-dynamics`
- `rob.sensors-estimation`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.gnc]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Small Unmanned Aircraft: Theory and Practice (Beard, McLain) (textbook)
- Optimal State Estimation (Simon) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
