---
subdomain: tool.measurement
division: '19'
division_title: Engineering Tools
title: Measurement Instrumentation
status: scaffold
prerequisites:
- ee.measurement
sources:
- name: NIST Guide to the Expression of Uncertainty in Measurement (GUM)
  kind: standard
- name: Measurement Systems Analysis (AIAG MSA, 4th ed.)
  kind: standard
---

# Measurement Instrumentation (`tool.measurement`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Use a DMM, scope, calipers and a scale correctly, record units, and repeat a measurement.
- **L2 Intermediate** — Design a measurement plan with calibration, uncertainty and sampling rate appropriate to the phenomenon.
- **L3 Advanced** — Build automated data acquisition with correct grounding, filtering and time synchronisation.
- **L4 Expert** — Develop measurement systems or calibration standards adopted by others.

## Prerequisites

- `ee.measurement`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `19-engineering-tools/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [tool.measurement]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- NIST Guide to the Expression of Uncertainty in Measurement (GUM) (standard)
- Measurement Systems Analysis (AIAG MSA, 4th ed.) (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
