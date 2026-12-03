---
subdomain: de.data-quality-governance
division: '04'
division_title: Data Engineering
title: Data Quality and Governance
status: scaffold
prerequisites:
- de.pipelines-etl
- se.application-security
sources:
- name: 'Data Quality: The Accuracy Dimension (Olson)'
  kind: textbook
- name: "GDPR and India DPDP Act \u2014 data-handling obligations"
  kind: regulation
---

# Data Quality and Governance (`de.data-quality-governance`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Define freshness, completeness and uniqueness checks, and fail a pipeline when they break.
- **L2 Intermediate** — Instrument pipeline tests and lineage, classify sensitive data, and apply retention and access policy.
- **L3 Advanced** — Design organisation-wide quality contracts, incident response for bad data, and privacy-preserving access controls.
- **L4 Expert** — Develop governance or quality frameworks adopted beyond one company, with auditable evidence.

## Prerequisites

- `de.pipelines-etl`
- `se.application-security`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `04-data-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [de.data-quality-governance]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Data Quality: The Accuracy Dimension (Olson) (textbook)
- GDPR and India DPDP Act — data-handling obligations (regulation)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
