---
subdomain: ind.lean-manufacturing
division: '16'
division_title: Industrial Engineering
title: Lean and Process Improvement
status: scaffold
prerequisites: []
sources:
- name: Lean Thinking (Womack, Jones)
  kind: textbook
- name: "Learning to See (Rother, Shook) \u2014 value-stream mapping"
  kind: textbook
---

# Lean and Process Improvement (`ind.lean-manufacturing`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Identify the seven wastes, map a value stream, and compute takt time and basic flow metrics.
- **L2 Intermediate** — Run a kaizen or 5S event, implement pull/kanban, and measure lead-time and WIP reduction.
- **L3 Advanced** — Design a lean system across a value stream, balance lines, and sustain improvement with standard work.
- **L4 Expert** — Develop improvement systems or methods with multi-site, measured results.

## Prerequisites

None; this is a foundational subdomain.

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.lean-manufacturing]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Lean Thinking (Womack, Jones) (textbook)
- Learning to See (Rother, Shook) — value-stream mapping (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
