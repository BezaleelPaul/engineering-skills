# Example: a ×10 stage at 100 kHz

```sh
python3 tools/opamp.py gain --rin 10k --rf 100k --mode noninverting
# gain  11.0000  (20.83 dB)
```

```sh
python3 tools/opamp.py bandwidth --gbw 1e6 --gain 11
# closed-loop bandwidth  90909.09 Hz
```

The small-signal bandwidth is ~91 kHz, so a 100 kHz sine is already attenuated.

```sh
python3 tools/opamp.py slew --slew-rate 0.5e6 --vpp 3.3 --freq 100e3
# required 1.03673e+06 V/s, available 5e+05
# SLEW-LIMITED
```

Both checks fail for different reasons: one is linear bandwidth, the other is
large-signal speed. Fixing only the resistor values will not help; the part is
the constraint.

## If the gain were ×2

Bandwidth becomes 500 kHz and slew demand at the same signal is unchanged, so the
same part passes the bandwidth check but still fails slew at 3.3 Vpp, 100 kHz.
