---
subdomain: chem.process-safety
division: '13'
division_title: Chemical Engineering
title: Process Safety
status: scaffold
prerequisites:
- chem.mass-energy-balances
- ee.electrical-safety
sources:
- name: 'Chemical Process Safety: Fundamentals with Applications (Crowl, Louvar)'
  kind: textbook
- name: "IEC 61511 \u2014 Functional safety: safety instrumented systems"
  kind: standard
---

# Process Safety (`chem.process-safety`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Identify flammability, toxicity, reactivity and pressure hazards, and explain relief and isolation.
- **L2 Intermediate** — Run a HAZOP on a simple process, size a relief device, and read an MSDS/SDS critically.
- **L3 Advanced** — Lead layer-of-protection analysis, model consequence and frequency, and design inherently safer processes.
- **L4 Expert** — Develop safety methods or incident-analysis techniques accepted by regulators or industry.

## Prerequisites

- `chem.mass-energy-balances`
- `ee.electrical-safety`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.process-safety]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Chemical Process Safety: Fundamentals with Applications (Crowl, Louvar) (textbook)
- IEC 61511 — Functional safety: safety instrumented systems (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
