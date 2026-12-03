# Benchmark protocol — CAD exchange

Baseline: open the file and eyeball it.

## Tasks

- easy: identify binary vs ASCII STL
- medium: find the open face in a mesh
- hard: a correctly shaped model with a unit error

## Metrics

| Metric | Definition |
|---|---|
| watertight detection | open mesh identified |
| unit check | bbox compared with design size |
| volume sanity | plausible magnitude |
| repair decision | source fixed, not the export |

## Procedure

1. Provide three files: clean, open, unit-scaled.
2. Baseline vs treatment.
3. Score detection and whether the repair targeted the source.

## Status

Unbenchmarked. The unit-error case is the discriminating task.
