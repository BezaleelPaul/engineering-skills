# Procedure: pipeline review

1. Lint: `tools/pipeline_lint.py <workflow> --strict`.
2. Confirm one build artifact is promoted, not rebuilt per environment.
3. Pin actions to SHAs and images to digests.
4. Move secrets to the platform store; remove plaintext.
5. Add `timeout-minutes` to every job.
6. Protect the deploy environment; require review for production.
7. Exercise rollback once and time it.
8. Record lead time and failure rate.

**Acceptance:** strict-clean, protected deploy, rollback tested, artifact
immutable.

**Stop:** secrets reachable from fork PRs.

**Rollback:** redeploy the previous artifact; if impossible, that is the fix.
