---
subdomain: de.pipelines-etl
division: '04'
division_title: Data Engineering
title: Batch Pipelines and Orchestration
status: scaffold
prerequisites:
- de.sql-querying
sources:
- name: Fundamentals of Data Engineering (Reis, Housley)
  kind: textbook
- name: Apache Airflow documentation
  kind: documentation
  url: https://airflow.apache.org/docs/
---

# Batch Pipelines and Orchestration (`de.pipelines-etl`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Write an idempotent script that extracts, transforms and loads data on a schedule.
- **L2 Intermediate** — Build a dependency-aware pipeline with retries, backfills and data-quality checks, and make reruns safe.
- **L3 Advanced** — Design orchestration for many pipelines: lineage, SLAs, partial failure, and cost control; choose batch vs micro-batch deliberately.
- **L4 Expert** — Define pipeline architectures or frameworks that improve reliability and developer throughput with measured evidence.

## Prerequisites

- `de.sql-querying`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.pipelines-etl]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fundamentals of Data Engineering (Reis, Housley) (textbook)
- Apache Airflow documentation (documentation) — https://airflow.apache.org/docs/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
