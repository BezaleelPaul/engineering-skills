# Procedure: size an interconnect

1. State required payload bandwidth and latency separately.
2. Choose the generation and encoding.
3. Compute encoded bandwidth from lanes and transfer rate.
4. Subtract measured protocol/software overhead.
5. Check the topology for oversubscription and isolation.
6. Measure on the target with the real driver stack.
7. Record generation, lanes, encoding and efficiency.

**Acceptance:** payload bandwidth computed, overhead measured, latency checked.

**Stop:** the lane count does not fit the package or connector.

**Rollback:** keep the previous link configuration.
