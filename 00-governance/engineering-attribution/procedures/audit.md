# Provenance audit procedure

Run before publishing a skill or a division.

## 1. Inventory

```sh
python3 00-governance/engineering-attribution/tools/check_sources.py <skill>
```

This checks: ≥2 sources, `kind` present, `license` present, copyleft and
non-commercial warnings, and URLs in SKILL.md that are not declared.

## 2. Licence verification

For every source marked `unknown`, open the source and record the actual licence
or explicitly decide not to reuse it. `unknown` is acceptable for a citation;
it is not acceptable for copied content.

## 3. Content check

- Search the skill for long verbatim passages: `grep -n '.\{200\}' SKILL.md`.
- Any block longer than ~3 sentences that matches a source is either quoted with
  a marker or rewritten.
- Figures and tables: redrawn or credited with a licence-compatible statement.

## 4. Repository sources

- Confirm the URL points at upstream, not a fork.
- Record the commit SHA used.
- Confirm the licence at that commit (projects relicense).

## 5. Record

Add a row to `references/audit-log.md`:

```md
| date | skill | sources | unknowns resolved | verdict | auditor |
```

## 6. Stop conditions

Do not publish if:

- any source has no licence and content was copied from it;
- a GPL/AGPL body of code is pasted into this repository;
- personal data, credentials or customer material appears in an example;
- a source cannot be found again (dead link with no archive).
