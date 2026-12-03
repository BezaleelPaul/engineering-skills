# Example: finding and breaking a cycle

```sh
python3 tools/deps.py report src --fail-on-cycle
# modules 42  edges 71  cycles 1
#   cycle: api.routes -> db.session -> api.schemas -> api.routes
```

Minimal break: move the shared types out of `api.schemas` into
`domain.types`, so `db` depends on `domain` and `api` depends on both.

```sh
python3 tools/deps.py report src --fail-on-cycle
# modules 43  edges 72  cycles 0
```

The extra module is not the goal; the one-way direction is.

## Recording the decision

```md
# ADR 014: extract domain.types
Context: db imported api.schemas for row types, creating a cycle.
Options: (a) duplicate types, (b) move types to a neutral module,
         (c) let db return dicts.
Decision: (b).
Consequences: +1 module, -1 cycle; domain.types has fan-in 6 and no imports.
Rollback: re-export from api.schemas for one release.
```
