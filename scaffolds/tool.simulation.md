---
subdomain: tool.simulation
division: '19'
division_title: Engineering Tools
title: Simulation Practice
status: scaffold
prerequisites:
- res.statistics
sources:
- name: Verification and Validation in Computational Science (Roache)
  kind: textbook
- name: "ASME V&V 10/20 \u2014 verification and validation standards"
  kind: standard
---

# Simulation Practice (`tool.simulation`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Run a simulation with stated inputs and boundary conditions, and recognise that output is a model, not truth.
- **L2 Intermediate** — Validate a model against an analytical case or experiment, and report convergence and uncertainty.
- **L3 Advanced** — Design a simulation campaign, automate parameter sweeps, and quantify model-form and numerical error.
- **L4 Expert** — Develop simulation methodology or verification standards adopted in a domain.

## Prerequisites

- `res.statistics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `19-engineering-tools/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [tool.simulation]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Verification and Validation in Computational Science (Roache) (textbook)
- ASME V&V 10/20 — verification and validation standards (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
