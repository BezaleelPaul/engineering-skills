---
name: linux-administration
description: Run and audit Linux services without handing them the machine - systemd unit review, least privilege, restart budgets and hardening directives, with a runnable unit auditor. Use when writing a service unit, reviewing a deployment, debugging a restart loop, or deciding which sandboxing directives a daemon can safely take.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A service unit is a security and reliability contract. This skill makes the
contract explicit: what runs, as whom, with which privileges, and what happens
when it fails.

Taxonomy subdomain: `sys.linux-administration` (prerequisite `cs.concurrency`).

# 2. Prerequisite knowledge

- Processes, users, permissions, signals
- systemd units: `[Unit]`, `[Service]`, `[Install]`, `Type=`
- Filesystem layout and logs (`journalctl`)
- Resource limits (`MemoryMax`, `CPUQuota`)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write a unit that starts a service and survives reboot |
| 2 Intermediate | Apply least privilege, restart budgets and hardening; audit a unit |
| 3 Advanced | Harden a fleet, design sandboxing and resource isolation, handle upgrades |
| 4 Expert | Contribute platform practice or tooling with measured reliability gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/systemd_unit.py    static unit audit: required keys, restart, privilege, hardening
tests/test_systemd_unit.py
```

A static audit, not a substitute for `systemd-analyze verify` or actually
restarting the service.

# 5. Engineering methodology

1. **Run as a dedicated user**, not root; grant only what the service needs.
2. **Fail loudly, restart deliberately.** `Restart=on-failure` with `RestartSec`
   and a start limit; a bare `Restart=always` spins.
3. **Harden by default**: `NoNewPrivileges`, `ProtectSystem=strict`,
   `PrivateTmp`, a minimal `CapabilityBoundingSet`.
4. **Bound resources**: memory, tasks, file descriptors.
5. **Make logs findable**: journald identifiers, no secrets in `ExecStart`.

# 6. Practical implementation procedures

1. Audit the unit:

   ```sh
   python3 tools/systemd_unit.py audit demo-api.service --strict
   ```

2. Fix errors first (missing `ExecStart`, missing `[Service]`).
3. For each warning: root user, restart without `RestartSec`, no start limit.
4. Add hardening directives incrementally, restarting and checking logs between
   each — a too-strict sandbox fails at runtime, not at parse time.
5. Re-run with `--strict` in CI so warnings fail the pipeline.
6. Run `systemd-analyze verify` and restart the service in staging.

**Acceptance:** zero errors and zero warnings under `--strict`, service restarts
cleanly in staging, and logs show the expected health message.

**Stop condition:** the service needs a capability you cannot justify — stop and
review with the owner rather than running privileged.
**Rollback:** revert the unit and `daemon-reload`; keep the previous unit file
under version control.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Service restarts every second | `Restart=always` without `RestartSec` | add delay + start limit |
| Works manually, fails as a unit | relative paths or missing env | absolute `ExecStart`, `Environment=` |
| Permission denied after hardening | `ProtectSystem` blocks a write path | `ReadWritePaths=` |
| Secrets visible in `ps` | secrets in `ExecStart` | `EnvironmentFile=` with 0600 |
| OOM kill at random | no memory limit, host pressure | `MemoryMax` + monitoring |
| Logs empty | output not captured | use stdout/stderr; journald defaults |

# 8. Real-world examples

A unit that runs as root, restarts forever and has no hardening:

```sh
python3 tools/systemd_unit.py audit demo-api.service --strict
# demo-api.service: Type=simple  hardening=0/10  errors=0 warnings=2
#   warning RestartSec   Restart=always without RestartSec can spin
#   warning User         explicitly runs as root
#   info    NoNewPrivileges  hardening directive not set
#   ... (8 more hardening directives)
# exit 1 in --strict mode
```

Each finding has a concrete fix: `User=app`, `Restart=on-failure`,
`RestartSec=2`, `StartLimitBurst=5`, `NoNewPrivileges=yes`,
`ProtectSystem=strict`, `PrivateTmp=yes`.

# 9. Safety and reliability considerations

- Hardening can break a service at runtime; change one directive at a time with
  a rollback path.
- `ProtectSystem=strict` makes the filesystem read-only; use `ReadWritePaths`.
- Never put secrets in `ExecStart` or `Environment=`; use a 0600 env file or a
  credential store.
- A restart loop can look like a healthy service in a dashboard; alert on restart
  rate, not just "active".

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a bad unit, the learner reaches `--strict` clean and the service starts.
- A reviewer can map every directive to a requirement.

# 11. Sources and attribution

- `systemd.exec(5)` and `systemd.service(5)` — directive semantics.
- Nemeth et al., *UNIX and Linux System Administration Handbook* — service
  management practice.
- Python `configparser` documentation — unit parsing in the tool.

# 12. Competency requirements for progression

- **L1:** write a working unit.
- **L2:** audit, harden and bound a service.
- **L3:** fleet-wide isolation and upgrade strategy.
- **L4:** platform practice with measured reliability gains.
