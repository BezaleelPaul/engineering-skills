---
subdomain: de.streaming
division: '04'
division_title: Data Engineering
title: Streaming and Event Processing
status: scaffold
prerequisites:
- de.pipelines-etl
- cs.concurrency
sources:
- name: "Designing Data-Intensive Applications (Kleppmann) \u2014 stream processing"
  kind: textbook
- name: Apache Kafka documentation
  kind: documentation
  url: https://kafka.apache.org/documentation/
---

# Streaming and Event Processing (`de.streaming`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain topics, partitions, offsets and at-least-once delivery, and consume a stream with a simple handler.
- **L2 Intermediate** — Build an idempotent consumer with schema validation, offset management and consumer-group scaling.
- **L3 Advanced** — Design exactly-once or effectively-once pipelines, handle late/out-of-order events with watermarks, and plan for replay.
- **L4 Expert** — Develop streaming semantics or tooling that solve real ordering/duplication problems at scale, with measured results.

## Prerequisites

- `de.pipelines-etl`
- `cs.concurrency`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.streaming]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Designing Data-Intensive Applications (Kleppmann) — stream processing (textbook)
- Apache Kafka documentation (documentation) — https://kafka.apache.org/documentation/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
