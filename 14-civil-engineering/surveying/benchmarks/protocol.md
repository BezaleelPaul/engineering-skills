# Benchmark protocol — surveying

Baseline: coordinates from a single setup.

## Tasks

- easy: bearing and distance to coordinates
- medium: a closed traverse with a misclosure
- hard: two datasets in different datums that "disagree"

## Metrics

| Metric | Definition |
|---|---|
| datum | stated and consistent |
| closure | computed, not averaged away |
| precision | ratio against the spec |
| adjustment | documented, within tolerance |
| check | independent check shot |

## Procedure

1. Provide three traverses, one with a datum mismatch.
2. Baseline vs treatment.
3. Score the closure discipline and the check shot.

## Status

Unbenchmarked. The datum case is the discriminating one.
