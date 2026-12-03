---
subdomain: aero.propulsion
division: '12'
division_title: Aerospace Engineering
title: Propulsion
status: scaffold
prerequisites:
- mech.thermodynamics
- aero.aerodynamics
sources:
- name: 'Elements of Propulsion: Gas Turbines and Rockets (Mattingly)'
  kind: textbook
- name: Rocket Propulsion Elements (Sutton, Biblarz)
  kind: textbook
---

# Propulsion (`aero.propulsion`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain thrust, specific impulse, bypass ratio and the Brayton cycle for jet and rocket engines.
- **L2 Intermediate** — Compute nozzle and cycle performance, select a propulsion type for a mission, and analyse thrust lapse with altitude.
- **L3 Advanced** — Design a propulsion cycle or test campaign, and analyse stability, cooling and structural limits.
- **L4 Expert** — Develop propulsion concepts or test methods with measured performance or reliability improvements.

## Prerequisites

- `mech.thermodynamics`
- `aero.aerodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.propulsion]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Elements of Propulsion: Gas Turbines and Rockets (Mattingly) (textbook)
- Rocket Propulsion Elements (Sutton, Biblarz) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
