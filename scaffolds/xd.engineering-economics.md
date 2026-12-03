---
subdomain: xd.engineering-economics
division: '17'
division_title: Cross-Disciplinary Engineering
title: Engineering Economics
status: scaffold
prerequisites:
- res.statistics
sources:
- name: Engineering Economic Analysis (Newnan, Eschenbach, Lavelle)
  kind: textbook
- name: Brealey, Myers, Allen, Principles of Corporate Finance
  kind: textbook
---

# Engineering Economics (`xd.engineering-economics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Compute present value, payback and simple ROI for an engineering option.
- **L2 Intermediate** — Compare alternatives with NPV/IRR and lifecycle cost, including maintenance and risk.
- **L3 Advanced** — Model uncertainty and capital structure, and make a defensible build/buy/defer recommendation.
- **L4 Expert** — Develop valuation or portfolio methods with measured decision quality improvement.

## Prerequisites

- `res.statistics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `17-cross-disciplinary/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [xd.engineering-economics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Engineering Economic Analysis (Newnan, Eschenbach, Lavelle) (textbook)
- Brealey, Myers, Allen, Principles of Corporate Finance (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
