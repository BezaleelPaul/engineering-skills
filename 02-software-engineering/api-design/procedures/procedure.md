# Procedure: contract-first endpoint design

1. Write the resource model (nouns, identities, relationships).
2. Draft the OpenAPI document (JSON) before implementation.
3. Lint with `tools/api_lint.py --strict`.
4. Resolve errors: version, responses, duplicate parameters.
5. Resolve warnings: descriptions, error responses, request bodies, security.
6. Define pagination for every collection and idempotency for every write.
7. Implement; add a contract test against the spec.
8. Publish deprecation policy if the change is breaking.

**Acceptance:** `--strict` clean; one error envelope; pagination and idempotency
documented.

**Stop:** a breaking change without a migration path.

**Rollback:** additive rollback is safe; removing a field is not.
