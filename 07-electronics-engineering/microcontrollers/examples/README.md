# Example: 1 kHz PWM and a mid-scale ADC

```sh
python3 tools/mcu.py pwm --clock 72e6 --prescaler 72 --arr 999
# frequency 1000.000 Hz
# steps 1000
# resolution 9.97 bits
```

```sh
python3 tools/mcu.py adc --vref 3.3 --bits 12 --raw 2048
# LSB 0.000805664 V
# code 2048 -> 1.65 V
```

## The off-by-one

With ARR = 999 there are 1000 counts (0..999). Using 999 in the formula gives
1001 Hz, a 0.1% error that matters when you need exactly 1 kHz for a timing
reference. The tool uses ARR+1.

## Resolution trade

At 72 MHz with prescaler 1, ARR = 3599 gives 20 kHz and 3600 steps (11.8 bits).
The same 20 kHz at 16 bits would need a 1.18 GHz clock — the trade is real.
