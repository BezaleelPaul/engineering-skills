# Procedure: application security review

1. Draw the trust boundaries and list entry points.
2. Write the top three abuses per entry point.
3. Scan the tree for secrets; rotate anything found.
4. Test object-level authorisation for every resource (A cannot read B's object).
5. Review each query, shell call and template for injection.
6. Check cookie flags, CSRF and CORS.
7. Audit dependencies; remove unused ones.
8. Record findings; add the scan and the authz tests to CI.

**Acceptance:** zero secrets, one authz test per resource, no string-built
queries/shell, dependencies audited.

**Stop:** a live secret is exposed -> rotate first.

**Rollback:** key rotation is not reversible; use dual-key acceptance during the
change.
