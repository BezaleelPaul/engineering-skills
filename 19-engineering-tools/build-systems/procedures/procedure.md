# Procedure: prove a build reproducible

1. List inputs: source, toolchain, deps, env, build flags.
2. Pin toolchain and dependencies; commit the lockfile.
3. Build in two clean directories with the same inputs.
4. Compare: `tools/repro_check.py compare out-a out-b`.
5. Classify each difference: volatile output (ignore) or a real input leak (fix).
6. Fix and repeat until `REPRODUCIBLE`.
7. Add the comparison to CI.
8. Key caches on input hashes.

**Acceptance:** byte-identical artifacts; only documented volatile files ignored.

**Stop:** toolchain or base image unpinned.

**Rollback:** keep the last known-reproducible toolchain.
