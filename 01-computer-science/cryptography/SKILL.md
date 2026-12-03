---
name: cryptography
description: Use cryptography correctly without inventing it - AEAD choices, password KDFs, secure randomness, key handling and TLS verification, with a static scan for common misuse. Use when adding encryption, hashing or tokens, reviewing code that touches secrets, or before shipping anything that stores credentials.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Cryptography fails silently: the code runs, data looks encrypted, and the
security is absent. This skill constrains the choices to vetted constructions and
detects the mistakes that appear most often in reviews.

Taxonomy subdomain: `cs.cryptography` (prerequisites `cs.discrete-mathematics`,
`cs.complexity-theory`).

# 2. Prerequisite knowledge

- Hash functions vs MACs vs signatures
- Symmetric encryption, nonces, IVs, AEAD
- Password hashing vs general hashing
- Public-key exchange and TLS trust

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Use a vetted library for hashing, encryption and random tokens |
| 2 Intermediate | Choose AEAD and a KDF correctly; audit code for misuse |
| 3 Advanced | Threat-model protocols; handle side channels and key rotation |
| 4 Expert | Prove constructions, break deployed schemes, contribute primitives |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/crypto_lint.py    weak hashes, ECB, insecure random, disabled TLS, weak KDF, hard-coded secrets
tests/test_crypto_lint.py
```

A static scan catches patterns, not flawed protocol design. Pair it with a review
and, for high-value paths, an external audit.

# 5. Engineering methodology

1. **Never invent a primitive.** Use libsodium, `cryptography`, or the platform
   TLS stack.
2. **Encrypt with AEAD** (AES-GCM, ChaCha20-Poly1305); never ECB, never raw CBC
   without a MAC.
3. **Hash passwords with a KDF** (Argon2id, scrypt, PBKDF2 ≥ 210k iterations),
   never MD5/SHA-1/SHA-256 alone.
4. **Randomness for security comes from `secrets`/`os.urandom`**, never `random`.
5. **Keys live in a secret store**, not in source or environment dumps.
6. **Verify TLS**; if a proxy needs a custom CA, install the CA, don't disable
   verification.

# 6. Practical implementation procedures

1. Identify the requirement: confidentiality, integrity, authentication,
   password storage, or token generation.
2. Pick the construction from the vetted list; write down the parameters
   (algorithm, mode, key size, nonce strategy, KDF cost).
3. Implement with the library's high-level API.
4. Scan the change:

   ```sh
   python3 tools/crypto_lint.py scan src/
   ```

5. Fix errors first (ECB, `verify=False`, `random`, hard-coded secrets), then
   warnings (MD5/SHA-1, low PBKDF2 iterations).
6. Add test vectors from the standard, not from your own output.
7. Document key rotation and nonce uniqueness.

**Acceptance:** no errors from the scan, AEAD for encryption, KDF for passwords,
CSPRNG for tokens, keys outside source.

**Stop condition:** the design needs a custom construction or a nonce-reuse
trade-off — stop and get a cryptographic review. **Rollback:** do not ship a
half-migrated scheme; keep the old path until data is re-encrypted.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Same ciphertext for equal plaintext | ECB | AEAD mode |
| Password reset tokens guessable | `random` | `secrets.token_urlsafe` |
| Credentials crack in minutes | plain SHA-256 | Argon2id/scrypt/PBKDF2 |
| Works with curl, fails in app | `verify=False` hidden in a client | proper CA bundle |
| Key in git history | committed config | rotate, then store in a secret manager |
| Nonce reused | random nonce with a short space | counter or 96-bit random with care |

# 8. Real-world examples

```sh
python3 tools/crypto_lint.py scan app/
# app/auth.py:12: error: insecure-random - use `secrets` for tokens
# app/crypto.py:7: error: ecb-mode - ECB leaks plaintext structure
# app/client.py:30: error: tls-verify-off - certificate verification disabled
# app/legacy.py:4: warning: weak-hash - MD5/SHA-1 are unsuitable for security
```

Each finding is a one-line fix at the call site, and none requires changing the
protocol: `secrets.token_urlsafe(32)`, AES-GCM with a fresh nonce, a CA bundle,
SHA-256 or a password KDF where the hash is not a password.

# 9. Safety and reliability considerations

- A nonce/IV must never repeat under one key; AEAD failure is catastrophic.
- Rotate any key that touched source control, even in a private repo.
- Password KDF cost must be tuned to hardware and revisited as hardware improves.
- Constant-time comparison for MACs and tokens (`hmac.compare_digest`).
- Do not roll your own TLS, JWT validation, or key exchange.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a small service, the learner produces a scan with zero errors and a
  written parameter sheet.
- Standard test vectors pass for the chosen construction.

# 11. Sources and attribution

- Aumasson, *Serious Cryptography* — primitives and failure modes.
- NIST SP 800-57 — key management; SP 800-63B — password storage guidance.
- Python `hashlib` and `secrets` documentation — standard-library APIs used here.

# 12. Competency requirements for progression

- **L1:** use a vetted library correctly for one task.
- **L2:** choose constructions, parameters and audit misuse.
- **L3:** protocol threat modelling and key lifecycle design.
- **L4:** research or breakage with peer-reviewed impact.
