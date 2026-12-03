# Fundamentals

## Lift

```
L = ½ ρ V² S CL = q S CL
```

`q` is dynamic pressure. Lift is linear in area and CL, quadratic in speed.

## Drag

```
CD = CD0 + CL² / (π AR e)
D = q S CD
```

`CD0` is parasite drag; the second term is induced drag, which falls with aspect
ratio `AR = b²/S` and span efficiency `e`.

## L/D

Maximum L/D occurs where parasite and induced drag are equal, at a specific CL.
Flying faster or slower costs range.

## Atmosphere

ISA troposphere:

```
T = 288.15 − 0.0065 h
p = 101325 (T/288.15)^5.256
ρ = p / (R T)
```

At 10 km, density is about a third of sea level.

## Stall

`CLmax` is the limit; beyond it the flow separates and lift falls. The margin is
the difference between the operating CL and CLmax.

## Compressibility

Near the critical Mach number, shock waves form and drag rises sharply. Sweep and
thin airfoils delay it.

## High lift

Flaps and slats raise CLmax for takeoff and landing; they also raise drag, which is
why they are retracted in cruise.

## Verification

A single point is not a polar. Measure `CD` across `CL` and compare with the model.
