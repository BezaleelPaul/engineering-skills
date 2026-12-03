# Fundamentals

## Refs are pointers

A branch is a file containing a commit SHA. Rewriting history creates new
commits and moves the pointer; the old commits still exist until garbage
collection. That is why recovery is almost always possible.

```
HEAD -> main -> c3 -> c2 -> c1
```

`git reset --hard c1` moves `main` to c1; c2 and c3 become unreachable but remain
in the object database, discoverable via `reflog` for ~90 days.

## Reflog and ORIG_HEAD

- `git reflog` — every position HEAD has held, with the operation that caused it.
- `ORIG_HEAD` — the position before the last risky operation (merge, rebase,
  reset).
- `git fsck --lost-found` — last resort for unreachable commits.

## Revert vs reset vs rebase

| Command | Rewrites history | Use for |
|---|---|---|
| `git revert` | no (adds a commit) | shared branches |
| `git reset` | yes (moves ref) | local, unpublished work |
| `git rebase` | yes (new commits) | local branch cleanup |
| `git commit --amend` | yes | fixing the last commit before push |

## Leases

`--force-with-lease` sends the expected remote SHA. If the remote moved, the push
fails instead of deleting someone else's work. Plain `--force` has no such check.

## Protected branches

Server-side protection is the real guarantee. Rewriting policy cannot substitute
for it; enable protection on main and release branches.
