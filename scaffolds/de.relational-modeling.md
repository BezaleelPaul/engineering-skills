---
subdomain: de.relational-modeling
division: '04'
division_title: Data Engineering
title: Relational Modelling
status: scaffold
prerequisites:
- cs.data-structures
sources:
- name: Database Design and Relational Theory (Date)
  kind: textbook
- name: "PostgreSQL documentation \u2014 data model and concurrency"
  kind: documentation
  url: https://www.postgresql.org/docs/current/
---

# Relational Modelling (`de.relational-modeling`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Create normalised tables with keys and constraints, and explain one-to-many and many-to-many relationships.
- **L2 Intermediate** — Model a domain with normalisation and deliberate denormalisation, and protect correctness with constraints and transactions.
- **L3 Advanced** — Design schemas for evolution and multi-tenant scale, choose indexing and partitioning strategies, and reason about isolation levels.
- **L4 Expert** — Develop modelling methods or storage designs that resolve real scale or consistency problems, with measured outcomes.

## Prerequisites

- `cs.data-structures`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.relational-modeling]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Database Design and Relational Theory (Date) (textbook)
- PostgreSQL documentation — data model and concurrency (documentation) — https://www.postgresql.org/docs/current/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
