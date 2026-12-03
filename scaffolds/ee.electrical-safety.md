---
subdomain: ee.electrical-safety
division: '06'
division_title: Electrical Engineering
title: Electrical Safety
status: scaffold
prerequisites:
- ee.circuit-fundamentals
- ee.power-electronics
sources:
- name: "NFPA 70E \u2014 Standard for Electrical Safety in the Workplace"
  kind: standard
- name: "IEEE 1584 \u2014 Guide for Performing Arc-Flash Hazard Calculations"
  kind: standard
---

# Electrical Safety (`ee.electrical-safety`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Identify shock, arc-flash and thermal hazards, and explain earthing, fuses, isolation and lock-out/tag-out.
- **L2 Intermediate** — Work safely on low-voltage systems, select protective devices, and follow a documented energised-work procedure.
- **L3 Advanced** — Perform arc-flash and fault-current analysis, design protective coordination, and audit a facility against a standard.
- **L4 Expert** — Contribute to safety standards or forensic methods, and demonstrate reduced incident risk with evidence.

## Prerequisites

- `ee.circuit-fundamentals`
- `ee.power-electronics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `06-electrical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ee.electrical-safety]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- NFPA 70E — Standard for Electrical Safety in the Workplace (standard)
- IEEE 1584 — Guide for Performing Arc-Flash Hazard Calculations (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
