---
subdomain: mat.semiconductor-materials
division: '15'
division_title: Materials Engineering
title: Semiconductor Materials
status: scaffold
prerequisites:
- mat.crystal-structure
sources:
- name: Semiconductor Material and Device Characterization (Schroder)
  kind: textbook
- name: Silicon VLSI Technology (Plummer, Deal, Griffin)
  kind: textbook
---

# Semiconductor Materials (`mat.semiconductor-materials`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain silicon crystal growth, doping, carrier concentration and why purity matters.
- **L2 Intermediate** — Relate wafer specification, epitaxy and defects to device yield, and interpret resistivity/Hall measurements.
- **L3 Advanced** — Analyse compound semiconductors, strain engineering and defect control for advanced devices.
- **L4 Expert** — Develop materials or processes that improve device performance or yield, with measured evidence.

## Prerequisites

- `mat.crystal-structure`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.semiconductor-materials]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Semiconductor Material and Device Characterization (Schroder) (textbook)
- Silicon VLSI Technology (Plummer, Deal, Griffin) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
