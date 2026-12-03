# Fundamentals

## PID

```
u = Kp·e + Ki∫e dt + Kd·de/dt
```

- P: responds to present error, leaves offset on a type-0 plant.
- I: removes offset, can wind up and oscillate.
- D: anticipates, amplifies noise.

## First-order plant

```
τ dx/dt = −x + K u
```

Step response reaches 63% in `τ`; steady state with P control is
`K·Kp/(1 + K·Kp)` of the setpoint, so the offset is `1/(1 + K·Kp)`.

## Metrics

Overshoot, settling time (2% band), steady-state error, peak actuator demand.

## Saturation

Actuators have limits. When the controller asks for more, the integral keeps
accumulating unless clamped — that is windup.

## Discretisation

`dt` must be small relative to `τ`. At `dt ≈ τ/5`, the discrete loop is already
coarse and may oscillate where the continuous one would not.
