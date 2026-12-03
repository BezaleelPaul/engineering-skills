# References

- White, *Making Embedded Systems* — peripherals, interrupts, power.
- STM32 reference manuals — timer and ADC registers.
- `el.digital-logic` — the underlying logic.

## Tool limits

`mcu.py` does arithmetic only. It does not know your clock tree, register
alignment or sensor impedance; those come from the datasheet and measurement.
