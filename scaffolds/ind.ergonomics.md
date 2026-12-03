---
subdomain: ind.ergonomics
division: '16'
division_title: Industrial Engineering
title: Ergonomics and Human Factors
status: scaffold
prerequisites:
- xd.human-factors
sources:
- name: Human Factors in Engineering and Design (Sanders, McCormick)
  kind: textbook
- name: "ISO 9241 \u2014 Ergonomics of human-system interaction"
  kind: standard
---

# Ergonomics and Human Factors (`ind.ergonomics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain anthropometry, posture, repetition and cognitive load, and identify an obvious ergonomic risk.
- **L2 Intermediate** — Conduct a task analysis and risk assessment (RULA/REBA), and redesign a workstation to reduce strain.
- **L3 Advanced** — Design human-machine interfaces and shift systems for safety and performance, validated with users.
- **L4 Expert** — Develop human-factors methods or standards adopted in an industry.

## Prerequisites

- `xd.human-factors`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.ergonomics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Human Factors in Engineering and Design (Sanders, McCormick) (textbook)
- ISO 9241 — Ergonomics of human-system interaction (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
