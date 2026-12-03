# Procedure: audit and harden a unit

1. `tools/systemd_unit.py audit <unit> --strict` and record findings.
2. Fix errors (missing `[Service]`, missing `ExecStart`).
3. Replace root with a dedicated user; verify file ownership.
4. Set restart policy with `RestartSec` and a start limit.
5. Add hardening one directive at a time; restart between changes.
6. Add resource limits and a log identifier.
7. `systemd-analyze verify <unit>`; restart in staging; watch the journal.
8. Add `--strict` to CI.

**Acceptance:** `--strict` clean, service healthy in staging, rollback unit kept.

**Stop:** a required capability cannot be justified; escalate.

**Rollback:** restore the previous unit and `systemctl daemon-reload`.
