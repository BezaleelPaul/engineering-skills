---
subdomain: ind.supply-chain
division: '16'
division_title: Industrial Engineering
title: Supply Chain Management
status: scaffold
prerequisites:
- ind.operations-research
sources:
- name: Designing and Managing the Supply Chain (Simchi-Levi et al.)
  kind: textbook
- name: Supply Chain Management (Chopra, Meindl)
  kind: textbook
---

# Supply Chain Management (`ind.supply-chain`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain procurement, logistics, lead time and the bullwhip effect.
- **L2 Intermediate** — Design a sourcing and distribution plan, and evaluate supplier risk and total landed cost.
- **L3 Advanced** — Optimise a network for resilience and cost, model disruption scenarios, and set inventory policy across tiers.
- **L4 Expert** — Develop supply-chain strategies or models with measured resilience or cost outcomes.

## Prerequisites

- `ind.operations-research`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.supply-chain]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Designing and Managing the Supply Chain (Simchi-Levi et al.) (textbook)
- Supply Chain Management (Chopra, Meindl) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
