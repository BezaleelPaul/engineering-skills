# Fundamentals

## Rail budget

List each rail's voltage and worst-case current; sum the watts. The largest rail
sets the input connector and bulk capacitance.

## VRM

A multiphase buck converter divides the current across phases, reducing per-phase
loss and ripple. Per-phase current is the load divided by the phase count; the
rating must hold at the ambient inside the chassis, not on the bench.

## PDN

The power delivery network must have low impedance across the frequency range of
the load transients:

```
Z_target = ΔV / ΔI
```

Bulk capacitors handle low frequency, ceramics the mid range, and on-package
capacitance the high end. The impedance curve, not the total capacitance, is the
design.

## Decoupling

Place capacitors at the pins with a short return path. A capacitor far from the
load has inductance that cancels its benefit at high frequency.

## Sequencing

Bring rails up and down in the order the datasheet requires. Back-powering through
an unpowered part can latch up or damage it.

## Stackup and impedance

High-speed signals need a continuous reference plane and controlled impedance. A
reference change forces a return-path detour and radiation.

## Connectors and mechanical

Keying, strain relief and insertion force are electrical reliability. A connector
that flexes the board cracks joints.

## Thermal

Copper carries current and heat. Phase temperature and board temperature are part
of the rating. See `hw.thermal-mechanical`.
