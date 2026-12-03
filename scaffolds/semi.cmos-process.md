---
subdomain: semi.cmos-process
division: 09
division_title: Semiconductor Engineering
title: CMOS Process Technology
status: scaffold
prerequisites:
- semi.device-physics
sources:
- name: CMOS VLSI Design (Weste, Harris)
  kind: textbook
- name: Silicon VLSI Technology (Plummer, Deal, Griffin)
  kind: textbook
---

# CMOS Process Technology (`semi.cmos-process`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Describe the CMOS flow (lithography, etch, deposition, implant, CMP) and explain design rules.
- **L2 Intermediate** — Read a process design kit, apply layout rules correctly, and explain how a process change affects yield and performance.
- **L3 Advanced** — Reason about advanced nodes (FinFET/GAA), multi-patterning, strain and interconnect scaling, and evaluate process options.
- **L4 Expert** — Develop process modules or integration schemes with measured yield or performance impact.

## Prerequisites

- `semi.device-physics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `09-semiconductor-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [semi.cmos-process]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- CMOS VLSI Design (Weste, Harris) (textbook)
- Silicon VLSI Technology (Plummer, Deal, Griffin) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
