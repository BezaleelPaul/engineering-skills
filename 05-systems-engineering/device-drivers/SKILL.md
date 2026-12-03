---
name: device-drivers
description: Talk to hardware without corrupting it - MMIO registers and bitfields, read-modify-write hazards, interrupt top and bottom halves, DMA and coherence, and ring buffers, with a runnable register and ring calculator. Use when a register write clears a neighbour bit, when an ISR loses data, or when a DMA buffer sees stale memory.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A driver is a contract with a device and with the kernel. This skill covers the
two places it usually breaks: register access and the interrupt/data path.

Taxonomy subdomain: `sys.device-drivers` (prerequisites `sys.kernel-development`,
`el.microcontrollers`).

# 2. Prerequisite knowledge

- Memory-mapped I/O and barriers
- Interrupts and deferred work
- DMA and cache coherence
- Ring buffers and producer/consumer

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Map a device, read/write a register, handle an interrupt |
| 2 Intermediate | Bitfields, RMW safety, top/bottom halves, DMA, rings |
| 3 Advanced | Coherency, IOMMU, performance and error recovery |
| 4 Expert | Subsystem-level driver work adopted upstream |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/driver.py    bitfield extract/set and ring occupancy
tests/test_driver.py
```

Register and ring arithmetic. It does not compile C or model a specific device; the
datasheet supplies the offsets, and the tool checks the masks.

# 5. Engineering methodology

1. **Read the register map**: offsets, widths, reserved bits, write-1-to-clear.
2. **Never blind-write a shared register**; read, mask, write.
3. **Keep ISRs short**: acknowledge, queue, return.
4. **Describe DMA buffers** to the device and the CPU consistently.
5. **Handle every error path**: timeout, bus error, surprise removal.

# 6. Practical implementation procedures

1. Extract a field for a check:

   ```sh
   python3 tools/driver.py field --value 0x1234 --offset 4 --width 3
   # field 3  mask 0x70
   ```

2. Set it without touching neighbours:

   ```sh
   python3 tools/driver.py set --value 0x1234 --offset 4 --width 3 --field-value 5
   # 0x1234 -> 0x1254
   ```

3. Check ring occupancy before enqueueing:

   ```sh
   python3 tools/driver.py ring --capacity 1024 --head 1100 --tail 100
   # occupancy 1000/1024  free 24
   ```

4. Acknowledge the interrupt, then schedule the work.
5. Use DMA-safe allocation and the correct barriers.
6. Test with a fault-injecting device model, not only real hardware.

**Acceptance:** register accesses masked, ISR bounded, DMA described correctly,
ring full/empty handled.

**Stop condition:** the device has a write-1-to-clear or reserved-bit behaviour
that the RMW pattern would corrupt — stop and follow the datasheet's sequence.
**Rollback:** keep the previous driver; a corrupted device state may need a reset.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Neighbour field changes | blind register write | read-modify-write with mask |
| Interrupt lost | not acknowledged | ack before return |
| Data dropped under load | ring full not checked | check free, backpressure |
| Stale DMA data | missing barrier | dma_wmb/dma_rmb, correct API |
| Works once, then hangs | interrupt storm | mask and re-arm properly |
| Device wedged after error | no reset path | error recovery and reset |
| 64-bit register split wrong | read order/atomicity | use the device's atomic access |

# 8. Real-world examples

A register at `0x1234` has a 3-bit mode at bit 4. Writing `5` directly gives
`0x0005`, clearing every other field — including an enable bit the driver needed.
The masked update gives `0x1254`: only bits 4–6 change.

A ring with capacity 1024, head 1100 and tail 100 is 1000 deep with 24 free. A
driver that enqueues 32 items without checking free overruns by 8, and the failure
appears as corrupted packets much later.

# 9. Safety and reliability considerations

- A driver bug can hang the machine or corrupt memory; treat it as kernel code.
- DMA through an IOMMU limits the blast radius of a bad descriptor.
- Interrupt storms can starve the system; rate-limit and mask.
- Surprise removal must not leak or crash.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a register map, the learner writes masked updates for each field.
- A fault-injection test covers timeout, full ring and surprise removal.

# 11. Sources and attribution

- Corbet, Rubini & Kroah-Hartman, *Linux Device Drivers* — MMIO, IRQs, DMA.
- Love, *Linux Kernel Development* — deferred work.
- The device datasheet — the only source for offsets and semantics.
- `el.microcontrollers` — the peripheral model.

# 12. Competency requirements for progression

- **L1:** map, read/write, IRQ.
- **L2:** bitfields, halves, DMA, rings, errors.
- **L3:** coherency, IOMMU, performance.
- **L4:** upstream subsystem work.
