# Fundamentals

## The loop

```
reproduce -> stabilise -> narrow -> hypothesise -> falsify -> fix -> regression test
```

Skipping straight to "fix" is the most expensive path, because a wrong fix feels
like progress.

## Reproduction

A bug you cannot reproduce is a rumour. Capture: command, input, environment
(versions, config), timing, and the data state. For intermittent bugs, increase
the iteration count or inject the suspected timing.

## Bisect

`git bisect start; git bisect bad; git bisect good <sha>` narrows a regression to
one commit in log(n) tests. It requires a deterministic pass/fail check — which
is itself worth building.

## Hypotheses

State them as predictions: "if the queue is full, latency rises before errors;
draining it should remove both." A hypothesis that cannot be wrong is not useful.

## Observability

| Signal | Answers |
|---|---|
| logs | what happened at this request |
| metrics | how often, how bad, since when |
| traces | where the time went across services |

Correlate by request id, not by timestamp guessing.

## Signatures

Normalise volatile parts (ids, numbers, addresses) to group variants. Frequency
then separates the systemic failure from the incidental one.
