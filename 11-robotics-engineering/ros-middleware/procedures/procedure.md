# Procedure: wire a topic

1. Write the contract: rate, latency, loss tolerance, late-joiner need.
2. Derive reliability and durability from the contract.
3. Check the publisher/subscriber pair with `tools/qos.py check`.
4. Choose queue depth from the rate and the acceptable lag.
5. Assign callback groups; keep blocking work off the critical executor.
6. Set startup order in the launch file, or use lifecycle nodes.
7. Verify on the live graph: `ros2 topic info --verbose`, `ros2 topic hz`.
8. Record the profile and the measurement.

**Acceptance:** compatible pair, measured rate, late joiner receives retained data
where required.

**Stop:** the deadline cannot be met by middleware or network.

**Rollback:** keep the previous profile until the new one is measured.
