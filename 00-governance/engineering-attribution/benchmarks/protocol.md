# Benchmark protocol — attribution

Attribution is judged by auditability, not by volume of citations.

## Metric

**Traceability rate** = non-obvious claims in SKILL.md that map to a declared
source ÷ total non-obvious claims.

Sample 20 claims per skill. A claim is traceable if a reader can reach the source
and see why it supports the claim.

## Procedure

1. Pick 20 claims: procedures, numbers, standards references.
2. For each, find the cited source and the supporting passage.
3. Score traceable / untraceable / ambiguous.
4. Report the rate and list untraceable claims.

## Thresholds

- `active` skill: ≥ 90% traceable, zero unlicensed copied blocks.
- Division: ≥ 80% average, with a named owner for fixes.

## False-confidence check

Deliberately remove a source entry and confirm the audit flags it. If the audit
still passes, the check is decorative.
