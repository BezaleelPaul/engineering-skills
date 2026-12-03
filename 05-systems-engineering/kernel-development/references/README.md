# References

- Love, *Linux Kernel Development* — modules, locking, memory.
- Corbet et al., *Linux Device Drivers* — probe/remove, user copies.
- Kernel documentation — ABI, `lockdep`, `KASAN`, atomic sleep.
- `sys.linux-administration` — the running system.
- `sys.device-drivers` — the next layer down.

## Tool limits

`module.py` checks a declared acquire/release order. It does not parse C, does not
know which paths exist, and cannot see a missing release that was never listed. Its
value is that the order is written down and mechanically checked; the proof is
fault injection with lockdep and KASAN.
