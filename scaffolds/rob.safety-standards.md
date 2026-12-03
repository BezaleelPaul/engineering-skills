---
subdomain: rob.safety-standards
division: '11'
division_title: Robotics Engineering
title: Robot Safety and Standards
status: scaffold
prerequisites:
- rob.dynamics-control
- ee.electrical-safety
sources:
- name: "ISO 10218-1/2 \u2014 Industrial robots and robot systems safety"
  kind: standard
- name: "ISO 13849-1 \u2014 Safety-related parts of control systems"
  kind: standard
---

# Robot Safety and Standards (`rob.safety-standards`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Identify pinch, crush, electrical and kinetic hazards, and explain an emergency stop and safety-rated input.
- **L2 Intermediate** — Perform a risk assessment, implement protective stops and limits, and document residual risk.
- **L3 Advanced** — Design safety functions to ISO 13849/ISO 10218, choose performance levels, and validate with fault injection.
- **L4 Expert** — Contribute to safety standards or certification methods with auditable evidence.

## Prerequisites

- `rob.dynamics-control`
- `ee.electrical-safety`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.safety-standards]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- ISO 10218-1/2 — Industrial robots and robot systems safety (standard)
- ISO 13849-1 — Safety-related parts of control systems (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
