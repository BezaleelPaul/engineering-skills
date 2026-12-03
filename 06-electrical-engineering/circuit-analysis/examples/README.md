# Example: 12 V to ADC input

Spec: Vin 12 V nominal (11.4–12.6), ADC full scale 3.3 V, source impedance
< 10 kΩ, 1% resistors.

```sh
python3 tools/divider.py solve --vin 12 --vout 3.0 --r1 10000
# R2 = 3333.33 ohm -> choose 3.32k (E24)

python3 tools/divider.py divider --vin 12 --r1 10000 --r2 3320 --tol 0.01
# Vout 2.986 V; worst case 2.94 .. 3.03 V; current ~0.90 mA
```

Then check the 12.6 V maximum: `divider --vin 12.6` gives ~3.13 V, still under
3.3 V. Power in R1 ≈ 11 mW, safe in an 0603.

```sh
python3 tools/divider.py rc --v 3.3 --r 10000 --c 1e-9 --t 5e-5
# tau 10 us; Vc(50us) ~ 3.28 V (99.3%)
```

This shows whether a 10 kΩ source can charge a 1 nF sampling capacitor within
the ADC's acquisition window.
