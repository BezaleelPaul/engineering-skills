---
subdomain: el.embedded-c
division: '07'
division_title: Electronics Engineering
title: Embedded C and C++
status: scaffold
prerequisites:
- el.microcontrollers
- cs.programming-languages
sources:
- name: "MISRA C:2012 \u2014 guidelines for safety-critical C"
  kind: standard
- name: Embedded C Coding Standard (Barr)
  kind: textbook
---

# Embedded C and C++ (`el.embedded-c`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Write correct C for an MCU using fixed-width types, volatile for MMIO, and interrupt-safe flags.
- **L2 Intermediate** — Structure firmware into drivers, HAL and application layers; manage memory statically and use a build with warnings-as-errors.
- **L3 Advanced** — Write lock-free ISR/main communication, reason about undefined behaviour and optimisation, and use static analysis in CI.
- **L4 Expert** — Contribute language/runtime techniques for constrained systems, or demonstrate formally verified firmware behaviour.

## Prerequisites

- `el.microcontrollers`
- `cs.programming-languages`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `07-electronics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [el.embedded-c]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- MISRA C:2012 — guidelines for safety-critical C (standard)
- Embedded C Coding Standard (Barr) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
