# References

- OWASP ASVS — the checklist this skill compresses; use the full standard for a
  formal audit.
- OWASP Top 10 — the failure classes and their mitigations.
- NIST SSDF — secure development lifecycle practice.
- `se.api-design` — the contract being protected.
- `cs.cryptography` — primitives and key handling.

## Tool limits

`secrets_scan.py` finds known token formats and secret-looking assignments. It
cannot find business-logic flaws, authorisation gaps, or secrets encoded in an
unusual way. It is a tripwire, not an audit.
