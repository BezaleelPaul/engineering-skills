# Fundamentals

## Build as a function

```
artifact = f(source, toolchain, dependencies, environment, inputs order)
```

Reproducible means the same inputs give a byte-identical artifact. Hermetic means
the build cannot read anything not declared as an input.

## Common non-determinism

| Source | Fix |
|---|---|
| timestamps embedded | `SOURCE_DATE_EPOCH`, strip |
| absolute paths | prefix maps, relative paths |
| hash-order traversal | sort inputs |
| build ids / UUIDs | deterministic seeds |
| locale/collation | `LC_ALL=C` |
| network fetch | vendor or prefetch |
| parallel scheduling | deterministic ordering |

## Pinning

- Container images by digest.
- CI actions by commit SHA.
- Dependencies by lockfile, not by range.
- Compiler and OS by exact version.

## Caching

Cache keys must be a hash of the *inputs*. A key containing the branch or
timestamp is a cache miss generator; a constant key serves stale output.

## Verification

Build twice in separate clean directories and compare content hashes. The tool
does exactly that, ignoring only documented volatile files such as logs.
