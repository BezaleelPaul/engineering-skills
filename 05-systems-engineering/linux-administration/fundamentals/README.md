# Fundamentals

## Unit anatomy

```
[Unit]      metadata, dependencies, ordering
[Service]   what runs, as whom, how it restarts
[Install]   when it is enabled (WantedBy=multi-user.target)
```

`Type=simple` starts the process and considers it up immediately; `notify` waits
for `sd_notify`; `forking` waits for the parent to exit. Choosing the wrong type
is why "systemctl says active" can be a lie.

## Least privilege

- `User=` / `Group=` — dedicated account, no shell.
- `CapabilityBoundingSet=` — drop everything not needed.
- `NoNewPrivileges=yes` — blocks setuid escalation.
- `ProtectSystem=strict`, `ProtectHome=yes`, `PrivateTmp=yes` — filesystem view.
- `RestrictAddressFamilies=` — only the sockets the service uses.

## Restart policy

`Restart=on-failure` + `RestartSec=2` + `StartLimitBurst=5` + `StartLimitIntervalSec=60`
gives a bounded retry. Without the limit, a crash loop consumes the machine.

## Resources

`MemoryMax=`, `CPUQuota=`, `TasksMax=`, `LimitNOFILE=`. Limits turn a runaway
service into a contained failure instead of a host outage.

## Logs

Write to stdout/stderr and let journald capture it. `journalctl -u <unit> -f`
during rollout; alert on restart rate and OOM kills, not just unit state.
