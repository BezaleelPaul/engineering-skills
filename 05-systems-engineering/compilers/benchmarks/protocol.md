# Benchmark protocol — compilers

Baseline: `eval()` or a hand-written parser for the sample inputs.

## Tasks

- easy: precedence for `1+2*3`
- medium: unary minus and left associativity
- hard: invalid input that must produce a positioned error, not a crash

## Metrics

| Metric | Definition |
|---|---|
| precedence | table matches the specification |
| associativity | left/right correct for `-` and `/` |
| IR | stack depth valid, code matches the tree |
| diagnostics | position and expected token |
| corpus | rejection cases tested |

## Procedure

1. Provide three grammars, one with an ambiguous operator case.
2. Baseline vs treatment.
3. Score the rejection corpus and the IR correctness.

## Status

Unbenchmarked. The ambiguous unary case is the discriminating task.
