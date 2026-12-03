# Benchmark protocol — distributed data

Baseline: deploy a three-node cluster with defaults.

## Tasks

- easy: quorum overlap for a configuration
- medium: choose R/W for a stated consistency requirement
- hard: a partition where the minority still accepts writes

## Metrics

| Metric | Definition |
|---|---|
| requirement | consistency stated in user terms |
| quorum | overlap and failure tolerance computed |
| model | named guarantee, not a slogan |
| partition | minority behaviour tested |
| clocks | ordering assumptions stated |

## Procedure

1. Provide three configurations, one with a split-brain risk.
2. Baseline vs treatment.
3. Score the model naming and the partition test.

## Status

Unbenchmarked. The minority-writes case is the discriminating task.
