---
subdomain: aero.certification
division: '12'
division_title: Aerospace Engineering
title: Certification and Airworthiness
status: scaffold
prerequisites:
- aero.avionics
sources:
- name: FAA 14 CFR Part 23/25 and EASA CS-23/CS-25
  kind: regulation
- name: "SAE ARP4754A \u2014 Development of civil aircraft and systems"
  kind: standard
---

# Certification and Airworthiness (`aero.certification`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain type certification, continued airworthiness and the role of FAA/EASA/ICAO.
- **L2 Intermediate** — Map a design to applicable airworthiness requirements and build a compliance matrix.
- **L3 Advanced** — Plan certification activities, manage means of compliance, and close findings with defensible evidence.
- **L4 Expert** — Lead certification of a novel configuration or contribute to new airworthiness standards.

## Prerequisites

- `aero.avionics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.certification]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- FAA 14 CFR Part 23/25 and EASA CS-23/CS-25 (regulation)
- SAE ARP4754A — Development of civil aircraft and systems (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
