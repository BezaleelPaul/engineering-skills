---
subdomain: res.scientific-writing
division: '18'
division_title: Research Methodology
title: Scientific Writing and Publishing
status: scaffold
prerequisites:
- res.literature-review
sources:
- name: Writing Science (Schimel)
  kind: textbook
- name: "ICMJE Recommendations \u2014 authorship and reporting"
  kind: standard
  url: https://www.icmje.org/recommendations/
---

# Scientific Writing and Publishing (`res.scientific-writing`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Write an abstract, methods and results section that a reader can follow without the code.
- **L2 Intermediate** — Write a paper with a clear contribution, honest limitations and figures that carry the argument.
- **L3 Advanced** — Frame a contribution for the right venue, respond to reviewers substantively, and handle authorship and conflicts.
- **L4 Expert** — Author work that changes practice, and mentor others through publication.

## Prerequisites

- `res.literature-review`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `18-research-methodology/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [res.scientific-writing]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Writing Science (Schimel) (textbook)
- ICMJE Recommendations — authorship and reporting (standard) — https://www.icmje.org/recommendations/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
