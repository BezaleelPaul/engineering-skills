---
subdomain: hw.cpu-microarchitecture
division: 08
division_title: Computer Hardware
title: CPU Microarchitecture
status: scaffold
prerequisites:
- hw.computer-architecture
sources:
- name: 'Computer Architecture: A Quantitative Approach (Hennessy, Patterson)'
  kind: textbook
- name: "tiny-gpu \u2014 minimal GPU/CPU microarchitecture reference"
  kind: repository
  url: https://github.com/adam-maj/tiny-gpu
---

# CPU Microarchitecture (`hw.cpu-microarchitecture`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain pipeline stages, branch prediction, caches and speculative execution at a block-diagram level.
- **L2 Intermediate** — Implement or modify a pipeline with forwarding, branch prediction and cache; verify with unit tests and cycle counts.
- **L3 Advanced** — Design for IPC, power and area targets; analyse critical paths and validate with RTL simulation against reference models.
- **L4 Expert** — Create microarchitectural techniques that improve measured performance or efficiency beyond published designs.

## Prerequisites

- `hw.computer-architecture`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.cpu-microarchitecture]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Computer Architecture: A Quantitative Approach (Hennessy, Patterson) (textbook)
- tiny-gpu — minimal GPU/CPU microarchitecture reference (repository) — https://github.com/adam-maj/tiny-gpu

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
