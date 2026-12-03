# Example: the unwind that leaks

```sh
python3 tools/module.py check --init "alloc,lock,register" \
  --exit "deregister,unlock,free"
# valid unwind  deregister <- unlock <- free
```

Reverse order. The common bug:

```sh
python3 tools/module.py check --init "alloc,lock" --exit "free,unlock"
# INVALID unwind
#   - position 1: expected 'unlock', found 'free'
```

Freeing before unlocking leaves the lock's bookkeeping pointing at freed memory —
a use-after-free that only fires on the error path, which is the path least tested.

## Partial failure

Probe acquires `alloc`, `lock`, `register`. If `register` fails, unwind `lock` then
`free`. If `lock` fails, unwind `free` only. Each `goto` label corresponds to a
prefix, and the checker's expected list is exactly that prefix reversed.

## Context trap

A driver takes a spinlock and calls a function that may sleep (an allocation with
`GFP_KERNEL`, a mutex, a blocking I/O). It works until the allocator needs to
reclaim, then hangs with interrupts disabled. No amount of testing under light load
finds it; `lockdep` with `CONFIG_DEBUG_ATOMIC_SLEEP` does.
