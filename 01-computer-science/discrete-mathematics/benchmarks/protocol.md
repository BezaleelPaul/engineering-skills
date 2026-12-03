# Benchmark protocol — discrete mathematics

Baseline: engineer using mental arithmetic or a search engine.

## Tasks

- easy: compute gcd(48, 18) and lcm(4, 6)
- medium: size a hash space and estimate collision onset
- hard: find a modular inverse that does not exist and explain why

## Metrics

| Metric | Definition |
|---|---|
| exactness | integer-exact result vs reference |
| precondition handling | non-coprime/overflow cases identified |
| interpretation | states what the number counts |
| time | minutes to a defensible answer |

## Procedure

1. Use 10 items with known answers (including 2 impossible cases).
2. Compare baseline vs treatment.
3. Treat a confident wrong answer on an impossible case as the worst outcome.

## Status

Unbenchmarked. Small enough to run as a calibration set for the orchestrator.
