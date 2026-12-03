# Fundamentals

## Q-format

`Qm.n`: 1 sign bit, `m` integer bits, `n` fractional bits.

```
resolution = 2^-n
range      = [-2^m, 2^m - 2^-n]
```

Q1.15 has 17 bits, resolution 3.05e-5 and a range just under [-2, 2).

## Overflow

Two representable values can sum to an unrepresentable one. Decide up front
whether the behaviour is wrap, saturate or an error; all three are legitimate, and
silence is not.

## Fixed versus floating

| | Fixed | Float |
|---|---|---|
| speed | integer ALU | FPU or soft-float |
| precision | uniform | relative |
| range | narrow | wide |
| determinism | exact | rounding rules |

A Cortex-M0 has no FPU; soft-float can cost hundreds of cycles. That is why audio
and motor control often use fixed point.

## `volatile`

Tells the compiler the value can change outside the program's flow. It does not
make an operation atomic. A 32-bit counter on an 8-bit MCU still tears.

## ISR rules

- Short: set a flag or push to a queue.
- No blocking, no malloc, no long loops.
- Shared data needs `volatile` and a critical section where width matters.

## Memory

Static allocation is predictable. The heap fragments and its worst case is hard to
bound, which is why safety-critical firmware often forbids it after init.

## Compiler and undefined behaviour

Signed overflow is undefined in C; the optimiser may assume it cannot happen.
Use unsigned arithmetic for wrapping, or checked arithmetic with saturation.

## Host testing

Pure functions — parsing, control maths, state machines — compile and test on the
host. The target test then covers timing, interrupts and peripherals.
