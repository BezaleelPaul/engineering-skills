---
subdomain: el.emc
division: '07'
division_title: Electronics Engineering
title: EMC and Compliance
status: scaffold
prerequisites:
- el.signal-integrity
sources:
- name: "CISPR 32 / FCC Part 15 \u2014 emission limits"
  kind: standard
- name: EMC for Product Designers (Williams)
  kind: textbook
---

# EMC and Compliance (`el.emc`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain radiated/conducted emissions and immunity, and why shielding, filtering and layout affect compliance.
- **L2 Intermediate** — Pre-scan a design, identify an emission source, and apply filtering/shielding with measured improvement.
- **L3 Advanced** — Design to CISPR/FCC limits from the start, plan a compliance campaign, and fix marginal failures without over-design.
- **L4 Expert** — Develop EMC mitigation techniques or measurement methods accepted by certification bodies.

## Prerequisites

- `el.signal-integrity`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `07-electronics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [el.emc]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- CISPR 32 / FCC Part 15 — emission limits (standard)
- EMC for Product Designers (Williams) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
