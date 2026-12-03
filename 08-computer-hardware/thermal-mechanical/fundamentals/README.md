# Fundamentals

## Thermal resistance network

```
Tj = Ta + P × (Rjc + Rcs + Rsa)
```

- `Rjc`: junction to case, from the datasheet.
- `Rcs`: case to sink, set by the interface material and mounting force.
- `Rsa`: sink to ambient, set by the sink and the airflow.

## Heat sink

`Rsa` falls with surface area, airflow and fin efficiency. A datasheet value is
quoted at a specific airflow; using it at natural convection overstates cooling.

## Interface material

A thin, high-conductivity layer is the goal. Too much paste adds resistance; too
little leaves voids. Mounting force and flatness matter as much as the material.

## Airflow

Forced convection is many times better than natural. Pressure drop through the
enclosure decides the actual flow, which decides the actual `Rsa`.

## Radiation

Small at low temperature, non-negligible for hot surfaces in still air. Treat it
as a bonus unless the design depends on it.

## Thermal cycling

Repeated heating and cooling fatigue solder joints and interfaces because materials
expand differently:

```
ΔL = α × L × ΔT
```

A large CTE mismatch over many cycles cracks joints — the mechanical half of the
thermal design.

## Transient

Thermal mass delays the rise; a short burst can exceed the steady-state power
without exceeding the steady-state temperature. The datasheet's transient
impedance curve is the model.

## Measurement

Thermocouple or thermal camera at worst-case ambient and load. Estimates decide
the design; measurements decide whether it works.
