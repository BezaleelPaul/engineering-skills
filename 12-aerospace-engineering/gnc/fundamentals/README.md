# Fundamentals

## Navigation

Estimate position, velocity and attitude from sensors: GNSS, INS, star trackers,
barometer, magnetometer. A Kalman filter fuses them; the innovation is the health
signal.

## Guidance

- **Proportional navigation**: `a = N Vc λ̇`. The command is proportional to the
  line-of-sight rate; `N` typically 3–5.
- **Lead/pursuit**: aim ahead of the target for a collision triangle.
- **Waypoint**: follow a path with cross-track correction.

## Control

An inner loop tracks attitude or acceleration commands; an outer loop tracks the
guidance. Separating the time scales keeps the design stable.

## Saturation and limits

A guidance command the vehicle cannot achieve is a miss. Check acceleration, angle
of attack and structural limits against the command.

## Estimation and control coupling

A noisy estimate passed to a high-gain controller produces oscillation. Filter
bandwidth and control bandwidth must be chosen together.

## Fault detection

Residual monitoring, voting with redundant sensors, and a defined reversion mode.
Without detection, a failed sensor is trusted until impact.

## Verification

6-DOF simulation with sensor models, then flight test with safety boundaries.
