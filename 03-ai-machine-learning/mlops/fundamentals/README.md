# Fundamentals

## The versioned artifact

A model is reproducible only if four things are pinned together:

```
data snapshot + preprocessing + code + trained weights
```

A tag on the weights alone reproduces a file, not a result. Store the metrics with
the artifact so the gate can compare against them.

## CI gate

```
train → evaluate on held-out → compare to production baseline → build → deploy
```

The gate fails on a metric regression or a latency overrun. "It trains" is not a
gate; "it beats the running model on the agreed metric" is.

## Rollout stages

| Stage | Traffic | Purpose |
|---|---|---|
| shadow | 0% (logged) | compare predictions safely |
| canary | 1–5% | detect live regressions |
| full | 100% | normal operation |

Each stage needs a pre-registered trigger and an owner.

## Drift

- **Data drift**: input distribution changes.
- **Concept drift**: the input→output relationship changes.
- **Label drift**: the base rate changes.

PSI measures the first on binned values:

```
PSI = Σ (a_i − e_i) ln(a_i / e_i)
```

Bands: <0.10 stable, 0.10–0.25 monitor, >0.25 drift. The bands are conventions,
not laws; set them with the cost of a false alarm.

## Why inputs first

Labels arrive late or never. Input drift is observable immediately and often
precedes accuracy loss, which makes it the cheapest early warning.

## Retraining policy

Trigger on drift or measured performance, not on a calendar. A weekly retrain on
unchanged data is cost without evidence; a yearly retrain through drift is
neglect.

## Rollback

Deploy immutable artifacts by tag. Rollback is a redeploy of the previous tag, not
a rebuild, because a rebuild is a new artifact with new risk.
