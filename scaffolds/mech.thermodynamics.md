---
subdomain: mech.thermodynamics
division: '10'
division_title: Mechanical Engineering
title: Thermodynamics and Heat Transfer
status: scaffold
prerequisites:
- xd.applied-physics
sources:
- name: Fundamentals of Engineering Thermodynamics (Moran, Shapiro)
  kind: textbook
- name: Fundamentals of Heat and Mass Transfer (Incropera et al.)
  kind: textbook
---

# Thermodynamics and Heat Transfer (`mech.thermodynamics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Apply the first law to closed and open systems, and compute conduction, convection and radiation heat rates.
- **L2 Intermediate** — Analyse cycles (Rankine, Brayton, refrigeration), size heat exchangers, and compute thermal resistance networks.
- **L3 Advanced** — Model transient and coupled heat transfer, evaluate exergy and efficiency limits, and design for thermal management.
- **L4 Expert** — Develop thermodynamic models or heat-transfer techniques with measured performance improvements.

## Prerequisites

- `xd.applied-physics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.thermodynamics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fundamentals of Engineering Thermodynamics (Moran, Shapiro) (textbook)
- Fundamentals of Heat and Mass Transfer (Incropera et al.) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
