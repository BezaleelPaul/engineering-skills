---
subdomain: civ.structural-design
division: '14'
division_title: Civil Engineering
title: Structural Design
status: scaffold
prerequisites:
- civ.structural-analysis
- civ.construction-materials
sources:
- name: "ACI 318 \u2014 Building Code Requirements for Structural Concrete"
  kind: standard
- name: AISC Steel Construction Manual
  kind: standard
---

# Structural Design (`civ.structural-design`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Design a reinforced concrete beam or steel member for bending and shear to a code, and read a design chart.
- **L2 Intermediate** — Design a complete frame element set (slab, beam, column, foundation connection) and check serviceability.
- **L3 Advanced** — Design for seismic, wind and progressive collapse; optimise material use while meeting ductility requirements.
- **L4 Expert** — Develop design approaches or structural systems adopted in practice or standards.

## Prerequisites

- `civ.structural-analysis`
- `civ.construction-materials`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.structural-design]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- ACI 318 — Building Code Requirements for Structural Concrete (standard)
- AISC Steel Construction Manual (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
