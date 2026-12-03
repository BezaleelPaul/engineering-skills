---
subdomain: de.analytics-modeling
division: '04'
division_title: Data Engineering
title: Analytics Modelling and Metrics
status: scaffold
prerequisites:
- de.sql-querying
- res.statistics
sources:
- name: The Data Warehouse Toolkit (Kimball, Ross)
  kind: textbook
- name: Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)
  kind: textbook
---

# Analytics Modelling and Metrics (`de.analytics-modeling`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Write correct aggregations and distinguish additive, semi-additive and non-additive measures.
- **L2 Intermediate** — Design a star schema and a metric layer with tested definitions, and reconcile dashboards against source data.
- **L3 Advanced** — Design experiment analysis and cohort/retention models, handle seasonality, and prevent metric drift across teams.
- **L4 Expert** — Define measurement frameworks or causal methods that change decisions, with defensible statistical evidence.

## Prerequisites

- `de.sql-querying`
- `res.statistics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.analytics-modeling]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- The Data Warehouse Toolkit (Kimball, Ross) (textbook)
- Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
