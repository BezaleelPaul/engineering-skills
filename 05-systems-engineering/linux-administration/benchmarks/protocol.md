# Benchmark protocol — service hardening

Baseline: copy an existing unit file.

## Tasks

- easy: fix a missing ExecStart
- medium: harden a root service until `--strict` is clean
- hard: harden a service that needs one extra capability and a writable path

## Metrics

| Metric | Definition |
|---|---|
| strict clean | errors and warnings resolved |
| service health | starts and serves in staging |
| least privilege | no root, minimal capabilities |
| rollback | previous unit restored successfully |

## Procedure

1. Use 3 units: one broken, one root, one with a real capability need.
2. Baseline vs treatment.
3. Score both audit cleanliness and a real restart.

## Status

Unbenchmarked. The capability case is where hardening usually breaks.
