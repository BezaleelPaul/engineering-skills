---
subdomain: xd.sustainability
division: '17'
division_title: Cross-Disciplinary Engineering
title: Sustainability and Lifecycle
status: scaffold
prerequisites:
- xd.systems-thinking
sources:
- name: "ISO 14040/14044 \u2014 Life cycle assessment"
  kind: standard
- name: Cradle to Cradle (McDonough, Braungart)
  kind: textbook
---

# Sustainability and Lifecycle (`xd.sustainability`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain energy, emissions and material flows, and identify the dominant lifecycle impact of a product.
- **L2 Intermediate** — Estimate a carbon/energy footprint with a stated boundary, and compare two design options.
- **L3 Advanced** — Design for circularity, repairability and end-of-life, and quantify trade-offs against performance and cost.
- **L4 Expert** — Develop assessment methods or designs with verified impact reductions.

## Prerequisites

- `xd.systems-thinking`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `17-cross-disciplinary/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [xd.sustainability]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- ISO 14040/14044 — Life cycle assessment (standard)
- Cradle to Cradle (McDonough, Braungart) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
