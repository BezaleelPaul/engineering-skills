---
name: git-history-safety
description: Rewrite, rebase, revert and force-push Git history without losing work - pre-flight checks, backup refs, recovery of "lost" commits, and team-safe force-with-lease. Use before rebasing shared branches, squashing commits, recovering a bad reset or merge, or when a push is rejected for non-fast-forward.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

History rewriting is safe when you can always get back to the previous state.
This skill makes that guarantee explicit: snapshot, check, rewrite, verify, and
push with a lease. Taxonomy subdomain: `tool.git`.

# 2. Prerequisite knowledge

- Commits as immutable objects; branches and refs as pointers
- `HEAD`, detached HEAD, upstream tracking
- `git reflog` and `ORIG_HEAD`
- `se.version-control` (branching and collaboration basics)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Commit, branch, merge, and recover a deleted branch from `reflog` |
| 2 Intermediate | Rebase, squash and revert safely with backups and force-with-lease |
| 3 Advanced | Design branching/release policy for a team; recover from history corruption |
| 4 Expert | Build tooling or policy adopted across organisations |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/preflight.sh     repo/branch/working-tree check before risky operations
tests/test_preflight.py
```

Git 2.30+ (`--force-with-lease`, `--update-refs`). No other dependencies.

# 5. Engineering methodology

1. **Snapshot before rewriting.** A tag or branch ref costs nothing and makes
   every mistake reversible.
2. **Prefer the least destructive tool**: `revert` for shared history, `rebase`
   only for local or explicitly coordinated branches.
3. **Never force-push without a lease.** `--force-with-lease` refuses if someone
   else pushed in the meantime.
4. **Verify after rewriting** with `git log`, `git diff`, and the test suite.
5. **Tell the team** when a shared branch moves; a silent rewrite is an outage.

# 6. Practical implementation procedures

1. Check the repository state before touching history:

   ```sh
   bash tools/preflight.sh
   ```

   Exit 2 means fix the blocker first (detached HEAD, no upstream). Exit 1 means
   warnings — commit or stash before continuing.

2. Snapshot the current state:

   ```sh
   git branch backup/$(date +%Y%m%d-%H%M%S)
   ```

3. Do the rewrite (`git rebase -i origin/main`, `git commit --amend`, etc.).

4. Verify: `git log --oneline -10`, `git diff backup/<ts>` (should be empty if
   the tree is unchanged), and run the tests.

5. Push with a lease:

   ```sh
   git push --force-with-lease origin <branch>
   ```

6. Recover if anything is wrong:

   ```sh
   git reset --hard backup/<ts>      # or: git reset --hard ORIG_HEAD
   ```

**Acceptance:** `git diff backup/<ts>` is empty (or only the intended change),
tests pass, and the remote branch matches local after a leased push.

**Stop condition:** preflight exits 2, or the diff shows unexpected deletions —
stop and restore the backup. **Rollback:** `git reset --hard backup/<ts>`; the
backup branch is only deleted after the pushed state is verified.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "lost" commits after reset | reset moved the ref only | `git reflog`, then `git branch rescue <sha>` |
| Force-push rejected | branch protected | open a PR; do not disable protection |
| Someone's commits vanished | pushed without lease after their push | restore from reflog, ask them to re-push, add lease to policy |
| Rebase conflicts repeat | `rerere` off, same conflicts | `git config rerere.enabled true` |
| Detached HEAD commits orphaned | committed while detached | `git switch -c rescue` before switching away |
| `--force` overwrote a teammate | no lease, no coordination | never use plain `--force`; use `--force-with-lease` |

# 8. Real-world examples

Squashing three local commits before review:

```sh
bash tools/preflight.sh          # expect: status safe
git branch backup/20261203-1015
git rebase -i origin/main         # squash, reword
git diff backup/20261203-1015     # empty: same tree
git push --force-with-lease origin feature/login
```

If the diff is not empty, the rebase changed content — stop and inspect rather
than pushing.

# 9. Safety and reliability considerations

- `git reset --hard` and `git clean -fd` destroy uncommitted work: snapshot
  first and never run them in a directory you have not inspected.
- Shared branches (main, release/*) are rewrite-forbidden; use `revert`.
- Force-push only to branches you own or after explicit coordination.
- Keep backups for at least until CI passes on the rewritten branch.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a broken branch, the learner recovers it from `reflog` and proves the
  tree matches the pre-break state.
- The learner performs a rebase + leased push in a scratch repo with a backup
  branch, and shows an empty diff.

# 11. Sources and attribution

- *Pro Git*, 2nd ed. (Chacon & Straub) — refs, reflog and rewriting.
- Conventional Commits 1.0.0 — message structure used in the examples.
- Taxonomy: `tool.git`, prerequisite `se.version-control`.

# 12. Competency requirements for progression

- **L1:** commit, branch, and recover a deleted branch with `reflog`.
- **L2:** rebase/squash with a backup, verify, and leased-push.
- **L3:** set branching and recovery policy for a team, including protected
  branches and release tags.
- **L4:** build tooling or teach the practice at scale, with measured reduction
  in lost-work incidents.
