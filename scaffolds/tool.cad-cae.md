---
subdomain: tool.cad-cae
division: '19'
division_title: Engineering Tools
title: CAD/CAE Practice
status: scaffold
prerequisites:
- mech.cad
sources:
- name: FreeCAD documentation
  kind: documentation
  url: https://wiki.freecad.org/
- name: CalculiX/PrePoMax documentation
  kind: documentation
  url: https://www.preponmax.com/
---

# CAD/CAE Practice (`tool.cad-cae`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Create a parametric part and drawing in a CAD tool, and export STEP/STL for downstream use.
- **L2 Intermediate** — Build assemblies and run a linear CAE study with realistic constraints, then check mesh convergence.
- **L3 Advanced** — Automate CAD/CAE workflows with scripts, manage configurations, and validate simulation against test.
- **L4 Expert** — Develop CAD/CAE automation or validation methods adopted by a team.

## Prerequisites

- `mech.cad`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `19-engineering-tools/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [tool.cad-cae]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- FreeCAD documentation (documentation) — https://wiki.freecad.org/
- CalculiX/PrePoMax documentation (documentation) — https://www.preponmax.com/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
