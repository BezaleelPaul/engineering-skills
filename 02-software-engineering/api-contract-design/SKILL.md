---
name: api-contract-design
description: Design and review API contracts that survive change - resource modelling, versioning, error shapes, pagination, idempotency and auth, checked with a runnable OpenAPI linter. Use when adding an endpoint, designing a public API, reviewing a spec before implementation, or fixing inconsistent error and pagination behaviour.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An API is a contract with clients you cannot see. This skill makes the contract
explicit and checks the mechanical parts (responses, errors, versioning) before
implementation.

Taxonomy subdomain: `se.api-design` (prerequisite `se.architecture`).

# 2. Prerequisite knowledge

- HTTP methods, status codes, headers
- REST resource modelling vs RPC style
- JSON schema basics
- Authentication and authorisation (`se.application-security`)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Expose an endpoint with clear inputs, outputs and error cases |
| 2 Intermediate | Design a versioned contract with consistent errors and pagination; lint it |
| 3 Advanced | Evolve contracts without breaking clients; choose sync/async boundaries |
| 4 Expert | Define interface standards adopted beyond one product |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/api_lint.py    OpenAPI 3 / Swagger 2 JSON checks
tests/test_api_lint.py
```

The linter checks structure, not semantics: it cannot tell whether a schema is
correct, only whether the contract is complete enough to implement.

# 5. Engineering methodology

1. **Model resources before verbs.** A noun with a stable identity beats
   `/doThing`; RPC is fine when the operation is genuinely not a resource.
2. **Errors are part of the contract**: one envelope, stable codes, no stack
   traces.
3. **Paginate every collection** from day one; retrofitting is a breaking change.
4. **Make writes idempotent** where retries are possible (`Idempotency-Key`).
5. **Version deliberately**: additive changes first; a new major only for real
   breaks.

# 6. Practical implementation procedures

1. Write the spec (OpenAPI JSON) before code.
2. Lint it:

   ```sh
   python3 tools/api_lint.py spec.json --strict
   ```

3. Fix errors (version, responses), then warnings (error response, description,
   security scheme, request body).
4. Define the error envelope once and reuse it.
5. Choose pagination (`cursor` for large/ordered data; `limit/offset` only for
   small, stable sets).
6. Document idempotency and rate limits.
7. Implement, then verify the running service against the spec.

**Acceptance:** `--strict` clean, one error envelope, every collection paginated,
every write's retry semantics documented.

**Stop condition:** a required change breaks existing clients — stop and design a
version/expansion path. **Rollback:** additive changes only; revert before
clients depend on a new field.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Client breaks on a new field | removed/renamed field | additive only; deprecate first |
| Different errors per endpoint | ad-hoc responses | one envelope + registry of codes |
| `limit/offset` on fast-changing data | skipped rows | cursor pagination |
| Duplicate charge on retry | non-idempotent POST | idempotency key |
| Auth checked only in the UI | trust boundary confusion | authorise on the server per resource |
| Spec drifts from code | generated once | lint + contract test in CI |

# 8. Real-world examples

A spec with no version and a duplicated query parameter:

```sh
python3 tools/api_lint.py spec.json --strict
# errors=2 warnings=3
#   error  info            missing API version
#   error  GET /items      duplicate parameter 'q' in 'query'
#   warning GET /items     no 4xx/default error response
```

The fixes are contract-level: add `info.version`, remove the duplicate,
document the error envelope. None require writing the endpoint twice.

# 9. Safety and reliability considerations

- Never put secrets or internal identifiers in responses.
- Authorise every object access on the server; an unguessable ID is not
  authorisation.
- Rate-limit and bound payload sizes; an unbounded list endpoint is a DoS vector.
- Deprecate with dates and headers, not silence.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a spec, the learner reaches `--strict` clean and states the error
  envelope and pagination strategy.
- A contract test exercises the implementation against the spec.

# 11. Sources and attribution

- Google API Design Guide — resource naming, errors, versioning.
- OpenAPI Specification 3.0 — the document format linted here.
- Stripe API reference — practical idempotency and pagination patterns.

# 12. Competency requirements for progression

- **L1:** expose one well-formed endpoint.
- **L2:** design, lint and document a versioned contract.
- **L3:** evolve without breaking clients; choose sync/async boundaries.
- **L4:** define standards adopted by other teams.
