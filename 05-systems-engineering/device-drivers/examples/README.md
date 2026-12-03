# Example: the register write that cleared the enable bit

```sh
python3 tools/driver.py field --value 0x1234 --offset 4 --width 3
# field 3  mask 0x70
```

```sh
python3 tools/driver.py set --value 0x1234 --offset 4 --width 3 --field-value 5
# 0x1234 -> 0x1254
```

Only bits 4–6 changed. Writing `5` directly would give `0x0005` and clear every
other field — including, in a real device, the enable bit that made the write
meaningful in the first place.

```sh
python3 tools/driver.py ring --capacity 1024 --head 1100 --tail 100
# occupancy 1000/1024  free 24
```

Twenty-four slots free. A driver that enqueues 32 without checking overruns by
eight and corrupts the oldest in-flight entries; the symptom appears downstream as
malformed data, not at the enqueue.

## The ordering trap

The device sees the descriptor only after the doorbell write. Without a write
barrier, the CPU may publish the doorbell before the descriptor contents, and the
device reads stale memory. It works on a fast machine with a strong memory model
and fails elsewhere — which is the worst kind of portability bug.
