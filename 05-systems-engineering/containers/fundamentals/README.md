# Fundamentals

## Namespaces

| Namespace | Isolates |
|---|---|
| pid | process IDs |
| mount | filesystem view |
| net | interfaces, ports |
| uts | hostname |
| ipc | shared memory |
| user | UID/GID mapping |
| cgroup | cgroup view |

A container is a process in a set of namespaces, not a small VM. It uses the host
kernel.

## cgroups

Resource accounting and limits:

- **CPU**: `cpu.max` (`quota period`) or weight; quota is enforced per period, so a
  bursty workload is throttled at the boundary.
- **Memory**: `memory.max`; the group is OOM-killed at the limit, page cache
  included.
- **PIDs**: `pids.max`; a thread leak hits it before memory does.

## CPU quota

```
cpus = quota / period
```

`50000/100000` is 0.5 CPU. It is not "half speed"; it is 50 ms of runtime per
100 ms, then a stall until the next period. Latency-sensitive work sees the stall.

## Memory and OOM

Usage counts anonymous memory, page cache and kernel structures. A process can be
killed below the limit it "needs" because cache filled the group. Set limits from
measured peak plus headroom, and make the OOM path fail clearly.

## Images and layers

An image is a stack of layers; each instruction adds one. Layer order and cache
invalidation decide build time. Multi-stage builds keep compilers out of the final
image, which reduces size and attack surface.

## Privileges

Default containers are often root. Correct practice:

- run as a non-root UID
- drop all capabilities, add only the required ones
- seccomp profile
- read-only root filesystem where possible
- user namespace (rootless) where supported

## Orchestration

Requests are what the scheduler reserves; limits are what the kernel enforces. A
container with a request far below its limit is a candidate for eviction. Liveness
probes that fail under load restart healthy containers — a classic outage.

## Isolation trade

Containers are lighter and faster than VMs but share the kernel. Use a VM or
sandboxed runtime when the tenant is untrusted.
