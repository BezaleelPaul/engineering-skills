---
subdomain: de.storage-engines
division: '04'
division_title: Data Engineering
title: Storage Engines and File Formats
status: scaffold
prerequisites:
- de.relational-modeling
- sys.linux-administration
sources:
- name: "Designing Data-Intensive Applications (Kleppmann) \u2014 storage chapters"
  kind: textbook
- name: Apache Parquet documentation
  kind: documentation
  url: https://parquet.apache.org/docs/
---

# Storage Engines and File Formats (`de.storage-engines`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Distinguish row vs columnar storage and choose a format (CSV, JSON, Parquet) for a task.
- **L2 Intermediate** — Use Parquet/ORC with partitioning and compression effectively, and explain B-trees vs LSM-trees and their write amplification.
- **L3 Advanced** — Design tiered storage and compaction strategies, reason about durability and cost, and evaluate engine choices with measurements.
- **L4 Expert** — Create storage formats, index structures or engines with demonstrated advantages over established designs.

## Prerequisites

- `de.relational-modeling`
- `sys.linux-administration`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.storage-engines]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Designing Data-Intensive Applications (Kleppmann) — storage chapters (textbook)
- Apache Parquet documentation (documentation) — https://parquet.apache.org/docs/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
