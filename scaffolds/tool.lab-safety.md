---
subdomain: tool.lab-safety
division: '19'
division_title: Engineering Tools
title: Laboratory and Workshop Safety
status: scaffold
prerequisites:
- ee.electrical-safety
sources:
- name: OSHA Laboratory Standard (29 CFR 1910.1450)
  kind: regulation
- name: "IEC 61010-1 \u2014 Safety requirements for electrical equipment"
  kind: standard
---

# Laboratory and Workshop Safety (`tool.lab-safety`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Identify electrical, chemical, mechanical and laser hazards, and use PPE and an emergency stop correctly.
- **L2 Intermediate** — Write and follow a risk assessment and safe operating procedure for a real setup.
- **L3 Advanced** — Design a safe lab layout and energy-isolation scheme, and lead incident investigation.
- **L4 Expert** — Set safety standards or training programs with audited compliance.

## Prerequisites

- `ee.electrical-safety`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `19-engineering-tools/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [tool.lab-safety]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- OSHA Laboratory Standard (29 CFR 1910.1450) (regulation)
- IEC 61010-1 — Safety requirements for electrical equipment (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
