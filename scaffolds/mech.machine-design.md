---
subdomain: mech.machine-design
division: '10'
division_title: Mechanical Engineering
title: Machine Design
status: scaffold
prerequisites:
- mech.materials-mechanics
- mech.statics-dynamics
sources:
- name: Shigley's Mechanical Engineering Design
  kind: textbook
- name: 'Machine Design: An Integrated Approach (Norton)'
  kind: textbook
---

# Machine Design (`mech.machine-design`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Select bearings, shafts and fasteners for a load, and explain fits, tolerances and standard parts.
- **L2 Intermediate** — Design a gearbox, linkage or frame to a specification, check strength and deflection, and produce a drawing set.
- **L3 Advanced** — Design for fatigue, wear, vibration and manufacturability; run tolerance stack-ups and failure-mode analysis.
- **L4 Expert** — Create machine elements or design methodologies with measured reliability or efficiency gains.

## Prerequisites

- `mech.materials-mechanics`
- `mech.statics-dynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.machine-design]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Shigley's Mechanical Engineering Design (textbook)
- Machine Design: An Integrated Approach (Norton) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
