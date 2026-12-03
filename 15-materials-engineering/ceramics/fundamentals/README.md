# Fundamentals

## Brittle failure

Ceramics have high strength in compression and low toughness in tension. Failure
starts at the largest flaw, so the measured strength is a distribution, not a
property.

## Two-parameter Weibull

```
Pf = 1 − exp(−(σ/σ0)^m)
```

- `σ0`: characteristic strength, where `Pf = 63.2%`.
- `m`: Weibull modulus, the spread. High `m` means a narrow distribution.

```
σ_required = σ0 (−ln R)^(1/m)
```

## Size effect

A larger stressed volume has more chance of containing a critical flaw:

```
σ2 = σ1 (V1/V2)^(1/m)
```

With `m = 10`, a 10× volume increase lowers the allowable stress by about 20%. That
is why a coupon test does not certify a large part.

## Thermal shock

```
R = σf (1 − ν) / (E α)
```

`R` is the temperature difference the material can survive in a severe quench. A
higher strength or lower modulus/expansion raises it; a fast quench on a thick part
can exceed it even when steady-state stresses are fine.

## Proof testing

Apply a stress above the service stress to every part. It screens parts with flaws
larger than the proof stress corresponds to. It does not screen slow crack growth,
and it can damage parts that survive.

## Subcritical crack growth

Under sustained load in a corrosive environment, a crack can grow below the
short-term strength. Static fatigue is why a part that passed a proof test can fail
a year later.

## Design rules

- Prefer compression and uniform tension to bending.
- Avoid tensile stress concentrations at holes and corners.
- Use thin sections where thermal gradients are severe.
- Keep the Weibull data with the batch and the process.
