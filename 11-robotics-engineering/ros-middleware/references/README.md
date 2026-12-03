# References

- ROS 2 Documentation, *About QoS settings* — the requested/offered rules.
- OMG DDS specification — the underlying model.
- `sys.linux-administration` — running nodes as services, limits, networking.
- `cs.concurrency` — executors, callback groups and starvation.

## Tool limits

`qos.py` checks a single publisher/subscriber pair from the values you supply. It
does not query a live graph, does not model history depth, and does not detect
domain or multicast problems. It answers one question — is this pair compatible —
and that question causes a disproportionate share of ROS 2 failures.
