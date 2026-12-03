# Procedure: safe history rewrite

1. Run `bash tools/preflight.sh`; stop on exit 2, resolve warnings on exit 1.
2. Create a backup ref: `git branch backup/$(date +%Y%m%d-%H%M%S)`.
3. Note the current SHA: `git rev-parse HEAD`.
4. Perform the rewrite on a local branch only.
5. Verify the tree is unchanged: `git diff backup/<ts>` (empty unless intended).
6. Run tests and `git log --oneline -10`; check messages and order.
7. Push with `--force-with-lease`; if rejected, fetch and re-evaluate.
8. Keep the backup branch until CI is green; then delete it.

**Acceptance:** empty diff against the backup, tests pass, remote matches local.

**Stop:** preflight blocked, unexpected diff, or rejected lease.

**Rollback:** `git reset --hard backup/<ts>` and re-push with lease.
