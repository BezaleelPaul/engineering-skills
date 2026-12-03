# Procedure: virtualise a workload

1. Classify the workload: CPU, memory, I/O, syscall-heavy.
2. Estimate exits per second and their cost.
3. Estimate guest page-table memory; consider huge pages.
4. Choose the device path: virtio by default, passthrough for I/O-heavy.
5. Enable paravirtual clock and ballooning where appropriate.
6. Pin vCPUs or isolate the host for latency-sensitive guests.
7. Plan migration bandwidth from the dirty rate.
8. Measure on the target host with the real workload.

**Acceptance:** overhead estimated, memory accounted, device path chosen, measured.

**Stop:** the exit overhead exceeds the budget.

**Rollback:** keep the previous VM configuration and its measurement.
