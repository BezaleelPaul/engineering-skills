---
subdomain: mech.cad
division: '10'
division_title: Mechanical Engineering
title: CAD and Technical Drawing
status: scaffold
prerequisites:
- mech.statics-dynamics
sources:
- name: "ASME Y14.5 \u2014 Dimensioning and Tolerancing"
  kind: standard
- name: FreeCAD documentation
  kind: documentation
  url: https://wiki.freecad.org/
---

# CAD and Technical Drawing (`mech.cad`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Model a part and assembly with correct dimensions, and export a manufacturable drawing.
- **L2 Intermediate** — Produce parametric models, assemblies with mates, and drawings with GD&T that a shop can build from.
- **L3 Advanced** — Design complex assemblies with tolerance analysis, design-for-manufacture rules and configuration control.
- **L4 Expert** — Develop CAD methodologies or automation that measurably reduce design time and errors.

## Prerequisites

- `mech.statics-dynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.cad]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- ASME Y14.5 — Dimensioning and Tolerancing (standard)
- FreeCAD documentation (documentation) — https://wiki.freecad.org/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
