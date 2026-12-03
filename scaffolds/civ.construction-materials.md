---
subdomain: civ.construction-materials
division: '14'
division_title: Civil Engineering
title: Construction Materials
status: scaffold
prerequisites:
- mech.materials-mechanics
sources:
- name: 'Concrete: Microstructure, Properties, and Materials (Mehta, Monteiro)'
  kind: textbook
- name: "ASTM C31/C39 \u2014 concrete sampling and strength testing"
  kind: standard
---

# Construction Materials (`civ.construction-materials`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain concrete mix design, aggregate grading, cement hydration and basic steel properties.
- **L2 Intermediate** — Design a concrete mix for strength and durability, interpret test results, and specify quality control.
- **L3 Advanced** — Select materials for aggressive environments, analyse failure and durability, and design for a target service life.
- **L4 Expert** — Develop material specifications or testing methods that improve durability or sustainability.

## Prerequisites

- `mech.materials-mechanics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.construction-materials]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Concrete: Microstructure, Properties, and Materials (Mehta, Monteiro) (textbook)
- ASTM C31/C39 — concrete sampling and strength testing (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
