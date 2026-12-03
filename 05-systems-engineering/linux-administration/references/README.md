# References

- `systemd.exec(5)`, `systemd.service(5)` — authoritative directive behaviour.
- `systemd-analyze verify` — the real unit parser; run it before deploying.
- Nemeth et al., *UNIX and Linux System Administration Handbook* — operations
  practice and failure handling.
- `journalctl(1)` — log access and filtering.

## Tool limits

`tools/systemd_unit.py` checks structure, privilege and hardening directives by
name. It cannot know whether `ReadWritePaths` is sufficient, whether a capability
is required, or whether the service actually becomes ready. Those need a staging
run and `systemd-analyze verify`.
