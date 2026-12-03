# Attribution

This repository contains original prose, taxonomy data and tooling. It does not
redistribute third-party text, figures or code.

## How knowledge is attributed

- Each taxonomy subdomain lists the standards, textbooks, papers and projects
  its competencies are drawn from (`sources` in
  `taxonomy/divisions/*.yaml`).
- Each skill lists sources in `metadata.yaml` with `kind`, `license` and
  `used_for`, and summarises them in SKILL.md section 11.
- Where a method is derived from a specific repository, the repository URL is
  recorded; no source files are copied.

## Licence of this repository

- Code (`scripts/`, `tools/`, `tests/`): MIT — see `LICENSE`.
- Prose, taxonomy and generated documentation: CC BY 4.0.
- Attribution: link to this repository and name the taxonomy version.

## Third-party material referenced (not redistributed)

Standards bodies (ISO, IEC, IEEE, SAE, RTCA, ASME, AISC, ACI, NFPA, JEDEC,
IPC, NIST), textbooks, and open-source projects cited by name. Access to those
works is governed by their own terms; this repository only cites them.

## Reporting an attribution problem

Open an issue with the file and the source in question. Provenance errors are
treated as defects and fixed before any other change.
