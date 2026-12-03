# References

- *Pro Git*, ch. 2 (Git basics), ch. 7 (rewriting history), ch. 10 (internals) —
  the canonical explanation of refs, reflog and object reachability.
- `git help reflog`, `git help reset`, `git help rebase` — authoritative
  behaviour, especially the `--force-with-lease` description.
- Conventional Commits — message conventions used in the examples.

## Verification

The tests in `tests/` create real repositories in temporary directories and
assert exit codes for clean, dirty and detached states. They do not touch your
working repo.
