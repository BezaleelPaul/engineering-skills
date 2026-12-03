---
subdomain: aero.flight-dynamics
division: '12'
division_title: Aerospace Engineering
title: Flight Dynamics
status: scaffold
prerequisites:
- aero.aerodynamics
- rob.dynamics-control
sources:
- name: Flight Stability and Automatic Control (Nelson)
  kind: textbook
- name: 'Dynamics of Flight: Stability and Control (Etkin, Reid)'
  kind: textbook
---

# Flight Dynamics (`aero.flight-dynamics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain the six degrees of freedom, stability axes, and the effect of control surfaces on motion.
- **L2 Intermediate** — Linearise the equations of motion, compute modes (phugoid, short-period, Dutch roll), and simulate a flight condition.
- **L3 Advanced** — Analyse stability across the envelope, handle nonlinear and flexible dynamics, and design handling-quality criteria.
- **L4 Expert** — Develop flight-dynamics models or control concepts validated in flight test.

## Prerequisites

- `aero.aerodynamics`
- `rob.dynamics-control`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.flight-dynamics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Flight Stability and Automatic Control (Nelson) (textbook)
- Dynamics of Flight: Stability and Control (Etkin, Reid) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
