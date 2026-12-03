---
name: containers
description: Run containers with limits that mean something - namespaces and cgroups, CPU quota and memory OOM behaviour, image layers and rootless builds, capabilities and seccomp, with a runnable resource calculator. Use when a container is throttled at "one CPU", when it gets OOM-killed under a limit, or when a deploy needs to be smaller and safer.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A container is a process with namespaces for isolation and cgroups for limits. Most
production surprises come from the limits: quota that does not mean what the team
thinks, and memory that is over-committed until the kernel kills something.

Taxonomy subdomain: `sys.containers` (prerequisites `sys.virtualization`,
`sys.linux-administration`).

# 2. Prerequisite knowledge

- Processes, namespaces and mounts
- cgroups and resource accounting
- Images, layers and registries
- Capabilities and seccomp

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build and run an image; set a memory limit |
| 2 Intermediate | CPU quota, OOM behaviour, rootless, least privilege |
| 3 Advanced | Orchestration, scheduling, multi-tenant isolation |
| 4 Expert | Runtime-level work or platform standards adopted widely |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/cgroup.py    CPU quota, memory headroom, PID limits
tests/test_cgroup.py
```

Limit arithmetic. It does not run containers or read the runtime's config; it
answers what a limit implies before the deploy.

# 5. Engineering methodology

1. **State the resource requirement** per container: CPU, memory, PIDs, I/O.
2. **Translate to limits** and check what they mean on the host.
3. **Plan for the limit**, including OOM and throttling behaviour.
4. **Drop privileges**: non-root user, no added capabilities, seccomp.
5. **Test under limit**, not only on a developer machine.

# 6. Practical implementation procedures

1. CPU quota:

   ```sh
   python3 tools/cgroup.py cpu --quota 50000 --period 100000 --host-cpus 4
   # 0.500 CPU  (12.50% of host)  THROTTLED
   ```

2. Memory headroom:

   ```sh
   python3 tools/cgroup.py memory --limit-mb 512 --usage-mb 600
   # memory 117.2%  headroom -88 MB  OOM
   ```

3. PID limit:

   ```sh
   python3 tools/cgroup.py pids --limit 100 --current 92
   # pids 92/100  headroom 8
   ```

4. Set requests and limits from measured usage, not from guesses.
5. Run as a non-root user; add only the capabilities required.
6. Test the OOM path: the process should fail clearly, not hang.
7. Keep images small: minimal base, multi-stage build, no build tools in the final
   layer.

**Acceptance:** limits stated and checked, OOM and throttling behaviour understood,
non-root and least privilege, image size justified.

**Stop condition:** the workload needs more memory than the node can guarantee —
stop and change the scheduling or the workload; raising the limit moves the failure
to the node. **Rollback:** keep the previous image and resource spec until the new
one passes under load.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Container "one CPU" but slow | quota throttles at period boundaries | raise quota or reduce bursts |
| OOM-killed below the limit | page cache counted in cgroup | account for cache, raise limit |
| Kill happens elsewhere | node-level OOM, not cgroup | set requests, avoid overcommit |
| PID exhaustion | thread leak | limit PIDs, fix the leak |
| Works locally, fails in cluster | different limits | test with the same spec |
| Image huge | build tools in final layer | multi-stage build |
| Root in container | default user | non-root, drop capabilities |

# 8. Real-world examples

`quota=50000, period=100000` is half a CPU: 50 ms of runtime per 100 ms, then
throttled until the next period. On a four-CPU host that is 12.5% of the machine,
which is why two teams can both believe they own "a CPU" and both be throttled.

A 512 MiB limit with 600 MiB of usage is an OOM kill, and the `memory.events` file
records it. Raising the limit to 768 MiB moves the problem to the node if the node
has no headroom — the correct fix is usually to reduce the workload or set a
request the scheduler can honour.

# 9. Safety and reliability considerations

- Containers share the host kernel; a kernel exploit escapes all of them.
- Rootless and user namespaces reduce the blast radius.
- Seccomp and dropped capabilities remove attack surface.
- Image provenance and signing matter as much as the base image size.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a workload, the learner sets requests/limits and explains throttling and
  OOM behaviour.
- A load test under the real limits confirms the behaviour.

# 11. Sources and attribution

- Linux cgroup v2 documentation — CPU, memory, PIDs.
- Kubernetes documentation — requests, limits, QoS.
- `se.application-security` — least privilege and supply chain.
- `sys.virtualization` — the isolation alternative.

# 12. Competency requirements for progression

- **L1:** build and run with a memory limit.
- **L2:** quota, OOM, rootless, least privilege.
- **L3:** orchestration and multi-tenant isolation.
- **L4:** runtime or platform standards.
