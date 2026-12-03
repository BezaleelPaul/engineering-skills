# Query cookbook

All commands are relative to the repository root.

## Find the right subdomain

```sh
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py search "buck converter"
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py search "signal integrity"
```

`search` scans ids, titles and the competency text, so partial phrases work.

## Inspect one

```sh
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py show ee.power-electronics
```

Prints all four levels, prerequisites and sources.

## Order the work

```sh
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py path el.pcb-design
```

Returns a topological order: every prerequisite appears before the target.

## What comes next

```sh
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py next ee.circuit-fundamentals
```

## Inventory queries

```sh
python3 scripts/inventory.py --division 07
python3 scripts/inventory.py --level 3
python3 scripts/inventory.py --subdomain semi.verification
python3 scripts/inventory.py --search "safety"
```

## Scaffold from a subdomain

```sh
python3 scripts/new_skill.py --subdomain ee.power-electronics --name buck-converter-design
```

Creates the Standard v1 skeleton with the four competencies already embedded.
It refuses to overwrite an existing directory.

## Regenerate after edits

```sh
python3 scripts/generate.py --check   # fail fast
python3 scripts/generate.py           # write docs + JSON + CSV
```

## jq examples

```sh
# all level-4 competencies in robotics
jq -r '.divisions[] | select(.slug=="robotics-engineering")
       | .subdomains[] | "\(.id): \(.levels.expert)"' taxonomy/engineering-taxonomy.json

# every prerequisite edge
jq -r '.divisions[].subdomains[] | .id as $s | .prerequisites[] | "\($s) <- \(.)"'
```
