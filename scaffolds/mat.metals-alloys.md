---
subdomain: mat.metals-alloys
division: '15'
division_title: Materials Engineering
title: Metals and Alloys
status: scaffold
prerequisites:
- mat.phase-thermodynamics
- mat.mechanical-behavior
sources:
- name: "ASM Metals Handbook \u2014 Properties and Selection"
  kind: reference
- name: Physical Metallurgy Principles (Reed-Hill, Abbaschian)
  kind: textbook
---

# Metals and Alloys (`mat.metals-alloys`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Identify common steels, aluminium and copper alloys and their typical properties and applications.
- **L2 Intermediate** — Select and heat-treat an alloy for a property target, and explain strengthening mechanisms.
- **L3 Advanced** — Design alloys or processing routes for strength, corrosion or high-temperature service, and qualify them.
- **L4 Expert** — Develop new alloys or processing methods adopted in production, with measured property gains.

## Prerequisites

- `mat.phase-thermodynamics`
- `mat.mechanical-behavior`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.metals-alloys]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- ASM Metals Handbook — Properties and Selection (reference)
- Physical Metallurgy Principles (Reed-Hill, Abbaschian) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
