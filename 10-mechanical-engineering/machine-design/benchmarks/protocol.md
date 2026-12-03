# Benchmark protocol — machine element selection

Baseline: pick a bearing by shaft diameter and price.

## Tasks

- easy: life for a given rating, load and speed
- medium: required rating for a target life, then a part choice
- hard: a duty cycle with a shock that changes the answer

## Metrics

| Metric | Definition |
|---|---|
| duty | load, speed and life stated |
| equivalent load | axial/radial combination handled |
| life/rating | arithmetic correct, exponent appropriate |
| static check | shock covered |
| fit/shaft | rotating ring and shaft verified |

## Procedure

1. Provide three duties, one with significant thrust and one with shock.
2. Baseline vs treatment.
3. Score whether the load was justified, not just the life number.

## Status

Unbenchmarked. The shock case is the discriminating task.
