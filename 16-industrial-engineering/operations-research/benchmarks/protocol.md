# Benchmark protocol — operations research

Baseline: solve by spreadsheet or greedy rule.

## Tasks

- easy: assignment for three agents and tasks
- medium: knapsack where greedy is suboptimal
- hard: a model missing a constraint the operation needs

## Metrics

| Metric | Definition |
|---|---|
| formulation | decisions, objective, constraints explicit |
| exactness | optimal or gap stated |
| validation | checked with the operation owner |
| sensitivity | shadow price or scenario tested |
| assumptions | linearity, determinism stated |

## Procedure

1. Provide three problems, one with a missing fairness constraint.
2. Baseline vs treatment.
3. Score the formulation and validation, not the solver.

## Status

Unbenchmarked. The missing-constraint case is the discriminating task.
