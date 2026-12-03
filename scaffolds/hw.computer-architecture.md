---
subdomain: hw.computer-architecture
division: 08
division_title: Computer Hardware
title: Computer Architecture
status: scaffold
prerequisites:
- el.digital-logic
- cs.data-structures
sources:
- name: Computer Organization and Design (Patterson, Hennessy)
  kind: textbook
- name: 'Computer Architecture: A Quantitative Approach (Hennessy, Patterson)'
  kind: textbook
---

# Computer Architecture (`hw.computer-architecture`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain ISA, registers, pipelining and the memory hierarchy, and trace a program through fetch-decode-execute.
- **L2 Intermediate** — Design a simple pipelined processor in RTL, handle hazards, and measure CPI on a benchmark.
- **L3 Advanced** — Evaluate out-of-order, superscalar and multi-core designs; reason about Amdahl's law, coherence and consistency models.
- **L4 Expert** — Propose new ISA or microarchitectural mechanisms with simulation and silicon evidence.

## Prerequisites

- `el.digital-logic`
- `cs.data-structures`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.computer-architecture]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Computer Organization and Design (Patterson, Hennessy) (textbook)
- Computer Architecture: A Quantitative Approach (Hennessy, Patterson) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
