---
subdomain: cs.programming-languages
division: '01'
division_title: Computer Science
title: Programming Languages
status: scaffold
prerequisites:
- cs.discrete-mathematics
sources:
- name: Crafting Interpreters (Nystrom)
  kind: open-textbook
  url: https://craftinginterpreters.com/
- name: Types and Programming Languages (Pierce)
  kind: textbook
---

# Programming Languages (`cs.programming-languages`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Read and write idiomatic code in at least two paradigms, and explain static vs dynamic typing, scope and memory ownership.
- **L2 Intermediate** — Implement a parser, interpreter or type checker for a small language, and justify language design choices against use cases.
- **L3 Advanced** — Design type systems or IRs, reason about semantics and soundness, and evaluate language/runtime trade-offs for a production domain.
- **L4 Expert** — Create a language, formal semantics or verification technique adopted beyond a toy, with proofs or measured productivity gains.

## Prerequisites

- `cs.discrete-mathematics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `01-computer-science/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [cs.programming-languages]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Crafting Interpreters (Nystrom) (open-textbook) — https://craftinginterpreters.com/
- Types and Programming Languages (Pierce) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
