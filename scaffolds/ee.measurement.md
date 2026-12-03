---
subdomain: ee.measurement
division: '06'
division_title: Electrical Engineering
title: Measurement and Instrumentation
status: scaffold
prerequisites:
- ee.circuit-fundamentals
sources:
- name: "The Art of Electronics (Horowitz, Hill) \u2014 measurement chapters"
  kind: textbook
- name: NIST calibration and uncertainty guidance (GUM)
  kind: standard
---

# Measurement and Instrumentation (`ee.measurement`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Use a multimeter, oscilloscope and power supply correctly, and record a measurement with units and uncertainty.
- **L2 Intermediate** — Design a measurement setup with correct probing, grounding and filtering; quantify noise, offset and bandwidth limits.
- **L3 Advanced** — Design sensor conditioning and calibration chains, and validate against a reference standard with an uncertainty budget.
- **L4 Expert** — Develop instrumentation or metrology methods adopted as a reference by others.

## Prerequisites

- `ee.circuit-fundamentals`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `06-electrical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ee.measurement]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- The Art of Electronics (Horowitz, Hill) — measurement chapters (textbook)
- NIST calibration and uncertainty guidance (GUM) (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
