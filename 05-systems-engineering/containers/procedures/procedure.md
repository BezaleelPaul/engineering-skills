# Procedure: ship a container

1. State CPU, memory and PID requirements from measurement.
2. Translate to quota/limit; check what they mean on the host.
3. Set requests the scheduler can honour, limits the kernel enforces.
4. Run as a non-root user; drop capabilities; apply seccomp.
5. Build with a minimal base and a multi-stage pipeline.
6. Test under the real limits, including OOM and throttling.
7. Add liveness/readiness probes that reflect real health.
8. Sign and scan the image; pin the digest.
9. Record the resource spec and the measured behaviour.

**Acceptance:** limits justified, least privilege, OOM/throttle tested, image
pinned and scanned.

**Stop:** the workload needs more memory than the node can guarantee.

**Rollback:** keep the previous image and spec until the new one passes under load.
