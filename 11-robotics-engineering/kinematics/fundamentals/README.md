# Fundamentals

## Forward kinematics (2-link planar)

```
x = l1 cos θ1 + l2 cos(θ1 + θ2)
y = l1 sin θ1 + l2 sin(θ1 + θ2)
```

FK is unique: one pose per joint tuple.

## Inverse kinematics

```
cos θ2 = (x² + y² − l1² − l2²) / (2 l1 l2)
θ1 = atan2(y, x) − atan2(l2 sin θ2, l1 + l2 cos θ2)
```

Two solutions for θ2 (elbow-up/down); zero if the cosine is outside [−1, 1].

## Workspace

Reachable annulus: `|l1 − l2| ≤ r ≤ l1 + l2`.

## Singularities

At full extension and at the inner boundary, small Cartesian moves need large
joint rates. Avoid commanding through them.

## Frames

Every equation assumes a frame convention. Draw it; the sign errors in robotics
are almost always frame errors.
