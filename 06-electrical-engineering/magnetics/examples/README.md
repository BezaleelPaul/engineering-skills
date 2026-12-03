# Example: 24 V to 12 V buck inductor

```sh
python3 tools/inductor.py buck --vin 24 --vout 12 --f 100e3 --iout 2 --ripple 0.3
# duty       0.5000
# delta I    0.6000 A
# L required 100.00 uH
# peak       2.3000 A
```

Flux check with 40 turns on a 100 mm² core:

```sh
python3 tools/inductor.py flux --n 40 --ae 100e-6 --l 100e-6 --i 2.3
# B = 0.5750 T
```

Typical ferrite saturation is 0.4 T at room temperature, lower when hot. The
design is not acceptable despite the correct inductance. Increase turns (B falls
with N) or use a larger core area.

## After increasing turns to 80

```
B = 0.2875 T
```

Now there is margin at the peak current. Re-check winding resistance and window
area before committing: more turns means more copper and possibly more loss.
