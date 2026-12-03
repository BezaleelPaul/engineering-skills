# Fundamentals

## Choose by requirement

| Need | Use | Never |
|---|---|---|
| confidentiality + integrity | AES-GCM, ChaCha20-Poly1305 | ECB, raw CBC |
| password storage | Argon2id, scrypt, PBKDF2 (≥210k) | MD5, SHA-1, plain SHA-256 |
| message integrity | HMAC-SHA-256 | hash(secret ‖ message) |
| token generation | `secrets.token_urlsafe` | `random` |
| key exchange | TLS / Noise / libsodium | custom DH over a wire format |
| signatures | Ed25519 / ECDSA P-256 | textbook RSA |

## AEAD rules

- One key, unique nonce per message. Reuse breaks confidentiality and integrity.
- Never decrypt-then-verify; AEAD does both.
- Store the nonce with the ciphertext; it is not secret, only unique.

## Passwords

Passwords are not keys. They have low entropy, so a slow KDF with a per-user salt
is mandatory. Parameters are a moving target: benchmark on the deployment
hardware and record the numbers.

## Randomness

`random` is a PRNG seeded predictably; it is fine for simulations and dice, never
for tokens, keys or salts. `secrets` and `os.urandom` are the CSPRNG paths.

## TLS

Verification is the trust decision. Disabling it to "make it work" removes the
only defence against an active attacker. Install the corporate CA instead.

## Key handling

Keys belong in a secret manager or an HSM, loaded at runtime, rotated on a
schedule and immediately after any exposure. A key in git history is exposed even
if the commit is later deleted.
