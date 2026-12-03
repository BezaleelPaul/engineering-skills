# Fundamentals

## Ideal gains

```
inverting:     G = −Rf/Rin
non-inverting: G = 1 + Rf/Rin
```

## Bandwidth

For a voltage-feedback op-amp, the closed-loop bandwidth is

```
f_cl = GBW / |G|
```

The gain-bandwidth product is constant; a ×100 stage is 100× slower than a ×1
buffer.

## Slew rate

The maximum dV/dt the output can deliver. A sine of amplitude `Vp` at frequency
`f` needs

```
SR_required = 2π f Vp = π f Vpp
```

If the part's slew rate is lower, the output becomes a triangle and the
small-signal bandwidth is irrelevant.

## Input impedance

- Inverting: approximately `Rin` (plus the virtual ground).
- Non-inverting: very high (input bias current limited); the feedback network
  still loads the output.

## Resistor choice

Large values increase thermal noise and bias-current offset; small values load
the output and waste power. There is a range, not a single right answer.

## Stability

Capacitive loads and stray feedback capacitance reduce phase margin. A small
series resistor at the output is the usual fix.
