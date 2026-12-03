# Benchmark protocol — semiconductor materials

Baseline: use a resistivity table without checking doping or temperature.

## Tasks

- easy: majority and minority carriers from doping
- medium: resistivity for a target, then a junction width
- hard: a design that fails at temperature because `ni` was ignored

## Metrics

| Metric | Definition |
|---|---|
| assumptions | material and temperature stated |
| mass action | `n·p = ni²` checked |
| resistivity | mobility and doping consistent |
| junction | width and capacitance computed |
| process | doping within capability |

## Procedure

1. Provide three design points, one high-temperature.
2. Baseline vs treatment.
3. Score the temperature and mass-action reasoning.

## Status

Unbenchmarked. The high-temperature case is the discriminating task.
