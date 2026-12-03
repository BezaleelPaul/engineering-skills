# Fundamentals

## Bragg's law

```
nλ = 2d sin θ
```

For first order (`n=1`), `d = λ / (2 sin θ)`. Peaks occur at angles where the
path difference between planes is a whole wavelength.

## Cubic interplanar spacing

```
d_hkl = a / √(h² + k² + l²)
```

Combining with Bragg gives the predicted 2θ for a plane in a cubic phase:

```
2θ = 2 asin( λ / (2 d_hkl) )
```

## What each technique answers

| Technique | Question | Blind spot |
|---|---|---|
| XRD | phase, lattice parameter, strain | amorphous, minor phases |
| SEM | morphology, grain size | not composition alone |
| EDS | elemental composition | light elements, standards needed |
| DSC | transitions, crystallinity | small enthalpy changes |
| Optical | microstructure, inclusions | resolution limit |

## Sampling

A measurement is only as good as the sample: flat, clean, representative, and
prepared without introducing strain or contamination. Report the preparation.

## Detection limits

XRD typically detects a few percent of a secondary phase; EDS is worse for light
elements. "Not detected" is not "not present".

## Combining techniques

No single technique proves a phase. XRD + EDS + microscopy together support a
conclusion; each alone is a hypothesis.
