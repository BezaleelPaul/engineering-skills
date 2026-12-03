# Procedure: write a device driver path

1. Read the register map: offsets, widths, reserved and write-1-to-clear bits.
2. Write masked accessors for every field.
3. Keep the ISR to acknowledge + queue; defer the work.
4. Map DMA buffers explicitly; barrier before the doorbell.
5. Check ring free space before enqueue; define the full policy.
6. Implement error handling: timeout, bus error, surprise removal.
7. Version the userspace ABI.
8. Test with a fault-injecting device model.
9. Keep the datasheet revision with the driver.

**Acceptance:** masked writes, bounded ISR, explicit DMA ownership, ring policy,
error paths.

**Stop:** the device has semantics that the RMW pattern would corrupt.

**Rollback:** keep the previous driver; a wedged device may need a reset.
