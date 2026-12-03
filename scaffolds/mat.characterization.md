---
subdomain: mat.characterization
division: '15'
division_title: Materials Engineering
title: Materials Characterisation
status: scaffold
prerequisites:
- mat.crystal-structure
- res.statistics
sources:
- name: 'Materials Characterization: Introduction to Microscopic and Spectroscopic
    Methods (Leng)'
  kind: textbook
- name: Elements of X-ray Diffraction (Cullity, Stock)
  kind: textbook
---

# Materials Characterisation (`mat.characterization`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain what optical microscopy, SEM, XRD and DSC measure, and prepare a sample correctly.
- **L2 Intermediate** — Select a technique for a question, acquire interpretable data, and quantify uncertainty.
- **L3 Advanced** — Combine complementary techniques, analyse spectra/diffraction quantitatively, and design a characterisation plan.
- **L4 Expert** — Develop characterisation methods or standards adopted by the community.

## Prerequisites

- `mat.crystal-structure`
- `res.statistics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.characterization]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Materials Characterization: Introduction to Microscopic and Spectroscopic Methods (Leng) (textbook)
- Elements of X-ray Diffraction (Cullity, Stock) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
