---
subdomain: ind.production-planning
division: '16'
division_title: Industrial Engineering
title: Production Planning and Inventory
status: scaffold
prerequisites:
- ind.operations-research
sources:
- name: Factory Physics (Hopp, Spearman)
  kind: textbook
- name: APICS/ASCM CPIM body of knowledge
  kind: standard
---

# Production Planning and Inventory (`ind.production-planning`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Compute demand forecasts, safety stock and reorder points for a single item.
- **L2 Intermediate** — Build an aggregate plan and MRP run, and balance inventory cost against service level.
- **L3 Advanced** — Design multi-echelon inventory and capacity plans under uncertainty, and evaluate trade-offs with simulation.
- **L4 Expert** — Develop planning policies with measured service/cost improvement in a real operation.

## Prerequisites

- `ind.operations-research`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.production-planning]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Factory Physics (Hopp, Spearman) (textbook)
- APICS/ASCM CPIM body of knowledge (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
