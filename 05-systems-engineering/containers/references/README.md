# References

- Linux cgroup v2 documentation — CPU, memory, PIDs.
- Kubernetes resource management — requests, limits, QoS.
- `se.application-security` — least privilege and supply chain.
- `sys.virtualization` — the stronger isolation alternative.
- `sys.linux-administration` — the host that runs them.

## Tool limits

`cgroup.py` computes CPU quota, memory headroom and PID usage. It does not read a
running cgroup, account for page cache or kernel memory, or model the scheduler.
The arithmetic explains why a limit behaves as it does; the runtime's counters are
the evidence.
