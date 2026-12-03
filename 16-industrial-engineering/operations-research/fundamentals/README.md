# Fundamentals

## The model

```
minimise    cᵀx
subject to  Ax ≤ b
            x ∈ X
```

`x` are decisions, `c` and `A` are data, `X` encodes integrality. Most OR failures
are modelling failures: a missing constraint, a proxy objective or data that
violates its own assumptions.

## Assignment

Match `n` agents to `m` tasks at minimum cost. Exact by enumeration for small `n`;
the Hungarian algorithm or a min-cost-flow solver for large. The constraint is that
each agent and each task is used once.

## Knapsack

Choose items to maximise value within a weight. The 0/1 version is NP-hard; dynamic
programming is pseudo-polynomial in the capacity:

```
dp[c] = max(dp[c], dp[c − w_i] + v_i)
```

Greedy by value/weight is a good heuristic and not exact.

## Linearity

LP assumes proportional, additive, divisible decisions. If a setup cost exists,
the model is mixed-integer. If probability matters, it is stochastic. Naming the
assumption is part of the model.

## Duality and sensitivity

The dual prices say what one more unit of a constraint is worth. Shadow prices are
often more useful than the optimal plan: they show where to invest.

## Scheduling

Job sequencing, flow shop, and staff rostering are combinatorial. Exact for small
instances; heuristics and simulation for large.

## Queueing and inventory

Little's law and EOQ are the small models that appear inside larger ones. See
`performance-engineering` and `production-planning`.

## Validation

Solve a small instance by hand. Show the answer to the person who runs the
operation. An optimum that nobody can execute is a modelling error.
