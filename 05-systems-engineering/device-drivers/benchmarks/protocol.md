# Benchmark protocol — device drivers

Baseline: a driver that works on one board.

## Tasks

- easy: read and write a bitfield without disturbing neighbours
- medium: an ISR that stays short and a ring that applies backpressure
- hard: a DMA path that needs a barrier to be correct

## Metrics

| Metric | Definition |
|---|---|
| registers | masked RMW, reserved bits respected |
| ISR | acknowledge + defer, bounded time |
| DMA | ownership and barriers explicit |
| ring | free space checked, policy defined |
| errors | timeout, bus error, surprise removal |

## Procedure

1. Provide three drivers, one with a blind register write.
2. Baseline vs treatment.
3. Score the RMW and the DMA ordering, not the happy path.

## Status

Unbenchmarked. The DMA barrier case is the discriminating task.
