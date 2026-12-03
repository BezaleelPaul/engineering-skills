# References

- Aumasson, *Serious Cryptography* — primitives, modes and classic failures.
- NIST SP 800-57 — key management lifecycle and rotation.
- NIST SP 800-63B — password storage and authentication guidance.
- Python `hashlib`, `hmac` and `secrets` docs — the standard-library APIs used.
- libsodium / `cryptography` docs — the recommended implementation libraries.

## Tool limits

`crypto_lint.py` recognises common misuse patterns by text. It cannot evaluate a
protocol, nonce strategy across processes, or side-channel behaviour. High-value
paths need design review and, ideally, external audit.
