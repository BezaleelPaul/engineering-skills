# Fundamentals

## The two requirements

| Requirement | Question | Example |
|---|---|---|
| emissions | how much does it radiate/conduct? | CISPR 32 limits |
| immunity | how much can it survive? | IEC 61000-4 tests |

A product must satisfy both; passing emissions says nothing about immunity.

## Decibels

```
dB = 20 log10(V2/V1)     (voltage or field)
dB = 10 log10(P2/P1)     (power)
```

An increase of 6 dB is roughly a factor of two in voltage. That is why a 6 dB
design margin is not conservative paranoia: it is one doubling.

## LC low-pass

```
fc = 1 / (2π√(LC))
```

A second-order filter falls at 40 dB/decade above the corner; a first-order at
20 dB/decade. Choose the order from the attenuation needed and how far above the
corner the offending harmonic sits.

## Common mode versus differential

Differential current flows out and back on a pair. Common-mode current flows on
both conductors and returns through the ground or chassis — and a cable becomes an
antenna. Most radiated failures at low frequency are common mode, which is why
ferrites and chokes help where a differential filter does not.

## Grounding and return paths

Current returns along the path of least impedance, which at high frequency is the
path of least inductance: directly under the trace. A split or detour in the return
path creates a loop antenna.

## Distance

Far-field field strength falls as `1/d`:

```
E(d2) = E(d1) + 20 log10(d1/d2)
```

A 3 m measurement is 10.5 dB higher than the same source at 10 m. Comparing the
two without conversion is a factor-of-three error.

## Margin

Design to the limit minus the measurement uncertainty and the production spread.
A 0 dB margin passes on the day and fails on a different unit.
