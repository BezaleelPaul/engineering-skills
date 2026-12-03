# Fundamentals

## Package types

| Type | Connection | Strength | Limit |
|---|---|---|---|
| wire bond | thin wires to pads | cheap, mature | inductance, edge pads |
| flip-chip | bumps over the die face | many pins, short path | bump fatigue, underfill |
| BGA | balls under the package | board density | inspection |
| QFN | pads under the body | thermal, small | rework |

## CTE mismatch

```
Δγ ≈ L × Δα × ΔT / h
```

The die edge `L`, the mismatch `Δα`, the swing `ΔT` and the joint height `h`.
Shorter edge or taller joint reduces strain.

## Coffin-Manson

```
Nf = 0.5 (Δγ / εf)^(−1/c)
```

`c` around 0.4–0.7. The exponent makes strain reduction very valuable: halving
strain raises life by roughly `2^(1/c)`.

## Underfill

Fills the gap under a flip-chip die, distributes the strain and raises fatigue life.
It also constrains the die and changes thermal behaviour.

## Thermal path

The package adds `θjc`; the die-to-case path, TIM and heat spreader are part of the
thermal budget. See `hw.thermal-mechanical`.

## Signal integrity

Package inductance and capacitance limit high-speed pins. Flip-chip shortens the
path; ground pins near signal pins control return.

## Warpage and moisture

CTE and moisture expansion warp the package at reflow. Dry pack, bake and a
balanced stack mitigate it.

## Qualification

Temperature cycling, thermal shock, damp heat, vibration and drop. The mission
profile defines the cycles and the limits.

## Wear-out

Solder fatigue and electromigration are wear-out mechanisms: design for the life,
not only for the first day.
