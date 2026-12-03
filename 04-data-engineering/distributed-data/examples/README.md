# Example: majority versus cheap quorums

```sh
python3 tools/quorum.py check --replicas 3 --read 2 --write 2
# R+W-N +1  strong yes
# tolerated failures 1  (read 1, write 1)
```

Three replicas, two acknowledgements for each operation. Every read set intersects
every write set, and one node can fail for both. This is the default for a reason.

```sh
python3 tools/quorum.py check --replicas 5 --read 2 --write 2
# R+W-N -1  strong no
```

Two of five is cheaper and more available, and it can miss the latest write. For a
social feed that is fine; for a balance it is a bug that will be discovered by an
auditor.

## The arithmetic in one table

| N | R | W | Overlap | Tolerated | Strong |
|---|---|---|---|---|---|
| 3 | 2 | 2 | +1 | 1 | yes |
| 3 | 1 | 3 | +1 | 0 | yes |
| 5 | 3 | 3 | +1 | 2 | yes |
| 5 | 2 | 2 | −1 | 3 | no |

The last row is not a mistake in the table; it is a different product decision.

## What the table hides

Sloppy quorums, hinted handoff and read repair can return stale data even when the
arithmetic says strong, if a write went to a fallback node outside the home set.
The configuration is necessary, not sufficient; the partition test is the evidence.
