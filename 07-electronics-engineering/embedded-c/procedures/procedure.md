# Procedure: write firmware logic

1. State the signal range and required resolution.
2. Choose the format and check range and worst-case operations.
3. Separate pure logic from hardware access.
4. Mark shared state `volatile`; add critical sections for multi-byte values.
5. Keep ISRs to a flag or queue push.
6. Bound every buffer and loop.
7. Test the pure logic on the host.
8. Test timing, interrupts and power on the target at the real clock.
9. Record the format, the assumptions and the measurements.

**Acceptance:** no silent overflow, shared state safe, host tests green, ISR
timing measured.

**Stop:** range and resolution do not fit the word size.

**Rollback:** keep the previous image until on-target tests pass.
