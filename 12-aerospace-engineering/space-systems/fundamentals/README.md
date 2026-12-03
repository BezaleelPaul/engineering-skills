# Fundamentals

## Rocket equation

```
Δv = Isp g0 ln(m0/mf)
```

The mass ratio grows exponentially with delta-v. Most of a launcher is propellant
because the logarithm is unforgiving.

## Circular orbit

```
v = √(μ/r),  T = 2π √(r³/μ)
```

For Earth, `μ = 398,600 km³/s²`. At 400 km, `v ≈ 7.67 km/s` and `T ≈ 92.4 min`.

## Hohmann transfer

Two impulsive burns at the apsides of an ellipse tangent to both circular orbits:

```
Δv1 = √(μ/r1)(√(2r2/(r1+r2)) − 1)
Δv2 = √(μ/r2)(1 − √(2r1/(r1+r2)))
```

The transfer time is half the ellipse period.

## Staging

Split the delta-v across stages to avoid carrying empty tanks. The optimal split
depends on structural coefficients and `Isp`.

## Losses

Gravity and drag losses add roughly 1.5–2 km/s to the orbital velocity for a launch
from Earth. A budget without them is optimistic by that much.

## Plane changes

Changing inclination costs `2v sin(Δi/2)` at the same radius, often more than the
altitude change. Combine burns where possible.

## Subsystems

Power (solar/battery), thermal (radiators/heaters), comms (link budget), attitude
control (momentum/reaction wheels) and structure. Each is a mass and power line in
the same budget.

## Disposal

Deorbit, graveyard orbit or passivation. It is a design requirement, not an
afterthought.
