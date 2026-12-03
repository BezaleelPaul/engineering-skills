# References

- Hillier & Lieberman, *Introduction to Operations Research*.
- Bertsimas & Tsitsiklis, *Introduction to Linear Optimization*.
- `cs.algorithms` — dynamic programming and complexity.
- `res.statistics` — stochastic inputs.
- `ind.production-planning` — inventory and scheduling models.

## Tool limits

`or.py` solves the assignment problem exactly for up to 8 rows and the 0/1 knapsack
exactly for integer capacities. It does not solve general LP/MIP, does not model
stochasticity, and cannot validate the formulation. Its role is to make small
instances checkable before a solver and a data pipeline are brought in.
