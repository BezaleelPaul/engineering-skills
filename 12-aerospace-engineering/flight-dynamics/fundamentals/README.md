# Fundamentals

## Force balance

```
level:   L = W,  T = D
climb:   L = W cos γ,  T = D + W sin γ
turn:    L cos φ = W,  L sin φ = m V²/R
```

The component of lift in the turn provides centripetal force; the vertical component
still carries the weight.

## Climb

```
ROC = (T − D) V / W
```

Excess power per unit weight. Climb is a power problem, not a thrust-only problem.

## Load factor and turn

```
n = 1 / cos φ
R = V² / (g √(n² − 1))
```

At 60° bank, `n = 2` and the radius is 589 m at 100 m/s.

## Stall speed

```
Vs = √(2 W / (ρ S CLmax))
```

In a turn the effective weight is `nW`, so `Vs` rises by `√n`. A 60° turn raises the
stall speed by 41%.

## Envelope

The V-n diagram bounds speed and load factor. Gust and manoeuvre lines, plus the
stall line, define what the structure and the wing allow.

## Stability

Static stability returns to trim after a disturbance; dynamic stability converges
over time. Short-period and phugoid modes have different time scales.

## Control

Elevator, aileron, rudder and throttle. Control authority must cover the worst
condition, including an engine failure or a gust.

## Simulation

A 6-DOF model with derivatives is the design tool; the point-mass performance above
is the sanity check.
