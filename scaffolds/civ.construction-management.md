---
subdomain: civ.construction-management
division: '14'
division_title: Civil Engineering
title: Construction Management
status: scaffold
prerequisites:
- xd.engineering-economics
sources:
- name: Construction Project Management (Gould, Joyce)
  kind: textbook
- name: PMI PMBOK Guide
  kind: standard
---

# Construction Management (`civ.construction-management`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Read a drawing set, produce a bill of quantities, and build a simple schedule with dependencies.
- **L2 Intermediate** — Plan a project with critical-path scheduling, cost control and safety planning, and manage procurement.
- **L3 Advanced** — Manage risk, claims and multi-contractor coordination, and optimise cost/time/quality under constraints.
- **L4 Expert** — Develop delivery methods or management systems with measured schedule and cost improvements.

## Prerequisites

- `xd.engineering-economics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.construction-management]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Construction Project Management (Gould, Joyce) (textbook)
- PMI PMBOK Guide (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
