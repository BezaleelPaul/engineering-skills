# Benchmark protocol — language model use

Baseline: prompt the model and eyeball the answers.

## Tasks

- easy: token and cost estimate for a prompt
- medium: fine-tune or retrieve to fix a task failure
- hard: an injection or long-context case that looks fine in the demo

## Metrics

| Metric | Definition |
|---|---|
| token budget | measured on the real input |
| intervention | cheapest option that fixes the failure |
| task metric | matches the actual use |
| adversarial | injection and overlong inputs tested |
| provenance | prompt and model version recorded |

## Procedure

1. Provide three tasks, one knowledge-changing and one adversarial.
2. Baseline vs treatment.
3. Score the intervention choice and the adversarial test, not style.

## Status

Unbenchmarked. The injection case is the discriminating task.
