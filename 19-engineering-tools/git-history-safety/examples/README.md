# Example: recovering a bad reset

```sh
git reflog --oneline | head
# 9f2c1ab HEAD@{0}: reset: moving to HEAD~3
# 41d0e77 HEAD@{1}: commit: add retry budget
```

The commits still exist. Restore them:

```sh
git branch rescue 41d0e77
git switch rescue
git diff main            # inspect what was about to be lost
```

Then decide: merge `rescue` back, or cherry-pick the commits you actually
wanted.

## Example: preflight output on a dirty branch

```
branch:   feature/login
status:   warn
dirty:    2 path(s)
stashes:  0
upstream: origin/feature/login
  - 2 uncommitted path(s): commit or stash before rebase
  - 1 commit(s) behind origin/feature/login: rebase onto it first
```

Exit code 1: warnings, safe to proceed only after committing or stashing.
