# Fundamentals

## Joint torque

```
T_joint = F × r
T_motor = T_joint / (N × η)
```

`N` is the gear ratio, `η` the efficiency. Efficiency is not optional: 90% at 10:1
is the difference between 1.00 and 1.11 N·m.

## Reflected inertia

```
J_reflected = J_load / N²
```

Gearing divides inertia by the square of the ratio. A 10:1 gearbox makes a large
load look 100× smaller to the motor — which is why high-ratio joints are stiff and
low-ratio joints are back-drivable.

## RMS torque

```
T_rms = sqrt( Σ T_i² t_i / Σ t_i )
```

This is the thermally equivalent torque. Motors heat with current squared, so the
RMS over the cycle decides the temperature; the peak decides saturation.

## Peak torque

The largest instantaneous demand, including acceleration and shock. It must be
below the motor's peak and the gearbox's peak rating.

## Speed

```
ω_motor = ω_joint × N
```

Check the motor's base speed: above it, torque falls with field weakening (or the
drive limits current). A ratio chosen for torque can over-speed the motor.

## Power

```
P = T × ω
```

Compare with the rated mechanical power and the drive's continuous current.

## Back-drivability

A low ratio and high efficiency make a joint easy to move by hand — desirable for
collaboration, dangerous for a gravity-loaded arm. The gearbox, brake and control
mode decide this, not the motor alone.
