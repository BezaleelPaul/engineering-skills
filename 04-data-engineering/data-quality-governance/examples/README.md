# Example: the job was green and the data was wrong

```sh
python3 tools/dq.py schema --expected "id:int,name:str" --actual "id:int"
# INCOMPATIBLE
#   missing: name
```

A breaking change, caught before deploy. Without the check, the pipeline succeeds
and writes NULLs into `name`, and the failure surfaces on a customer page.

```sh
python3 tools/dq.py volume --rows 500 --expected 1000 --tolerance 0.2
# rows 500  deviation -50.0%  OUT OF BAND
```

A filter change halved the data. The exit code was zero. The row count is the only
signal, and it needs a band rather than a threshold: too many rows is also a bug.

```sh
python3 tools/dq.py freshness --updated 2026-12-03T09:00:00 \
  --now 2026-12-03T12:00:00 --sla-hours 3
# age 3.00h  SLA 3h  fresh
```

Exactly at the SLA passes. One minute later it does not. That is why the SLA is a
number in the contract, not a feeling in the incident review.

## The check that would have helped

A null-rate check on `name` would have caught the schema change even if it arrived
through a different path. Three checks are not a quality suite, but they cover the
three failures that look like success: missing columns, missing rows and stale
data.
