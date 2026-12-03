---
subdomain: de.sql-querying
division: '04'
division_title: Data Engineering
title: SQL and Analytical Querying
status: scaffold
prerequisites:
- de.relational-modeling
sources:
- name: SQL Performance Explained (Winand)
  kind: textbook
- name: "PostgreSQL documentation \u2014 query planning"
  kind: documentation
  url: https://www.postgresql.org/docs/current/using-explain.html
---

# SQL and Analytical Querying (`de.sql-querying`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Write joins, aggregates, subqueries and window functions, and explain what a query returns.
- **L2 Intermediate** — Read an execution plan, add the right index, and rewrite a slow query with measured before/after latency.
- **L3 Advanced** — Design analytical schemas (star/snowflake), control cardinality and skew, and tune for warehouse-scale cost.
- **L4 Expert** — Develop query-optimisation techniques or modelling patterns adopted across an organisation's data platform.

## Prerequisites

- `de.relational-modeling`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.sql-querying]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- SQL Performance Explained (Winand) (textbook)
- PostgreSQL documentation — query planning (documentation) — https://www.postgresql.org/docs/current/using-explain.html

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
