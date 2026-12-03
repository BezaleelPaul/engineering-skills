---
name: engineering-attribution
description: Provenance, licensing and citation rules for skills derived from real engineering work - how to record where a method came from, which licences permit reuse, what must not be copied, and how to audit a skill's sources. Use when extracting methodology from repositories, papers, standards or courses, or before publishing a derived skill.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Attribution answers three questions about every claim in a skill: **where did it
come from, may we use it this way, and can a reader verify it?**

Objectives:

- A reader can trace each non-obvious method to a source.
- The repository never ships content whose licence forbids it.
- Derivations are visibly derivations, not copies.

# 2. Prerequisite knowledge

- Copyright basics: idea/expression distinction, fair use is not a global right
- Open-source licences (MIT, Apache-2.0, BSD, GPL family, MPL-2.0)
- Creative Commons licences and their NC/ND restrictions
- Citation styles sufficient for engineering (author, title, venue, year, DOI/URL)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Records source name, URL and licence for a skill; quotes with attribution |
| 2 Intermediate | Applies the licence matrix, rewrites rather than copies, and audits a skill's provenance |
| 3 Advanced | Structures provenance across a derived collection and resolves conflicting licences |
| 4 Expert | Defines attribution policy adopted by a community or standards body |

# 4. Tools and dependencies

```
references/licensing-matrix.md   what each licence allows for skills
references/provenance-template.md  metadata and in-skill citation format
tools/check_sources.py           audits a skill directory for missing provenance
```

# 5. Engineering methodology

1. **Classify the source.** Repository, paper, standard, textbook, course, blog.
2. **Read the licence before the content.** If it is absent, treat it as
   all-rights-reserved.
3. **Extract the method, not the expression.** Describe the procedure in your own
   words; copy only what the licence permits (MIT/Apache/CC-BY allow reuse with
   attribution; GPL/AGPL is a distribution problem for a mixed repo; NC forbids
   commercial use; ND forbids derivative works).
4. **Record provenance at the moment of extraction** in `metadata.yaml`.
5. **Tie citations to sections.** A source listed but unused is noise.
6. **Audit before publish** with `tools/check_sources.py`.

# 6. Practical implementation procedures

1. Copy the provenance block into the new skill's `metadata.yaml`:

   ```yaml
   sources:
     - name: "Linux Device Drivers, 3rd ed. (Corbet, Rubini, Kroah-Hartman)"
       kind: open-book
       url: ""                    # permalink or DOI
       license: CC-BY-SA-2.0        # verify on the source page; do not guess
       used_for: procedures/driver-bringup.md
   ```

2. In `SKILL.md` section 11, list only sources that support a step.
3. If a figure, table or code block is copied verbatim, mark it:

   ```md
   > Excerpt from <source>, <licence>. Unmodified.
   ```

4. Run the audit:

   ```sh
   python3 00-governance/engineering-attribution/tools/check_sources.py <skill-dir>
   ```

5. For repositories, record the commit SHA, not just the URL — a branch moves.
6. For standards, cite the designation and edition (e.g. `ISO 13849-1:2023`), not
   the PDF you happened to read.

# 7. Common mistakes and debugging

| Mistake | Consequence | Fix |
|---|---|---|
| "Found on the internet" | unverifiable, possibly infringing | require name + URL + licence |
| Copying a paper's figure | copyright violation even with citation | redraw from the described method |
| Citing a fork instead of upstream | attribution wrong, licence unclear | cite the upstream project and note the fork |
| Licence guessed | legal risk | verify on the source; `license: unknown` is honest |
| GPL code pasted into an MIT repo | licence conflict | reimplement or isolate with a documented boundary |
| Source list not tied to content | audit cannot confirm use | add `used_for` per source |
| Stale URL | dead provenance | prefer DOI or archived snapshot |

# 8. Real-world examples

- **tiny-gpu → `tiny-gpu-verilog`:** the method (ISA, pipeline structure) is
  described in the skill; the repository is cited with its URL. No Verilog files
  are copied into the skill.
- **ISO 10218 → `rob.safety-standards`:** the standard is cited by designation;
  the skill summarises obligations and never reproduces clauses verbatim.
- **MIT OCW → `xd.applied-physics`:** course structure informs the curriculum;
  lecture notes are not republished.

# 9. Safety and reliability considerations

- Do not include personal data, credentials or customer material from a source.
- Export-control and dual-use material (propulsion, crypto, semiconductor
  process detail) requires a sensitivity review before publication.
- A missing licence is a stop condition, not a detail to fix later.
- Keep an audit trail; "we checked" without a record fails review.

# 10. Assessment and validation

A skill passes attribution review when:

- every source has name, kind and licence (or explicit `unknown`);
- at least one source supports each non-obvious procedure;
- no verbatim third-party content is present without a marked excerpt and a
  compatible licence;
- repository sources include a commit SHA;
- `tools/check_sources.py` exits 0;
- the repository-level `ATTRIBUTION.md` lists derived collections.

# 11. Sources and attribution

- SPDX License List — canonical licence identifiers.
- Creative Commons licence deeds and the NC/ND compatibility guidance.
- Open Source Initiative — licence definitions and compatibility.
- ACM/IEEE authorship and plagiarism guidance.
- ESR Master Engineering Taxonomy v1 (`res.literature-review`,
  `res.reproducibility`).

# 12. Competency requirements for progression

- **L1:** record provenance for a single skill.
- **L2:** apply the matrix and pass an audit on a division's skills.
- **L3:** resolve mixed-licence derivations across a collection.
- **L4:** author attribution policy adopted beyond this repository.
