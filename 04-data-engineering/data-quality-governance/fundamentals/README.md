# Fundamentals

## Data contract

A contract states, for one dataset:

- schema and types
- semantics and grain
- freshness SLA and volume expectation
- owner and escalation path
- compatibility policy

A contract without a test is documentation; a test without an owner is an alert
nobody answers.

## Schema compatibility

| Change | Classification |
|---|---|
| add a nullable column | additive, usually compatible |
| remove a column | breaking |
| change a type | breaking |
| rename a column | breaking unless aliased |

**Backward compatible**: new readers can read old data. **Forward compatible**:
old readers can read new data. Choose which the consumers need.

## Freshness

```
age = now − newest_update
fresh ⇔ 0 ≤ age ≤ SLA
```

A future timestamp is also a failure (clock or time-zone bug), which is why the
check is a band, not a threshold.

## Volume

```
deviation = (rows − expected) / expected
ok ⇔ |deviation| ≤ tolerance
```

A band catches the silent filter, the upstream outage and the duplicate load —
three failures with the same symptom and different causes.

## Other checks

- **Null rate** per column against a threshold.
- **Uniqueness** of the declared key.
- **Range** and accepted values.
- **Referential integrity** to the parent dataset.
- **Distribution drift** against the reference (see `ai.mlops` PSI).

## Ownership and lineage

Ownership makes the alert actionable. Lineage makes the blast radius visible. Both
are metadata, and both decay unless they are part of the change process.

## Access and privacy

Least privilege, purpose limitation, retention and deletion. A table copied for a
one-off analysis is still personal data.

## Incident response

A data incident needs: detection, containment (stop publishing), impact assessment
via lineage, correction, and a postmortem. "We fixed the job" is not the whole of
it.
