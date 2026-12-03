# Fundamentals

## The pipeline

```
commit -> build once -> test -> artifact -> deploy to staging -> verify -> promote -> production
```

Build once and promote the same artifact. Rebuilding per environment changes the
thing you tested.

## Pinning

- Actions: full commit SHA, not `@v4`.
- Base images: digest, not `:latest`.
- Dependencies: lockfile committed; install from it in CI.

## Secrets

Platform secret stores only. Never in YAML values, `echo`, or build args that
land in image layers. Rotate anything that was ever printed.

## Environments and approvals

Production deploys require an environment with reviewers and scoped credentials.
A pull request from a fork must not receive secrets; avoid `pull_request_target`
with untrusted code.

## Caching

Key on a lockfile hash. A constant key serves stale dependencies forever; a
branch key fragments the cache. Measure hit rate, not just presence.

## Delivery metrics

| Metric | Question |
|---|---|
| lead time | commit → production |
| change failure rate | deploys that need a fix |
| recovery time | time to restore service |
| deploy frequency | how often safely |

## Rollback

Keep the last N artifacts deployable and make redeploy one command. A rollback
path that depends on the forward pipeline is not a rollback.
