# References

- reproducible-builds.org — definitions, causes and verification practice.
- Bazel documentation — hermetic actions and input declaration.
- Debian Reproducible Builds — concrete normalisation recipes.
- `tool.git` / `git-history-safety` — pinning source revisions.

## Tool limits

`repro_check.py` compares two output trees. It does not build, sandbox, or detect
*why* files differ. It also cannot see inputs read and discarded during the build
— hermeticity needs a sandbox or strace-style audit.
