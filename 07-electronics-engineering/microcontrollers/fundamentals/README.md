# Fundamentals

## PWM

```
f = clock / (prescaler × (ARR + 1))
steps = ARR + 1
resolution_bits = log2(steps)
```

ARR counts from 0 to ARR inclusive, which is the off-by-one that bites most often.

## ADC

```
LSB = Vref / 2^bits
volts = code × LSB
```

A 12-bit ADC at 3.3 V has an LSB of 0.806 mV. Code 4095 is not Vref; it is
Vref·4095/4096.

## Timers

Prescaler divides the timer clock; ARR sets the period. Both must be integers,
so the achievable frequency is quantised.

## Real-time

An ISR should set a flag and return; work belongs in the main loop. DMA moves
data without CPU involvement, which is how audio and fast ADC work.
