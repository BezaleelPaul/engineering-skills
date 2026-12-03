# Example: audit a root service

```ini
[Unit]
Description=Demo API

[Service]
Type=simple
User=root
ExecStart=/usr/local/bin/demo
Restart=always
```

```sh
python3 tools/systemd_unit.py audit demo-api.service --strict
```

```
demo-api.service: Type=simple  hardening=0/10  errors=0 warnings=2
  warning RestartSec               Restart=always without RestartSec can spin
  info    StartLimitBurst          consider a start rate limit for restart loops
  warning User                     explicitly runs as root
  info    NoNewPrivileges          hardening directive not set
  info    ProtectSystem            hardening directive not set
  info    PrivateTmp               hardening directive not set
  ... (remaining hardening directives)
exit 1
```

Hardened version:

```ini
[Service]
Type=simple
User=demo
Group=demo
ExecStart=/usr/local/bin/demo
Restart=on-failure
RestartSec=2
StartLimitBurst=5
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
ReadWritePaths=/var/lib/demo
MemoryMax=512M
```

`--strict` now exits 0; `systemd-analyze verify` and a staging restart confirm
the service still works with the reduced privileges.
