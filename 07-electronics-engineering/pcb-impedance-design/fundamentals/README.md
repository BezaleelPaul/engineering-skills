# Fundamentals

## When a trace is a transmission line

If the rise time `tr` is shorter than about 6× the one-way delay, treat the
interconnect as a transmission line. At ~6 ps/mm in FR-4, a 100 mm trace with a
1 ns edge is already in that regime.

## Characteristic impedance

`Z0 = sqrt(L/C)` for a lossless line. Geometry sets L and C; the dielectric sets
propagation velocity:

```
v = c / sqrt(εeff)
delay ≈ 3.335 * sqrt(εeff) ps/mm
```

## Microstrip (IPC-2141 approximation)

```
Z0 = 87 / sqrt(εr + 1.41) * ln(5.98 h / (0.8 w + t))
```

`h` = dielectric height to the reference plane, `w` = trace width, `t` = copper
thickness. Valid roughly for `0.1 < w/h < 3`; outside that, use a field solver.

## Stripline

```
Z0 = 60 / sqrt(εr) * ln(4 h / (0.67 π (0.8 w + t)))
```

Here `h` is the dielectric thickness from the trace to each plane (total 2h).

## Return path

Current returns on the nearest reference plane. A split or slot forces the return
current around it, raising inductance and radiation. The trace and its reference
are one transmission line: you cannot design half of it.

## Tolerance sources

Etch (width), dielectric thickness and εr (fab process), solder mask (adds
capacitance), copper thickness, and connector transitions. A 50 Ω ±10% target is
normal; ±5% costs more.
