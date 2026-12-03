# Benchmark protocol — robot safety function

Baseline: fit an e-stop and declare the cell safe.

## Tasks

- easy: identify hazards in a simple cell
- medium: derive required PL and check a proposed architecture
- hard: a gap that can only be closed by changing the cell, not the circuit

## Metrics

| Metric | Definition |
|---|---|
| risk assessment | hazards, exposure and severity stated |
| required PL | correct S/F/P derivation |
| achieved PL | architecture and diagnostics, not component claims |
| gap closure | architectural change, verified by test |
| fault test | loss of power, welded contact, broken sensor |

## Procedure

1. Provide three cells, one with an unreachable required PL.
2. Baseline vs treatment.
3. Score the gap closure and the fault test, not the paperwork.

## Status

Unbenchmarked. The unreachable-PL case is the discriminating task.
