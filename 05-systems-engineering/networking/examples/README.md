# Example: VLSM plan and an overlap check

```sh
python3 tools/subnet.py info 10.0.0.0/24
# network 10.0.0.0  broadcast 10.0.0.255  usable 254

python3 tools/subnet.py plan 10.0.0.0/24 --hosts 100,50,20
# 10.0.0.0/25      requested 100  usable 126
# 10.0.0.128/26    requested  50  usable  62
# 10.0.0.192/27    requested  20  usable  30
```

Free space: `10.0.0.224/27` (30 usable). A later 25-host request fits; a 40-host
request does not, which is exactly the trade the plan makes visible.

## Overlap check before assignment

```sh
python3 tools/subnet.py overlap 10.0.0.0/24 10.0.0.128/25
# OVERLAP  (exit 1)
```

That second range is inside the first; assigning it would create two owners for
the same addresses.

## Input order does not matter

The allocator sorts largest-first, so the plan is identical regardless of the
order requested:

```sh
python3 tools/subnet.py plan 10.0.0.0/24 --hosts 20,50,100
# 10.0.0.0/25      requested 100  usable 126
# 10.0.0.128/26    requested  50  usable  62
# 10.0.0.192/27    requested  20  usable  30
```
