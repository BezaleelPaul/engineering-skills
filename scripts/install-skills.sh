#!/usr/bin/env bash
# Install the ESR governance skills into the shared Antigravity/OpenCode catalog.
# Idempotent: symlinks are replaced, not duplicated.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CATALOG="${GEMINI_CONFIG_DIR:-$HOME/.gemini/config}/skills"
OPENCODE="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills"

SKILLS=(
  "00-governance/engineering-skill-standard:engineering-skill-standard"
  "00-governance/engineering-skill-quality-assurance:engineering-skill-quality-assurance"
  "00-governance/engineering-attribution:engineering-attribution"
  "00-governance/engineering-taxonomy:engineering-taxonomy"
)

mkdir -p "$CATALOG" "$OPENCODE"

for entry in "${SKILLS[@]}"; do
  src="${entry%%:*}"
  name="${entry##*:}"
  if [[ ! -f "$ROOT/$src/SKILL.md" ]]; then
    echo "skip $name (missing $src/SKILL.md)" >&2
    continue
  fi
  ln -sfn "$ROOT/$src" "$CATALOG/$name"
  ln -sfn "$ROOT/$src" "$OPENCODE/$name"
  echo "linked $name"
done

echo "catalog: $CATALOG"
echo "opencode: $OPENCODE"
echo "verify with: agy-skills count"
