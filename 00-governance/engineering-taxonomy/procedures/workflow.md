# Taxonomy workflow

## Adding a subdomain

1. Choose the division and its id prefix (e.g. `ee.`).
2. Edit `taxonomy/divisions/<NN>-<slug>.yaml`.
3. Write four competencies using the level definitions:
   - basic: understand + implement a known solution
   - intermediate: build to an external standard
   - advanced: optimise with measurement and trade-offs
   - expert: create a novel, reviewed method
4. List prerequisites as subdomain ids. They must already exist or be added in
   the same change. No cycles.
5. Add ≥2 sources with `name` and `kind`; add `url` where stable.
6. Validate and regenerate:

   ```sh
   python3 scripts/generate.py --check
   python3 scripts/generate.py
   git add docs taxonomy
   ```

7. Run the full gate: `python3 scripts/validate_repo.py`.

## Changing a level statement

- A competency is a claim about what a person can do. Keep it verifiable.
- Do not weaken a level to make a skill fit; fix the skill or add a prerequisite.
- If a change invalidates an existing skill, update the skill's `taxonomy_refs`
  in the same pull request.

## Splitting or merging subdomains

- Splitting is allowed when a subdomain has two independent evidence paths.
- Merging is allowed when one has no distinct prerequisites or sources.
- Existing ids are never reused for a different meaning; mark the old id
  `deprecated` in a comment and note the replacement in the division summary.

## Cross-division edges

Add only when the dependency is real and directional. The usual suspects:
physics → electrical → electronics → semiconductor; mathematics → AI;
statistics → every empirical discipline. If the edge creates a cycle, the weaker
direction is wrong.

## Review cadence

- Every quarter: check that cited URLs resolve and standards editions are current.
- Every year: re-read level-4 claims; without new evidence they drop to level 3.
