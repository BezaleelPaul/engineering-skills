# Example: what "one CPU" means

```sh
python3 tools/cgroup.py cpu --quota 50000 --period 100000 --host-cpus 4
# 0.500 CPU  (12.50% of host)  THROTTLED
```

Half a CPU, not one: 50 ms of runtime per 100 ms, then a stall. On a four-CPU host
that is 12.5% of the machine. Two services can each believe they have "a CPU" and
both be throttled, with the dashboards blaming each other.

```sh
python3 tools/cgroup.py memory --limit-mb 512 --usage-mb 600
# memory 117.2%  headroom -88 MB  OOM
```

The kernel kills the process at the limit, and page cache counts. A 600 MiB
working set in a 512 MiB group is not "a bit over"; it is an OOM with a stack trace
that points at an allocation far from the cause.

```sh
python3 tools/cgroup.py pids --limit 100 --current 92
# pids 92/100  headroom 8
```

A thread leak hits the PID limit before memory, and the symptom is fork failures
rather than OOM. That distinction is why the three limits are checked separately.

## The quota period

A latency-sensitive service with a 100 ms period can be idle for most of it and
still miss an SLO, because the burst at the boundary was throttled. Shorter periods
smooth it and cost more context switching; the right answer depends on the workload,
which is why the number is measured rather than copied.
