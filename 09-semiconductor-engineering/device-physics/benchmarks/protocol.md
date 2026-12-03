# Benchmark protocol — device physics

Baseline: a bias point copied from a schematic.

## Tasks

- easy: region and Id for a bias
- medium: gm and subthreshold swing
- hard: a device assumed in saturation but operating in the linear region

## Metrics

| Metric | Definition |
|---|---|
| region | derived from Vov and Vds |
| current | square-law value consistent with the region |
| gm | transconductance at the bias |
| leakage | subthreshold at temperature |
| measurement | curve agrees with the model |

## Procedure

1. Provide three biases, one in the wrong region.
2. Baseline vs treatment.
3. Score the region check and the leakage reasoning.

## Status

Unbenchmarked. The wrong-region bias is the discriminating case.
