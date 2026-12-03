---
subdomain: aero.aerodynamics
division: '12'
division_title: Aerospace Engineering
title: Aerodynamics
status: scaffold
prerequisites:
- mech.fluid-mechanics
sources:
- name: Fundamentals of Aerodynamics (Anderson)
  kind: textbook
- name: Abbott & von Doenhoff, Theory of Wing Sections
  kind: textbook
---

# Aerodynamics (`aero.aerodynamics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain lift, drag, boundary layers and the standard atmosphere, and compute lift from a lift coefficient.
- **L2 Intermediate** — Analyse airfoils and finite wings, estimate drag polars, and validate with wind-tunnel or CFD data.
- **L3 Advanced** — Design for transonic/supersonic regimes, analyse stability derivatives, and judge CFD fidelity against test.
- **L4 Expert** — Develop aerodynamic methods or configurations with measured performance gains and validated prediction.

## Prerequisites

- `mech.fluid-mechanics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.aerodynamics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fundamentals of Aerodynamics (Anderson) (textbook)
- Abbott & von Doenhoff, Theory of Wing Sections (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
