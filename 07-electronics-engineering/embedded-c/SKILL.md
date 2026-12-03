---
name: embedded-c
description: Write C that survives an interrupt - fixed-point Q-format arithmetic and overflow, volatile and atomic access, stack and heap discipline, ISR rules, and host-side testing, with a runnable fixed-point calculator. Use when a value overflows, a shared flag is optimized away, or firmware works in debug and fails at speed.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Embedded C is C with an unbounded input and a bounded machine. This skill covers
the parts that differ from desktop C: fixed-point, interrupts, memory and the
compiler's freedom to reorder.

Taxonomy subdomain: `el.embedded-c` (prerequisites `el.microcontrollers`,
`cs.programming-languages`).

# 2. Prerequisite knowledge

- Pointers, arrays and the memory model
- Integer representation and promotion
- Interrupts and concurrency
- The build: compiler, linker, startup code

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Blink, GPIO, UART with correct types and interrupts |
| 2 Intermediate | Fixed-point maths, ISR-safe code, bounded memory, host tests |
| 3 Advanced | RTOS, DMA, power, MISRA, fault handling |
| 4 Expert | Compilers/BSPs or firmware architectures adopted by others |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/fixed.py    Q-format range, conversion, quantisation and saturation
tests/test_fixed.py
```

Arithmetic only. It does not compile C; use the host tests and the target
toolchain for that.

# 5. Engineering methodology

1. **Choose the numeric format** from range and resolution, then check overflow.
2. **Mark shared state `volatile`** and protect multi-byte access.
3. **Keep ISRs short**: set a flag, defer the work.
4. **Bound memory**: no dynamic allocation in the control path.
5. **Test logic on the host**, then on the target at the real clock.

# 6. Practical implementation procedures

1. Compute the Q-format:

   ```sh
   python3 tools/fixed.py q --value 1.5 --int-bits 1 --frac-bits 15
   # raw 49152  back 1.500000  error +0.00e+00
   # resolution 3.052e-05  range [-2.000000, 1.999969]
   ```

2. Check the worst-case sum before writing `+`:

   ```sh
   python3 tools/fixed.py add --a 1.5 --b 1.0 --int-bits 1 --frac-bits 15
   # error: 2.5 overflows Q1.15
   ```

3. If saturation is the specified behaviour, say so and implement it explicitly.
4. Declare shared variables `volatile`; use a critical section for 32-bit access
   on an 8-bit part.
5. Write the logic as a pure function and test it on the host.
6. Measure the ISR duration on the target, not by counting lines.

**Acceptance:** format and range documented, no silent overflow, shared state
safe, host tests green, ISR time measured.

**Stop condition:** the required range and resolution do not fit the word size —
stop and choose a different format or a wider type. **Rollback:** keep the
previous firmware image until the new one passes on-target tests.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Flag never changes | not `volatile` | mark it, or use an atomic |
| Works in debug, fails at -O2 | optimiser reorders | `volatile`, barriers |
| Value wraps | integer overflow | check range, saturate or widen |
| Precision loss | too few fractional bits | re-scale or use float |
| Stack overflow | large locals, recursion | static buffers, no recursion |
| ISR blocks the loop | long work in ISR | defer to main loop |
| Tearing on a counter | non-atomic read | critical section or atomic type |

# 8. Real-world examples

Q1.15 has a resolution of `2⁻¹⁵ ≈ 3.05e-5` and a range of `[-2, 2)`. It is the
natural format for a normalised signal, and it cannot hold 2.0:

```sh
python3 tools/fixed.py q --value 2.0 --int-bits 1 --frac-bits 15
# error: 2.0 overflows Q1.15
```

Adding two values near 1.5 overflows even though each is representable. That is
the bug that appears at the end of a long test, when the signal finally peaks.

# 9. Safety and reliability considerations

- Never share a non-atomic variable between an ISR and the main loop without a
  critical section.
- Bound every loop and queue; a full buffer must drop or block by design.
- Watchdog must reset to a safe state.
- MISRA or a static analyser is a floor, not a substitute for tests.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a signal range, the learner chooses a format and shows no overflow.
- Logic tests run on the host; timing and ISR behaviour on the target.

# 11. Sources and attribution

- White, *Making Embedded Systems* — firmware structure.
- MISRA C — the widely used coding standard.
- Barr, *Embedded C Coding Standard* — practical rules.
- `el.microcontrollers` — the peripherals being driven.

# 12. Competency requirements for progression

- **L1:** GPIO/UART with correct types and interrupts.
- **L2:** fixed-point, ISR safety, bounded memory, host tests.
- **L3:** RTOS, DMA, power and fault handling.
- **L4:** compilers/BSPs or architectures adopted by others.
