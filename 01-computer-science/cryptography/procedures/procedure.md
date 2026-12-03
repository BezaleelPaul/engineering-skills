# Procedure: choose and audit a construction

1. Write the requirement (confidentiality, integrity, authentication, password
   storage, token).
2. Select from the vetted table; record algorithm, mode, key size, nonce
   strategy, KDF parameters.
3. Implement with the library's high-level API.
4. Scan the change with `tools/crypto_lint.py`; fix errors.
5. Verify with official test vectors.
6. Document rotation and nonce uniqueness.
7. Add the scan to CI for changed files.

**Acceptance:** zero scan errors, parameter sheet written, vectors pass.

**Stop:** custom construction or nonce-reuse trade-off -> cryptographic review.

**Rollback:** keep the old scheme until data is migrated; never dual-write
plaintext.
