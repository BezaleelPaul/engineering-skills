# References

- Corbet et al., *Linux Device Drivers* — MMIO, IRQ, DMA, rings.
- Love, *Linux Kernel Development* — deferred work and locking.
- Linux driver API documentation — DMA and accessors.
- `el.microcontrollers` — the peripheral view.
- `sys.kernel-development` — module lifecycle.

## Tool limits

`driver.py` performs bitfield and ring arithmetic. It does not know the datasheet,
does not check barriers, and cannot see whether a write-1-to-clear bit was
preserved. Those are review and test items; the tool removes the mask arithmetic
from the review.
