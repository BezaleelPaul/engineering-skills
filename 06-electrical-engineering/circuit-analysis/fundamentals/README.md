# Fundamentals

## Ohm and Kirchhoff

- `V = I R`
- KVL: voltages around a loop sum to zero.
- KCL: currents into a node sum to zero.

## Voltage divider

```
Vout = Vin * R2 / (R1 + R2)
I    = Vin / (R1 + R2)
```

With a load `RL` across R2, replace R2 by `R2 || RL`. Ignoring the load is the
most common divider error.

## Power

`P = V I = I² R = V² / R`. Derate resistors to ≤ 50% of rated power; self-heating
changes value and lifetime.

## RC step response

```
Vc(t) = V (1 - e^(-t/τ)),  τ = R C
```

At `t = τ`, 63.2%; at `5τ`, 99.3% — the usual "settled" rule of thumb. The
capacitor's initial condition and the source resistance both matter; a scope probe
adds ~10 pF and a meter adds ~10 MΩ.

## Thevenin equivalent

Any linear two-terminal network reduces to `Vth` in series with `Rth`. It makes
loading and worst-case analysis tractable and is the right first step before
algebra.
