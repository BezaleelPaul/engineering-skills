---
subdomain: de.distributed-data
division: '04'
division_title: Data Engineering
title: Distributed Data Systems
status: scaffold
prerequisites:
- de.storage-engines
- sys.networking
sources:
- name: Designing Data-Intensive Applications (Kleppmann)
  kind: textbook
- name: "Raft paper \u2014 In Search of an Understandable Consensus Algorithm"
  kind: paper
---

# Distributed Data Systems (`de.distributed-data`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain replication, partitioning and the CAP trade-off in concrete terms.
- **L2 Intermediate** — Operate a replicated store, reason about quorum reads/writes and conflict resolution, and test failover.
- **L3 Advanced** — Design for consistency, partition tolerance and multi-region latency; diagnose split-brain and stale-read incidents.
- **L4 Expert** — Propose consensus, replication or sharding designs, or publish an evaluation that changes how systems are built.

## Prerequisites

- `de.storage-engines`
- `sys.networking`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.distributed-data]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Designing Data-Intensive Applications (Kleppmann) (textbook)
- Raft paper — In Search of an Understandable Consensus Algorithm (paper)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
