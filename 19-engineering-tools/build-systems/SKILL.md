---
name: build-systems
description: Make builds reproducible and hermetic - pin toolchains, lock dependencies, control the environment, and diff two build outputs byte-for-byte. Use when a build works on one machine and not another, when artifacts cannot be trusted or cached, or when setting up CI for a new project.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A build is a function of its inputs. If the function is not deterministic and
hermetic, "it works on my machine" is the only guarantee you have. This skill
makes inputs explicit and verifies the output is identical across runs.

Taxonomy subdomain: `tool.build-systems` (prerequisite `sys.linux-administration`).

# 2. Prerequisite knowledge

- Compilers, linkers and package managers
- Environment variables and absolute paths
- Lockfiles and dependency resolution
- Artifact caching and content addressing

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build and run a project from a lockfile |
| 2 Intermediate | Pin toolchains, isolate the environment, verify byte-identical rebuilds |
| 3 Advanced | Hermetic cross-platform builds and supply-chain policy |
| 4 Expert | Build systems or reproducible-build methods adopted across projects |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/repro_check.py    compare two build trees by content hash
tests/test_repro_check.py
```

The comparison ignores timestamps by design and reports missing, extra and
differing files. It cannot tell you *why* they differ; that is the debugging step.

# 5. Engineering methodology

1. **Declare every input**: source, toolchain version, dependency lock, env.
2. **Pin to immutable identifiers** (image digest, action SHA, exact versions).
3. **Remove ambient state**: no reading from `$HOME`, no network at build time.
4. **Build twice in different directories** and compare hashes.
5. **Cache on input hashes**, never on wall-clock or branch name.

# 6. Practical implementation procedures

1. Write down the toolchain and dependency versions.
2. Ensure a lockfile is committed and CI installs from it.
3. Run two builds in separate clean directories:

   ```sh
   python3 tools/repro_check.py compare out-a out-b
   # 2 vs 3 file(s)
   #   only in right: build.log
   #   different:     lib/x.o
   # DIFFERENT
   ```

4. Fix each difference: timestamps embedded in artifacts, absolute paths,
   unordered file traversal, build ids, locale.
5. Re-run until `REPRODUCIBLE`.
6. Key caches on the lockfile/toolchain digest.
7. Record the comparison in CI so drift is caught.

**Acceptance:** two clean builds are byte-identical (ignoring documented
volatile files), and every input is pinned.

**Stop condition:** the toolchain itself is unpinned or fetched from a moving tag
— stop and pin before chasing artifact differences. **Rollback:** keep the last
known-reproducible toolchain; a "newer" compiler that breaks reproducibility is
not an upgrade without a decision.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| One object differs every build | build id or timestamp | strip/normalise it |
| Works in `~/dev`, fails in `/tmp` | absolute paths embedded | use relative paths / `-fdebug-prefix-map` |
| Different output order | directory traversal order | sort inputs |
| Cache never hits | key includes time or branch | key on content hash |
| CI installs newer deps | no lockfile | commit and use the lock |
| Build reads the network | implicit fetch | vendor or prefetch, then build offline |

# 8. Real-world examples

Two builds of the same commit:

```sh
python3 tools/repro_check.py compare out-a out-b
# only in right: build.log
# different:     lib/x.o
# DIFFERENT (exit 1)

python3 tools/repro_check.py compare out-a out-b --ignore "*.log"
# different: lib/x.o
# DIFFERENT
```

`build.log` is expected volatile output; `lib/x.o` is not. Investigating it usually
finds an embedded build id or a path. After normalising both, the comparison
returns `REPRODUCIBLE`.

# 9. Safety and reliability considerations

- Reproducibility is a supply-chain control: it lets you verify a released
  artifact matches the source.
- Do not "fix" differences by ignoring artifact files; ignore only documented
  volatile outputs.
- Network access during builds is an input you cannot pin.
- Keep the comparison in CI; manual checks decay.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a project, the learner produces two clean builds and a byte-identical
  comparison.
- A reviewer can rerun both builds and the comparison exactly.

# 11. Sources and attribution

- reproducible-builds.org — definitions, causes and practices.
- Bazel documentation — hermeticity and action inputs.
- Debian reproducible-builds project — practical normalisation techniques.

# 12. Competency requirements for progression

- **L1:** build from a lockfile reliably.
- **L2:** pin inputs and prove byte-identical rebuilds.
- **L3:** hermetic cross-platform builds and policy.
- **L4:** build-system or method adopted across projects.
