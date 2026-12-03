---
subdomain: sys.compilers
division: '05'
division_title: Systems Engineering
title: Compilers and Toolchains
status: scaffold
prerequisites:
- cs.programming-languages
- cs.data-structures
sources:
- name: Engineering a Compiler (Cooper, Torczon)
  kind: textbook
- name: "LLVM documentation \u2014 LangRef and writing an LLVM pass"
  kind: documentation
  url: https://llvm.org/docs/
---

# Compilers and Toolchains (`sys.compilers`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain lexing, parsing, ASTs, IR and code generation, and build a working expression compiler.
- **L2 Intermediate** — Implement a typed front end and optimising back end for a small language, with tests and correct calling conventions.
- **L3 Advanced** — Design IRs, implement optimisation passes, and reason about register allocation, instruction selection and ABI stability.
- **L4 Expert** — Land upstream compiler changes (LLVM/GCC/Rust) or publish techniques with measured code-quality or performance gains.

## Prerequisites

- `cs.programming-languages`
- `cs.data-structures`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `05-systems-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [sys.compilers]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Engineering a Compiler (Cooper, Torczon) (textbook)
- LLVM documentation — LangRef and writing an LLVM pass (documentation) — https://llvm.org/docs/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
