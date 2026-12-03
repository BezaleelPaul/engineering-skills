# References

- White, *Making Embedded Systems* — structure, interrupts, power.
- MISRA C — the standard coding rules.
- Barr, *Embedded C Coding Standard* — practical conventions.
- `el.microcontrollers` — the peripherals and clock.
- `rob.dynamics-control` — control maths that often runs in fixed point.

## Tool limits

`fixed.py` models Q-format conversion, range and quantisation. It does not compile
or execute C, does not model integer promotion or undefined behaviour, and does not
check atomicity. Those are toolchain and code-review concerns; the calculator
answers whether a value fits before the code is written.
