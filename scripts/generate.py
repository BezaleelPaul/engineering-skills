"""Generate and validate the ESR engineering taxonomy.

Source of truth: taxonomy/divisions/*.yaml
Outputs:
  docs/TAXONOMY.md
  docs/divisions/<NN>-<slug>.md
  taxonomy/engineering-taxonomy.json
  taxonomy/inventory.csv

Usage:
  python3 scripts/generate.py           # validate + write outputs
  python3 scripts/generate.py --check   # validate only
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: python3 -m pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "taxonomy" / "divisions"
DOCS = ROOT / "docs"
LEVELS = ("basic", "intermediate", "advanced", "expert")
LEVEL_LABEL = {
    "basic": "L1 Basic",
    "intermediate": "L2 Intermediate",
    "advanced": "L3 Advanced",
    "expert": "L4 Expert",
}
REQUIRED_DIVISION_KEYS = ("division", "slug", "title", "summary", "subdomains")
REQUIRED_SUBDOMAIN_KEYS = ("id", "title", "levels", "prerequisites", "sources")


class TaxonomyError(Exception):
    pass


def load_divisions() -> list[dict]:
    files = sorted(SRC.glob("*.yaml"))
    if not files:
        raise TaxonomyError(f"no division files found in {SRC}")
    divisions = []
    for path in files:
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            raise TaxonomyError(f"{path.name}: invalid YAML: {exc}") from exc
        if not isinstance(data, dict):
            raise TaxonomyError(f"{path.name}: expected a mapping at top level")
        data["_file"] = path.name
        divisions.append(data)
    return divisions


def validate(divisions: list[dict]) -> list[str]:
    errors: list[str] = []
    numbers: dict[int, str] = {}
    slugs: dict[str, str] = {}
    subdomains: dict[str, dict] = {}
    prefix_by_division: dict[str, str] = {}

    for div in divisions:
        name = div.get("_file", "?")
        for key in REQUIRED_DIVISION_KEYS:
            if key not in div:
                errors.append(f"{name}: missing division key '{key}'")
        if errors and any(name in e for e in errors):
            continue
        num = div["division"]
        if not isinstance(num, int) or not 1 <= num <= 99:
            errors.append(f"{name}: 'division' must be an integer 1-99")
        elif num in numbers:
            errors.append(f"{name}: duplicate division number {num} (also {numbers[num]})")
        else:
            numbers[num] = name
        slug = div["slug"]
        if not isinstance(slug, str) or slug != slug.lower().replace(" ", "-"):
            errors.append(f"{name}: 'slug' must be lowercase kebab-case")
        elif slug in slugs:
            errors.append(f"{name}: duplicate slug '{slug}' (also {slugs[slug]})")
        else:
            slugs[slug] = name

        subs = div.get("subdomains") or []
        if not isinstance(subs, list) or not subs:
            errors.append(f"{name}: 'subdomains' must be a non-empty list")
            continue

        prefix = None
        for sub in subs:
            sid = sub.get("id", "?")
            for key in REQUIRED_SUBDOMAIN_KEYS:
                if key not in sub:
                    errors.append(f"{name}/{sid}: missing subdomain key '{key}'")
            if "id" not in sub or "levels" not in sub:
                continue
            sid = sub["id"]
            if not isinstance(sid, str) or "." not in sid:
                errors.append(f"{name}: subdomain id '{sid}' must look like 'prefix.name'")
                continue
            if sid in subdomains:
                errors.append(f"{name}: duplicate subdomain id '{sid}'")
            subdomains[sid] = sub
            prefix = sid.split(".")[0]
            if not sub.get("title"):
                errors.append(f"{name}/{sid}: empty title")
            levels = sub["levels"]
            if not isinstance(levels, dict):
                errors.append(f"{name}/{sid}: 'levels' must be a mapping")
            else:
                for lvl in LEVELS:
                    text = levels.get(lvl)
                    if not isinstance(text, str) or not text.strip():
                        errors.append(f"{name}/{sid}: missing/empty '{lvl}' competency")
                extra = set(levels) - set(LEVELS)
                if extra:
                    errors.append(f"{name}/{sid}: unknown levels {sorted(extra)}")
            prereqs = sub.get("prerequisites")
            if not isinstance(prereqs, list):
                errors.append(f"{name}/{sid}: 'prerequisites' must be a list")
            sources = sub.get("sources")
            if not isinstance(sources, list) or not sources:
                errors.append(f"{name}/{sid}: 'sources' must be a non-empty list")
            else:
                for src in sources:
                    if not isinstance(src, dict) or not src.get("name"):
                        errors.append(f"{name}/{sid}: every source needs a 'name'")
        if prefix:
            if prefix in prefix_by_division:
                errors.append(
                    f"{name}: id prefix '{prefix}' already used by "
                    f"{prefix_by_division[prefix]}"
                )
            else:
                prefix_by_division[prefix] = div["slug"]

    # prerequisite existence + self reference
    for sid, sub in subdomains.items():
        for pre in sub.get("prerequisites") or []:
            if pre == sid:
                errors.append(f"{sid}: lists itself as a prerequisite")
            elif pre not in subdomains:
                errors.append(f"{sid}: unknown prerequisite '{pre}'")

    # cycle detection
    graph = {
        sid: [p for p in (sub.get("prerequisites") or []) if p in subdomains]
        for sid, sub in subdomains.items()
    }
    state: dict[str, int] = {}

    def visit(node: str, stack: list[str]) -> None:
        state[node] = 1
        stack.append(node)
        for nxt in graph.get(node, []):
            if state.get(nxt) == 1:
                cycle = " -> ".join(stack[stack.index(nxt):] + [nxt])
                errors.append(f"prerequisite cycle: {cycle}")
            elif state.get(nxt, 0) == 0:
                visit(nxt, stack)
        stack.pop()
        state[node] = 2

    for node in graph:
        if state.get(node, 0) == 0:
            visit(node, [])

    return errors


def stats(divisions: list[dict]) -> dict:
    subdomains = [s for d in divisions for s in d["subdomains"]]
    sources = [src for s in subdomains for src in s["sources"]]
    prereqs = [p for s in subdomains for p in s["prerequisites"]]
    return {
        "divisions": len(divisions),
        "subdomains": len(subdomains),
        "competencies": len(subdomains) * len(LEVELS),
        "sources": len(sources),
        "prerequisite_edges": len(prereqs),
        "expert_competencies": len(subdomains),
    }


def render_index(divisions: list[dict], st: dict) -> str:
    lines = [
        "# Master Engineering Taxonomy v1",
        "",
        "> Generated from `taxonomy/divisions/*.yaml` by `scripts/generate.py`.",
        "> Do not edit this file by hand.",
        "",
        f"**{st['divisions']} divisions · {st['subdomains']} subdomains · "
        f"{st['competencies']} graded competencies · {st['sources']} cited sources · "
        f"{st['prerequisite_edges']} prerequisite edges**",
        "",
        "Each subdomain carries four graded competencies (basic → expert), its",
        "prerequisites, and the sources the methodology is drawn from. A level is a",
        "*demonstrated* capability, not a reading list.",
        "",
        "## Divisions",
        "",
        "| # | Division | Subdomains | Document |",
        "|---:|---|---:|---|",
    ]
    for div in sorted(divisions, key=lambda d: d["division"]):
        fname = f"{div['division']:02d}-{div['slug']}.md"
        lines.append(
            f"| {div['division']:02d} | {div['title']} | {len(div['subdomains'])} | "
            f"[{fname}](divisions/{fname}) |"
        )
    lines += [
        "",
        "## Progression model",
        "",
        "| Level | Depth | Verification |",
        "|---|---|---|",
        "| 1 Basic | terminology, principles, single-tool use | explain + solve a set problem |",
        "| 2 Intermediate | build a working system to an accepted standard | artifact passes a checklist/test |",
        "| 3 Advanced | optimise under real constraints, make trade-offs | measured result + written rationale |",
        "| 4 Expert | create new methods or architectures | novel, reviewed, replicated result |",
        "",
        "## How the map is used",
        "",
        "1. Pick a division and read its document.",
        "2. Walk prerequisites backwards before starting a subdomain.",
        "3. Level 1–2 become executable skills first; level 3–4 need real artifacts",
        "   before they can be claimed.",
        "4. Every skill generated from this map must cite the subdomain id in its",
        "   `metadata.yaml` (`taxonomy_refs`).",
        "",
        "## Division index",
        "",
    ]
    for div in sorted(divisions, key=lambda d: d["division"]):
        lines.append(f"### {div['division']:02d} — {div['title']}")
        lines.append("")
        lines.append(div["summary"].strip())
        lines.append("")
        for sub in div["subdomains"]:
            pre = ", ".join(f"`{p}`" for p in sub["prerequisites"]) or "—"
            lines.append(f"- **{sub['id']}** — {sub['title']} _(prereq: {pre})_")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_division(div: dict) -> str:
    lines = [
        f"# {div['division']:02d} — {div['title']}",
        "",
        div["summary"].strip(),
        "",
        "| Subdomain | Level | Competency |",
        "|---|---|---|",
    ]
    for sub in div["subdomains"]:
        for lvl in LEVELS:
            text = " ".join(sub["levels"][lvl].split())
            lines.append(f"| `{sub['id']}` | {LEVEL_LABEL[lvl]} | {text} |")
    lines += ["", "## Prerequisites and sources", ""]
    for sub in div["subdomains"]:
        lines.append(f"### {sub['title']} (`{sub['id']}`)")
        lines.append("")
        pre = ", ".join(f"`{p}`" for p in sub["prerequisites"]) or "none"
        lines.append(f"- **Prerequisites:** {pre}")
        for src in sub["sources"]:
            url = src.get("url")
            kind = src.get("kind", "reference")
            if url:
                lines.append(f"- **Source ({kind}):** [{src['name']}]({url})")
            else:
                lines.append(f"- **Source ({kind}):** {src['name']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_outputs(divisions: list[dict], st: dict) -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    (DOCS / "divisions").mkdir(parents=True, exist_ok=True)
    (DOCS / "TAXONOMY.md").write_text(render_index(divisions, st), encoding="utf-8")

    for div in divisions:
        fname = f"{div['division']:02d}-{div['slug']}.md"
        (DOCS / "divisions" / fname).write_text(render_division(div), encoding="utf-8")

    payload = {
        "schema": "esr-taxonomy/1",
        "stats": st,
        "levels": list(LEVELS),
        "divisions": [
            {
                "division": d["division"],
                "slug": d["slug"],
                "title": d["title"],
                "summary": " ".join(d["summary"].split()),
                "subdomains": [
                    {
                        "id": s["id"],
                        "title": s["title"],
                        "levels": {k: " ".join(s["levels"][k].split()) for k in LEVELS},
                        "prerequisites": s["prerequisites"],
                        "sources": s["sources"],
                    }
                    for s in d["subdomains"]
                ],
            }
            for d in sorted(divisions, key=lambda d: d["division"])
        ],
    }
    (ROOT / "taxonomy" / "engineering-taxonomy.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )

    with (ROOT / "taxonomy" / "inventory.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["division", "division_slug", "subdomain_id", "subdomain", "level",
             "competency", "prerequisites", "sources"]
        )
        for d in sorted(divisions, key=lambda d: d["division"]):
            for s in d["subdomains"]:
                for lvl in LEVELS:
                    writer.writerow([
                        f"{d['division']:02d}",
                        d["slug"],
                        s["id"],
                        s["title"],
                        lvl,
                        " ".join(s["levels"][lvl].split()),
                        ";".join(s["prerequisites"]),
                        ";".join(src["name"] for src in s["sources"]),
                    ])


def main(argv: list[str]) -> int:
    check_only = "--check" in argv
    try:
        divisions = load_divisions()
        errors = validate(divisions)
    except TaxonomyError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        print(f"\n{len(errors)} error(s); nothing written.", file=sys.stderr)
        return 1
    st = stats(divisions)
    if check_only:
        print(
            f"OK: {st['divisions']} divisions, {st['subdomains']} subdomains, "
            f"{st['competencies']} competencies, {st['sources']} sources, "
            f"{st['prerequisite_edges']} prerequisite edges"
        )
        return 0
    write_outputs(divisions, st)
    print(
        f"wrote docs/TAXONOMY.md, {st['divisions']} division docs, "
        f"engineering-taxonomy.json and inventory.csv "
        f"({st['subdomains']} subdomains / {st['competencies']} competencies)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
