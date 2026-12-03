---
name: microcontrollers
description: Configure MCU peripherals correctly - PWM frequency and resolution from clock/prescaler/ARR, ADC code-to-voltage and LSB, timers and interrupts, with a runnable calculator. Use when setting up PWM for a motor or LED, scaling an ADC reading, or explaining why a duty resolution is too coarse.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Peripheral configuration is arithmetic plus a register write. This skill gets the
arithmetic right and states the resolution limits before the firmware is flashed.

Taxonomy subdomain: `el.microcontrollers` (prerequisite `el.digital-logic`).

# 2. Prerequisite knowledge

- Clock trees and prescalers
- Timers, compare channels, PWM
- ADC resolution, reference and sampling
- Interrupts and real-time behaviour

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Blink an LED, read a button and an ADC channel |
| 2 Intermediate | Configure PWM/timers/ADC with correct timing and resolution |
| 3 Advanced | Real-time determinism, DMA, low power, fault recovery |
| 4 Expert | MCU platforms or silicon-level techniques adopted by others |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/mcu.py    PWM frequency/resolution and ADC conversions
tests/test_mcu.py
```

Datasheet facts (clock tree, reference voltage) must come from the part; the tool
does the arithmetic.

# 5. Engineering methodology

1. **Start from the required frequency and resolution**, not the register values.
2. **Check the clock tree**: timer clock may differ from the core clock.
3. **Trade frequency against resolution**: `f = clock/(prescaler·(ARR+1))`; larger
   ARR means finer duty but lower frequency.
4. **ADC**: know Vref, bit depth and whether the code is left/right aligned.
5. **Verify on hardware** with a scope or logic analyser, not by reading code.

# 6. Practical implementation procedures

1. Compute PWM:

   ```sh
   python3 tools/mcu.py pwm --clock 72e6 --prescaler 72 --arr 999
   # frequency 1000.000 Hz, steps 1000, resolution 9.97 bits
   ```

2. To get 20 kHz at 10-bit: choose ARR=1023 and prescaler = clock/(f·1024).

3. Convert ADC:

   ```sh
   python3 tools/mcu.py adc --vref 3.3 --bits 12 --raw 2048
   # LSB 0.000805664 V, code 2048 -> 1.65 V
   ```

4. Check sensor impedance against sampling time.
5. Measure the output with a scope; adjust prescaler/ARR, not the desired spec.

**Acceptance:** frequency within tolerance, resolution sufficient for the duty
step, ADC scaling matches the measured voltage.

**Stop condition:** the required frequency and resolution cannot both be met at
the available clock — stop and change the clock or the requirement.
**Rollback:** keep the previous configuration until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| PWM off by 2× | ARR counts 0..ARR (ARR+1 steps) | use ARR+1 |
| Duty coarse | ARR too small | larger ARR or faster clock |
| ADC reading jumps | sampling too fast for source impedance | longer sampling |
| ADC full scale wrong | Vref or alignment | check both |
| Timer interrupt jitters | long ISR or blocked interrupts | shorten ISR, use DMA |
| Works on bench, not in field | clock config differs on battery | verify clock tree |

# 8. Real-world examples

72 MHz timer, prescaler 72, ARR 999:

```
f = 72e6/(72·1000) = 1 kHz, 1000 steps (9.97 bits)
```

For a 20 kHz motor PWM at 10 bits, ARR = 1023 and prescaler = 72e6/(20e3·1024) ≈
3.5, so prescaler 4 gives 17.6 kHz — acceptable or not depending on the motor's
audible-noise requirement. The arithmetic makes that trade visible.

# 9. Safety and reliability considerations

- Watchdog and brown-out settings matter more than the PWM maths in the field.
- ISR latency must be bounded; a blocking call inside an ISR is a design defect.
- ADC inputs outside 0..Vref can damage some parts; add clamping.
- Verify the clock tree after every low-power change.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a requirement, the learner computes prescaler/ARR and verifies on a scope.
- ADC scaling is checked against a known voltage.

# 11. Sources and attribution

- White, *Making Embedded Systems* — peripheral and real-time practice.
- STM32 reference manuals — timer and ADC semantics.
- `el.digital-logic` — the logic behind the peripherals.

# 12. Competency requirements for progression

- **L1:** blink, button, ADC read.
- **L2:** correct PWM/ADC configuration with measured verification.
- **L3:** determinism, power and fault recovery.
- **L4:** platforms or silicon techniques.
