# Example: triage before theorising

```log
INFO starting service
ERROR request failed for order 1234 path=/api/orders/1234
INFO retrying
ERROR request failed for order 5678 path=/api/orders/5678
FATAL database connection refused at 10.0.0.5:5432
ERROR request failed for order 9012 path=/api/orders/9012
```

```sh
python3 tools/log_triage.py scan app.log
# 4 error line(s), 2 signature(s)
#   x3  lines 2-6  ERROR request failed for order <n> path=<path>
#   x1  lines 5-5  FATAL database connection refused at <ip>:<n>
```

Reading: one database failure at line 5, and three request failures spanning
lines 2-6. The FATAL sits in the middle; the requests before and after it failing
in the same way points at the database as the cause, not at three separate order
bugs.

## Hypothesis and falsification

Hypothesis: "the connection pool is exhausted at 10.0.0.5, so requests fail until
the process restarts." Falsified if: the pool has free connections during the
window, or if requests fail with the database reachable.

## After the fix

Add a regression test that fails when the pool is exhausted (inject a
connection-hold), not just a test that the order endpoint returns 200.
