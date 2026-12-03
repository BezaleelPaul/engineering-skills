---
subdomain: mech.fea
division: '10'
division_title: Mechanical Engineering
title: Finite Element Analysis
status: scaffold
prerequisites:
- mech.materials-mechanics
- mech.statics-dynamics
sources:
- name: A First Course in Finite Elements (Fish, Belytschko)
  kind: textbook
- name: NASTRAN/CalculiX user documentation
  kind: documentation
  url: https://www.dhondt.de/ccx_d02.pdf
---

# Finite Element Analysis (`mech.fea`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain discretisation, elements, boundary conditions and mesh convergence at a conceptual level.
- **L2 Intermediate** — Build a linear static model, apply realistic loads and constraints, check convergence, and validate against a hand calculation.
- **L3 Advanced** — Run nonlinear, modal or transient analyses, judge model error, and correlate simulation with physical test.
- **L4 Expert** — Develop FE methods or material models adopted beyond a single project, with validation evidence.

## Prerequisites

- `mech.materials-mechanics`
- `mech.statics-dynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.fea]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- A First Course in Finite Elements (Fish, Belytschko) (textbook)
- NASTRAN/CalculiX user documentation (documentation) — https://www.dhondt.de/ccx_d02.pdf

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
