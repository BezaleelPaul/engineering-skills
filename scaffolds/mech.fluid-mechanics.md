---
subdomain: mech.fluid-mechanics
division: '10'
division_title: Mechanical Engineering
title: Fluid Mechanics
status: scaffold
prerequisites:
- mech.thermodynamics
- mech.statics-dynamics
sources:
- name: Fluid Mechanics (White)
  kind: textbook
- name: Boundary Layer Theory (Schlichting)
  kind: textbook
---

# Fluid Mechanics (`mech.fluid-mechanics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Apply continuity and Bernoulli, compute Reynolds number, and distinguish laminar from turbulent flow.
- **L2 Intermediate** — Design pipe networks and pumps, estimate losses, and measure flow rate and pressure drop.
- **L3 Advanced** — Analyse boundary layers, compressible flow and CFD results critically; validate against experiment.
- **L4 Expert** — Develop flow models, devices or measurement techniques with peer-reviewed validation.

## Prerequisites

- `mech.thermodynamics`
- `mech.statics-dynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.fluid-mechanics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fluid Mechanics (White) (textbook)
- Boundary Layer Theory (Schlichting) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
