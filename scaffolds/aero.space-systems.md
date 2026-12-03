---
subdomain: aero.space-systems
division: '12'
division_title: Aerospace Engineering
title: Space Systems
status: scaffold
prerequisites:
- aero.propulsion
- aero.structures
sources:
- name: Space Mission Analysis and Design (Wertz, Larson)
  kind: textbook
- name: "ECSS standards \u2014 space engineering"
  kind: standard
---

# Space Systems (`aero.space-systems`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain orbital mechanics, delta-v, staging and the space environment (vacuum, radiation, thermal).
- **L2 Intermediate** — Compute a mission delta-v budget, size a propulsion and power system, and analyse a thermal-vacuum requirement.
- **L3 Advanced** — Design a spacecraft subsystem for launch loads and orbital environment; plan AIT and mission assurance.
- **L4 Expert** — Develop mission architectures or technologies with flown or flight-qualified evidence.

## Prerequisites

- `aero.propulsion`
- `aero.structures`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.space-systems]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Space Mission Analysis and Design (Wertz, Larson) (textbook)
- ECSS standards — space engineering (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
