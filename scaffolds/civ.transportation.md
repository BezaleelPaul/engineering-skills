---
subdomain: civ.transportation
division: '14'
division_title: Civil Engineering
title: Transportation Engineering
status: scaffold
prerequisites:
- res.statistics
- civ.hydraulics
sources:
- name: Highway Capacity Manual (TRB)
  kind: standard
- name: Traffic Engineering (Roess, Prassas, McShane)
  kind: textbook
---

# Transportation Engineering (`civ.transportation`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain traffic flow, level of service and geometric design fundamentals for roads.
- **L2 Intermediate** — Design an intersection or corridor, analyse capacity with standard methods, and justify the chosen geometry.
- **L3 Advanced** — Model demand and network performance, evaluate safety and multimodal trade-offs, and plan for growth.
- **L4 Expert** — Develop transport models or policy evaluations with measured mobility or safety outcomes.

## Prerequisites

- `res.statistics`
- `civ.hydraulics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.transportation]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Highway Capacity Manual (TRB) (standard)
- Traffic Engineering (Roess, Prassas, McShane) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
