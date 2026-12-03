# Example: capability at three spreads

Spec 9.5–10.5, mean 10:

```sh
python3 tools/spc.py capability --mean 10 --sigma 0.15 --usl 10.5 --lsl 9.5
# Cp 1.111, Cpk 1.111 (marginal)
```

```sh
python3 tools/spc.py capability --mean 10 --sigma 0.10 --usl 10.5 --lsl 9.5
# Cp 1.667, Cpk 1.667 (capable)
```

```sh
python3 tools/spc.py capability --mean 10 --sigma 0.20 --usl 10.5 --lsl 9.5
# Cp 0.833, Cpk 0.833 (not capable)
```

Reading: at σ=0.15 the process is marginal — the next improvement project is
variation reduction. At σ=0.20 it is not capable; shipping on this process means
sorting, not quality.

## Off-centre case

Mean 10.3 with the same spec and σ=0.1 gives Cp 1.667 but Cpk 0.667 — the spread
is fine and the process is simply off-target. Recentring is cheap; reducing
variation is not. The two numbers tell you which problem you have.
