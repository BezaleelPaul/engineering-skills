# Benchmark protocol — process safety

Baseline: count the safeguards that exist.

## Tasks

- easy: LOPA arithmetic for a scenario
- medium: SIL from PFD with a proof-test interval
- hard: two "layers" that share a sensor and a common cause

## Metrics

| Metric | Definition |
|---|---|
| scenario | hazard, consequence, frequency |
| layers | PFDs and independence |
| target | met with a stated margin |
| SIL | supported by test interval |
| change | MOC applied |

## Procedure

1. Provide three scenarios, one with a false layer.
2. Baseline vs treatment.
3. Score the independence reasoning and the target arithmetic.

## Status

Unbenchmarked. The shared-sensor case is the discriminating one.
