---
subdomain: tool.build-systems
division: '19'
division_title: Engineering Tools
title: Build and Dependency Systems
status: scaffold
prerequisites:
- sys.linux-administration
sources:
- name: Reproducible Builds project
  kind: documentation
  url: https://reproducible-builds.org/docs/
- name: Bazel documentation
  kind: documentation
  url: https://bazel.build/docs
---

# Build and Dependency Systems (`tool.build-systems`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Use a package manager and a build tool to install, build and run a project reproducibly.
- **L2 Intermediate** — Write a reproducible build with pinned dependencies and a lockfile, and cache it in CI.
- **L3 Advanced** — Design hermetic, cross-platform builds and dependency policies; diagnose supply-chain and toolchain issues.
- **L4 Expert** — Develop build systems or reproducible-build methods adopted across projects.

## Prerequisites

- `sys.linux-administration`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `19-engineering-tools/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [tool.build-systems]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Reproducible Builds project (documentation) — https://reproducible-builds.org/docs/
- Bazel documentation (documentation) — https://bazel.build/docs

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
