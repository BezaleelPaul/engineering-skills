# Engineering Skills Repository (ESR)

A structured, machine-readable inventory of engineering capability — from
electrical fundamentals to semiconductor fabrication — designed so an AI agent
can *execute*, *evaluate* and *improve* engineering work rather than merely
describe it.

**Status: Master Engineering Taxonomy v1** — the complete map exists and is
validated. Skill authoring starts after the map, not before.

## What is here

```
00-governance/          skill standard, QA gates, attribution rules, taxonomy navigator
01-19/                   engineering divisions (see docs/TAXONOMY.md)
20-benchmarks/           evaluation tasks and results
taxonomy/                source of truth: division YAML + generated JSON/CSV
docs/                    generated taxonomy documents
scripts/                 taxonomy generator + validator
```

## The four levels

Every competency is written at four depths, and each level must be *verifiable*:

| Level | Question it answers | Evidence |
|---|---|---|
| 1 Basic | Do you understand the terms and principles? | can explain and solve textbook problems |
| 2 Intermediate | Can you build a working system to standard? | artifact passes a defined check |
| 3 Advanced | Can you make architectural trade-offs under real constraints? | measured improvement + rationale |
| 4 Expert | Can you create a method that did not exist? | novel result, reviewed and replicated |

## Install into an agent

```sh
./scripts/install-skills.sh          # symlink every skill into the catalog
```

The script discovers any directory containing a `SKILL.md`, so adding a skill
does not require editing it. Both `agy` and OpenCode pick the catalog up
immediately.

## Pilot skills (first wave)

| Skill | Division | Level | Executable check |
|---|---|---:|---|
| `algorithm-selection` | 01 Computer Science | 2 | `tools/bench_scale.py` fits measured growth |
| `circuit-analysis` | 06 Electrical | 2 | `tools/divider.py` divider/RC with tolerance |
| `pcb-impedance-design` | 07 Electronics | 2 | `tools/impedance.py` width solver + delay |
| `rtl-design-review` | 09 Semiconductor | 2 | `tools/rtl_lint.py` assignment/latch rules |
| `statistical-inference` | 18 Research | 2 | `tools/power.py` sample size + MDE |
| `git-history-safety` | 19 Tools | 2 | `tools/preflight.sh` repo/branch gate |

Each has fundamentals, a numbered procedure, a worked example, references,
tests that fail on a plausible mistake, and an honest `unbenchmarked` protocol.
Run them with:

```sh
python3 scripts/validate_repo.py
```


## Work with the taxonomy

```sh
python3 -m pip install -r requirements.txt
python3 scripts/generate.py            # regenerate docs/, JSON and CSV from taxonomy/divisions/*.yaml
python3 scripts/generate.py --check    # validate only (used in CI)
python3 scripts/inventory.py --level 2 --division 07   # query the inventory
```

`taxonomy/divisions/*.yaml` is the single source of truth. Never edit
`docs/TAXONOMY.md` by hand — it is generated.

## Principles

1. **Evidence over claims.** A competency is only listed if there is a real
   artifact, method or standard that demonstrates it.
2. **Execution over explanation.** Every skill must eventually ship a procedure,
   a test and a benchmark, not just prose.
3. **Attribution is mandatory.** Methodology is traced to its source
   (standard, paper, repository or practitioner) in `sources`.
4. **Nothing is deleted.** Superseded skills are marked `status: deprecated`
   with a pointer to the replacement.
5. **No invented expertise.** Where the repository lacks verified content, the
   skill says so explicitly and lists what is missing.

## Licensing

Repository content is CC BY 4.0; code and scripts are MIT. Third-party
methodology is cited, never copied wholesale — see
`00-governance/engineering-attribution/`.
