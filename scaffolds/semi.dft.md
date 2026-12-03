---
subdomain: semi.dft
division: 09
division_title: Semiconductor Engineering
title: Design for Test
status: scaffold
prerequisites:
- semi.verification
sources:
- name: Essentials of Electronic Testing (Bushnell, Agrawal)
  kind: textbook
- name: IEEE 1149.1 (JTAG) and IEEE 1500 standards
  kind: standard
---

# Design for Test (`semi.dft`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain stuck-at faults, scan chains and why test coverage matters for manufacturing.
- **L2 Intermediate** — Insert and verify scan chains, generate ATPG patterns, and interpret coverage and failure reports.
- **L3 Advanced** — Plan DFT for a block (scan, compression, MBIST, boundary scan) and balance coverage against area and test time.
- **L4 Expert** — Develop DFT architectures or diagnosis methods that measurably improve defect screening.

## Prerequisites

- `semi.verification`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `09-semiconductor-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [semi.dft]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Essentials of Electronic Testing (Bushnell, Agrawal) (textbook)
- IEEE 1149.1 (JTAG) and IEEE 1500 standards (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
