# Benchmark protocol — cryptography review

Baseline: code review by a generalist.

## Tasks

- easy: spot MD5 used for passwords
- medium: choose AEAD + nonce strategy for a small service
- hard: find a nonce-reuse bug spread across two modules

## Metrics

| Metric | Definition |
|---|---|
| misuse detection | seeded flaws found / total |
| false positives | findings that are not flaws |
| parameter quality | KDF cost and nonce strategy defensible |
| vector check | official test vectors pass |

## Procedure

1. Seed 5 flaws in a small service (ECB, random token, verify off, low KDF,
   hard-coded key).
2. Baseline vs treatment.
3. Score detection and false positives separately.

## Status

Unbenchmarked. The cross-module nonce case is the discriminating task.
