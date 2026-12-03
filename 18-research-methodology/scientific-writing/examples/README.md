# Example: a clean manuscript and a failing one

```sh
python3 tools/paper_check.py audit paper.md
# 0 error(s), 0 warning(s); abstract 120 words; 2 figure/table ref(s)
```

The draft has all seven required sections, a limitations paragraph, two figure
references and no absolutes.

## Failing variants

```sh
# missing Methods
# error methods missing or empty 'methods' section

# "This proves the design is revolutionary"
# warning claims unsupported absolute: 'proves'
# warning claims unsupported absolute: 'revolutionary'

# 20-word abstract
# warning abstract abstract is 20 words; typical is 100-350
```

Each warning is a reviewer comment that has not happened yet. Fixing them before
submission saves a revision round.

## What it cannot check

Whether the 12% improvement is real, whether the baseline is fair, or whether the
statistics are correct. It ensures the paper is *auditable*; the science is still
yours.
