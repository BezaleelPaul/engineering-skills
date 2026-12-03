# Example: finding and fixing a lock inversion

```sh
python3 tools/deadlock.py check --thread "index,stats" --thread "stats,index"
# 2 thread(s), 2 lock(s), 1 cycle(s)
#   DEADLOCK RISK: index -> stats -> index
# UNSAFE
```

Fix: both paths acquire `index` before `stats`.

```sh
python3 tools/deadlock.py check --thread "index,stats" --thread "index,stats"
# 2 thread(s), 2 lock(s), 0 cycle(s)
# SAFE
```

## Three-way cycle

```sh
python3 tools/deadlock.py check --thread "a,b" --thread "b,c" --thread "c,a"
#   DEADLOCK RISK: a -> b -> c -> a
```

Two-lock intuition fails here; the static cycle check does not.

## What the tool does not see

A callback invoked while holding `a` that takes `b`, and another path taking `b`
then `a`, is a real inversion that never appears in the stated sequences. List
callbacks and library locks explicitly, or the graph is incomplete.
