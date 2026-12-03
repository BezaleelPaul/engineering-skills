# Benchmark protocol — language implementation

Baseline: parse and evaluate with a flat left-to-right loop.

## Tasks

- easy: evaluate `1 + 2 * 3` correctly
- medium: implement `let` with correct shadowing
- hard: distinguish four error classes with positions

## Metrics

| Metric | Definition |
|---|---|
| precedence | AST shape correct |
| associativity | `8/4/2` equals 1 |
| scope | shadowing behaves as specified |
| diagnostics | error classes distinguishable |

## Procedure

1. Provide three grammars with seeded ambiguity.
2. Baseline vs treatment.
3. Score AST shape and error classification, not just outputs.

## Status

Unbenchmarked. The ambiguous-grammar case is the discriminating task.
