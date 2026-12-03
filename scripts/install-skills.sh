#!/usr/bin/env bash
# Install every ESR skill into the shared Antigravity/OpenCode catalog.
# Discovers any directory containing a SKILL.md, so new skills need no edit here.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CATALOG="${GEMINI_CONFIG_DIR:-$HOME/.gemini/config}/skills"
OPENCODE="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills"

mkdir -p "$CATALOG" "$OPENCODE"

count=0
while IFS= read -r md; do
  dir="$(dirname "$md")"
  name="$(awk -F': *' '/^name:/{print $2; exit}' "$md" | tr -d "\"'")"
  [[ -z "$name" ]] && { echo "skip $dir (no name in frontmatter)" >&2; continue; }
  # Never clobber a skill that belongs to another catalog: names are global.
  for target in "$CATALOG/$name" "$OPENCODE/$name"; do
    if [[ -e "$target" || -L "$target" ]]; then
      current="$(readlink -f "$target" 2>/dev/null || true)"
      if [[ "$current" != "$dir" ]]; then
        echo "COLLISION: $name already exists at $target -> $current" >&2
        echo "  rename this skill (directory and frontmatter name) and retry" >&2
        continue 2
      fi
    fi
  done
  ln -sfn "$dir" "$CATALOG/$name"
  ln -sfn "$dir" "$OPENCODE/$name"
  echo "linked $name"
  count=$((count + 1))
done < <(find "$ROOT" -mindepth 3 -maxdepth 3 -name SKILL.md \
           -not -path "*/.git/*" -not -path "*/node_modules/*" | sort)

echo "linked $count skill(s)"
echo "catalog:  $CATALOG"
echo "opencode: $OPENCODE"
echo "verify with: agy-skills count"
