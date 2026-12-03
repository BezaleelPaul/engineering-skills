# Example: why the plan changed

```sh
python3 tools/cost.py join --left 10 --right 1000000 --selectivity 0.001 --index
# nested  cost 199,326
# hash    cost 1,000,010
# merge   cost 20,931,612
# cheapest nested  rows 10,000.0
```

A 10-row dimension probing a million-row fact with an index is cheapest as a
nested loop. The same query against a 100,000-row dimension flips to a hash join,
because the index probe is paid 100,000 times.

## The numbers behind it

| Method | Formula | Here |
|---|---|---|
| nested + index | left + matched·log₂(right) | 10 + 10,000×19.9 |
| hash | left + right | 1,000,010 |
| sort-merge | n log n + m log m + n + m | 20.9M |

The SQL did not change. The statistics and the size did, and the plan followed.

## The correctness bug next door

```sql
-- returns 0 rows if any s.y is NULL
SELECT * FROM t WHERE x NOT IN (SELECT y FROM s);

-- returns what people meant
SELECT * FROM t WHERE NOT EXISTS (SELECT 1 FROM s WHERE s.y = t.x);
```

Both are "not in the other table". Only one survives a NULL. That is the kind of
bug that a fast query hides and a plan review does not catch — which is why the
row set is checked before the timing.
