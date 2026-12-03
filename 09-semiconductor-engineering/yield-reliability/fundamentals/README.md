# Fundamentals

## Defect-limited yield

`D` defects per cm², `A` die area in cm², `DA` the expected defects per die:

| Model | Yield | Character |
|---|---|---|
| Poisson | e^(−DA) | random, uniform |
| Murphy | ((1−e^(−DA))/DA)² | clustered |
| Seeds | 1/(1+DA) | simple, clustered |

The models diverge at high `DA`; that spread is the model uncertainty.

## Critical area

Not every defect kills a die. Critical area weights the layout by the defect size
distribution, which is why a denser design can yield better than a sparse one with
the same `D`.

## Redundancy

Spare rows/columns and repair raise memory yield. The gain is the probability that
the number of defects is within the repair capacity — compute it with the Poisson
distribution, not a rule of thumb.

## Infant mortality

Early failures follow a decreasing hazard. Burn-in screens them, but the better
answer is to remove the cause; burn-in costs time and can consume life.

## Wear-out

Increasing hazard after a life. Solder fatigue, electromigration and oxide
breakdown are wear-out mechanisms with physics-based models.

## Arrhenius

```
AF = exp((Ea/k)(1/T_use − 1/T_stress))
```

Valid only for thermally activated mechanisms with a known `Ea`. Voltage, humidity
and cycling need their own models.

## FIT

One FIT is one failure per 10⁹ device-hours. Report the confidence interval and the
conditions; a point estimate from a small sample is not a life claim.

## Qualification

Temperature cycling, damp heat, high-temperature operating life and ESD. The
mission profile decides the durations.
