# Benchmark protocol — actuator selection

Baseline: choose a motor by rated power.

## Tasks

- easy: joint and motor torque for a load and ratio
- medium: RMS sizing for a multi-segment duty
- hard: a duty where peak passes but RMS does not

## Metrics

| Metric | Definition |
|---|---|
| duty cycle | all segments, durations stated |
| torque reflection | ratio and efficiency applied |
| RMS/peak | both checked against ratings |
| speed | base speed and gearbox limit |
| failure mode | brake or back-drivable decided |

## Procedure

1. Provide three duties, one thermally limited.
2. Baseline vs treatment.
3. Score the RMS reasoning, not the peak alone.

## Status

Unbenchmarked. The thermal case is the discriminating task.
