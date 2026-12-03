---
subdomain: xd.human-factors
division: '17'
division_title: Cross-Disciplinary Engineering
title: Human Factors
status: scaffold
prerequisites:
- res.statistics
sources:
- name: The Design of Everyday Things (Norman)
  kind: textbook
- name: "ISO 9241 \u2014 Ergonomics of human-system interaction"
  kind: standard
---

# Human Factors (`xd.human-factors`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain perception, workload, error and the difference between a mistake and a slip.
- **L2 Intermediate** — Apply usability heuristics, run a task-based evaluation, and design an interface that prevents misuse.
- **L3 Advanced** — Design safety-critical human-machine interaction and validate with users under realistic load.
- **L4 Expert** — Develop human-factors methods or standards adopted in an industry.

## Prerequisites

- `res.statistics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `17-cross-disciplinary/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [xd.human-factors]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- The Design of Everyday Things (Norman) (textbook)
- ISO 9241 — Ergonomics of human-system interaction (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
