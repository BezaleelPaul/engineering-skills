# Fundamentals

## Ideal duty

```
buck:  D = Vout / Vin
boost: D = 1 − Vin / Vout
```

## Efficiency

```
η = Pout / Pin
Pin = Vout·Iout / η
```

The loss is `Pin − Pout`, not a fixed percentage: it grows with load.

## Conduction loss

`P = I² · R` for the switch on-resistance and inductor DCR, weighted by duty.

## Switching loss

```
P ≈ ½ · Vin · I · (tr + tf) · f
```

Dominant at light load and high frequency; conduction dominates at full load.

## Thermal

```
Tj = Ta + P · Rθja
```

Use the enclosure ambient, not the bench. Datasheet `Rθja` assumes a test board.

## Layout

The high-di/dt loop (input capacitor, switch, diode) is the main EMC radiator.
Keep it small; measure with a near-field probe if needed.
