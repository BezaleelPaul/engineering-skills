---
subdomain: mat.ceramics
division: '15'
division_title: Materials Engineering
title: Ceramics and Glasses
status: scaffold
prerequisites:
- mat.phase-thermodynamics
sources:
- name: Introduction to Ceramics (Kingery, Bowen, Uhlmann)
  kind: textbook
- name: Ceramic Processing and Sintering (Rahaman)
  kind: textbook
---

# Ceramics and Glasses (`mat.ceramics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain ionic/covalent bonding in ceramics, brittle behaviour and the role of porosity.
- **L2 Intermediate** — Select a ceramic for thermal, dielectric or wear duty, and interpret strength statistics (Weibull).
- **L3 Advanced** — Design for flaw tolerance and thermal shock, and process ceramics with controlled microstructure.
- **L4 Expert** — Develop ceramic compositions or processing with measured reliability or performance gains.

## Prerequisites

- `mat.phase-thermodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.ceramics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Introduction to Ceramics (Kingery, Bowen, Uhlmann) (textbook)
- Ceramic Processing and Sintering (Rahaman) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
