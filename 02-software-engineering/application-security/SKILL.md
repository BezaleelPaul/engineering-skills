---
name: application-security
description: Review an application for the failures that actually get exploited - authorisation gaps, injection, secret exposure, unsafe dependencies and missing threat models, with a runnable secret scanner. Use when adding auth, handling uploads or user input, shipping a service, or preparing a security review.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Application security is mostly a set of concrete omissions: a missing
authorisation check, a secret in a config file, an input trusted at a boundary.
This skill gives a short review that finds them and refuses to treat "we have
auth" as a control.

Taxonomy subdomain: `se.application-security` (prerequisites `se.api-design`,
`cs.cryptography`).

# 2. Prerequisite knowledge

- Authentication vs authorisation
- Trust boundaries and input validation
- SQL/command/template injection
- HTTPS, cookies, CSRF, CORS
- Dependency and supply-chain risk

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Avoid obvious injection and hard-coded secrets; hash passwords |
| 2 Intermediate | Threat-model a feature; enforce object-level authorisation; scan for secrets |
| 3 Advanced | Multi-tenant isolation, authorisation-bypass audits, vulnerability response |
| 4 Expert | Discover new vulnerability classes or build security tooling with measured impact |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/secrets_scan.py    private keys, token formats, generic secret assignments
tests/test_secrets_scan.py
```

Scanning is necessary, not sufficient. Pair with a threat model, an
authorisation test per resource, and `pip-audit`/`npm audit` for dependencies.

# 5. Engineering methodology

1. **Draw the trust boundary.** Browser, API, worker and database see different
   inputs; mark where untrusted data enters.
2. **Authorise at the object**, not the route: "can this user read *this* order?"
3. **Validate at the boundary**, encode at the sink (SQL parameters, HTML
   escaping, safe deserialisation).
4. **Keep secrets out of code and logs**; rotate anything exposed.
5. **Assume dependencies are hostile**: pin, audit, and remove what you don't use.

# 6. Practical implementation procedures

1. Write the threat model: assets, entry points, actors, and the top three
   abuses for each entry point.
2. Scan for committed secrets:

   ```sh
   python3 tools/secrets_scan.py scan . --exclude node_modules
   ```

3. Add an authorisation test per resource: user A must not read user B's object.
4. Review every query and shell call for parameterisation.
5. Check cookie flags (`HttpOnly`, `Secure`, `SameSite`) and CSRF strategy.
6. Audit dependencies; remove unused packages.
7. Record findings and fixes; add the scan to CI.

**Acceptance:** zero secret findings, an authorisation test per resource, no
string-built SQL/shell, dependencies audited.

**Stop condition:** a secret reached a public surface — stop and rotate before
anything else. **Rollback:** rotating a key is not rollback-safe; plan dual-key
acceptance during the change.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Any logged-in user reads any record | route-level auth only | object-level check |
| Admin endpoint reachable by a normal user | role check in the UI | server-side role check |
| Token in URL/logs | convenience | header + redaction |
| `verify=False` in a client | TLS workaround | CA bundle |
| SQL injection | string concatenation | parameterised queries |
| Old vulnerable dependency | no audit | pin + update + remove |

# 8. Real-world examples

```sh
python3 tools/secrets_scan.py scan .
# src/config.py:12: generic-secret - hard-coded secret-looking value
# deploy/key.pem:1: private-key - private key material committed
```

The fix is two-part: move the value to a secret manager and **rotate it**, because
committing then deleting does not remove it from history or from any clone.

## Authorisation test shape

```python
def test_user_cannot_read_another_users_order(client, user_a, user_b, order_b):
    client.login(user_a)
    assert client.get(f"/orders/{order_b.id}").status_code == 404
```

404 rather than 403 avoids confirming that the object exists.

# 9. Safety and reliability considerations

- Rotate, don't just delete: history, forks, CI logs and backups persist.
- Redact secrets from error reporting and tracing.
- Authorisation failures should fail closed; a missing check must deny.
- Security fixes ship fast and quietly; do not disclose details before users can
  update.
- Keep a dependency inventory; unknown dependencies are unpatched dependencies.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a small service, the learner produces a threat model, a clean secret
  scan, and one authorisation test per resource.
- A reviewer can point to the trust boundary and the check at each crossing.

# 11. Sources and attribution

- OWASP ASVS — the verification requirements referenced by the checklist.
- OWASP Top 10 — the failure classes this skill targets.
- NIST SSDF — secure development practice.
- `cs.cryptography` — primitives and key handling for the same code.

# 12. Competency requirements for progression

- **L1:** avoid the classic injection and secret mistakes.
- **L2:** threat-model, enforce object authorisation, scan and audit.
- **L3:** multi-tenant isolation and vulnerability response.
- **L4:** new vulnerability research or tooling with measured impact.
