# Fundamentals

## MMIO and PIO

Memory-mapped I/O maps device registers into address space; programmed I/O uses
special instructions or a window. Either way, an access has side effects — a read
can clear a status bit — so the compiler and CPU must not reorder or elide it.
Use the kernel's accessors (`readl`, `writel`), not pointer dereferences.

## Bitfields

```
field = (value >> offset) & ((1 << width) - 1)
value' = (value & ~mask) | (field_value << offset)
```

Blind writes clear neighbouring fields. Reserved bits may be read-as-zero or
write-1-to-clear, so the datasheet, not intuition, decides the sequence.

## Read-modify-write hazards

A shared register with another agent (firmware, another channel) can change between
the read and the write. Some devices provide set/clear aliases to avoid RMW
entirely; use them when offered.

## Interrupts

- **Top half**: minimal — acknowledge the device, capture status, schedule work.
- **Bottom half**: the actual processing, in a thread or softirq.

A long top half blocks other interrupts; a missing acknowledge causes an interrupt
storm.

## DMA

The device needs a bus address and the CPU needs a mapping. Direction and ownership
must be explicit:

- `dma_map_*` before handing the buffer to the device.
- Barriers before the doorbell.
- `dma_unmap_*` after completion.

An IOMMU constrains what a bad descriptor can reach.

## Ring buffers

Producer increments head, consumer increments tail. Free space is
`capacity − (head − tail)`. A full ring must apply backpressure or drop by policy;
silently overwriting corrupts in-flight data.

## Errors

Timeouts, bus errors, parity errors and surprise removal are normal. Each needs a
defined recovery: reset the device, fail the request, or remove it. A driver that
assumes the device is always there is a crash waiting for a hot-unplug.

## Userspace ABI

A character device's ioctls are a contract. Version them; do not change struct
layout in place.
