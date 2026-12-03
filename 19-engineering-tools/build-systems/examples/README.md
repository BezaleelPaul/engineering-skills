# Example: compare two builds

```sh
python3 tools/repro_check.py compare out-a out-b
# 2 vs 3 file(s)
#   only in right: build.log
#   different:     lib/x.o
# DIFFERENT
# exit 1
```

`build.log` is expected to differ; `lib/x.o` is not.

```sh
python3 tools/repro_check.py compare out-a out-b --ignore "*.log"
# different: lib/x.o
# DIFFERENT
```

After removing the embedded build path from `x.o`:

```sh
python3 tools/repro_check.py compare out-a out-b --ignore "*.log"
# 2 vs 2 file(s)
# REPRODUCIBLE
# exit 0
```

## What the diff proves

The two directories were built from the same source with the same pinned inputs.
Byte-identical output means no hidden input leaked into the artifact. That is the
property a release signature depends on.
