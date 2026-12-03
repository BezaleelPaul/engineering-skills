# Evidence levels

"Evidence" means something another person can inspect without trusting the
author. Ranked from weakest to strongest:

1. **Assertion** — "this works". Not evidence.
2. **Reference** — a standard or paper says so.
3. **Artifact** — a file, board, repo or design exists.
4. **Reproduction** — someone else ran the procedure and got the stated result.
5. **Measurement** — a controlled comparison with a baseline and uncertainty.
6. **Independent replication** — a different team, environment or dataset
   reproduces the effect.

Mapping to skill levels:

| Level | Minimum |
|---|---|
| 1 | 2–3 |
| 2 | 3 + an acceptance check |
| 3 | 5 |
| 4 | 5 + 6 |

## Anti-patterns

- **Benchmark worship** — a number without a baseline or variance.
- **Demo-driven development** — one impressive run, no failure analysis.
- **Citation padding** — sources that no step uses.
- **Authorship as evidence** — who wrote it is not a property of the result.

## Recording

Every claim above level 2 gets a row in the skill's `benchmarks/` or
`references/` folder: claim, evidence type, artifact path, date, reviewer.
