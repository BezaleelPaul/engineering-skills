---
subdomain: ind.quality-engineering
division: '16'
division_title: Industrial Engineering
title: Quality Engineering
status: scaffold
prerequisites:
- res.statistics
sources:
- name: Introduction to Statistical Quality Control (Montgomery)
  kind: textbook
- name: "ISO 9001:2015 \u2014 Quality management systems"
  kind: standard
---

# Quality Engineering (`ind.quality-engineering`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Use control charts and histograms, and distinguish common from special-cause variation.
- **L2 Intermediate** — Design a sampling plan, run MSA/gauge R&R, and close a corrective action with evidence.
- **L3 Advanced** — Apply DOE and six-sigma methods, design tolerances and reliability tests, and lead root-cause analysis.
- **L4 Expert** — Develop quality systems or statistical methods with measured defect reduction.

## Prerequisites

- `res.statistics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.quality-engineering]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Introduction to Statistical Quality Control (Montgomery) (textbook)
- ISO 9001:2015 — Quality management systems (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
