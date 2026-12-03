# Example: two devices and a payback

```sh
python3 tools/carbon.py emissions --kwh 1200 --factor 0.71
# 852.0 kg CO2e for 1200 kWh at 0.71 kg/kWh

python3 tools/carbon.py compare --a 1200 --b 800 --factor 0.71
# A 852.0 kg  B 568.0 kg  saved 284.0 kg

python3 tools/carbon.py payback --embodied 500 --annual 284
# carbon payback  1.76 years
```

Interpretation: B saves 284 kg/year and pays back its 500 kg embodied penalty in
under two years. Over a ten-year life the case is strong; over a one-year
replacement cycle it is not.

## What the number does not include

Transport, disposal, the manufacturing energy behind the "embodied 500", and any
rebound effect (cheaper operation → more use). The claim should say so.
