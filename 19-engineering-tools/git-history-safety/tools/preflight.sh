#!/usr/bin/env bash
# Pre-flight check before rebase, history rewrite or force-push.
#
# Exit codes: 0 safe, 1 warnings (proceed with care), 2 blocked (fix first).
# Usage: preflight.sh [--json]
set -uo pipefail

json=0
[[ "${1:-}" == "--json" ]] && json=1

blocked=0
warn=0
notes=()

if ! git rev-parse --git-dir >/dev/null 2>&1; then
  echo "not a git repository" >&2
  exit 2
fi

branch="$(git branch --show-current 2>/dev/null || true)"
[[ -z "$branch" ]] && { blocked=1; notes+=("detached HEAD: create a branch before rewriting history"); }

dirty="$(git status --porcelain | wc -l | tr -d ' ')"
[[ "$dirty" != "0" ]] && { warn=1; notes+=("$dirty uncommitted path(s): commit or stash before rebase"); }

stashes="$(git stash list | wc -l | tr -d ' ')"
[[ "$stashes" != "0" ]] && { warn=1; notes+=("$stashes stash entr(y/ies): confirm you do not need them"); }

upstream="$(git rev-parse --abbrev-ref --symbolic-full-name '@{u}' 2>/dev/null || true)"
if [[ -z "$upstream" ]]; then
  warn=1
  notes+=("no upstream: pushing this branch will create a new remote branch")
else
  read -r behind ahead < <(git rev-list --left-right --count "HEAD...@{u}")
  [[ "$behind" != "0" ]] && { warn=1; notes+=("$behind commit(s) behind $upstream: rebase onto it first"); }
  [[ "$ahead" != "0" ]] && notes+=("$ahead commit(s) ahead of $upstream")
fi

if git rev-parse --verify -q ORIG_HEAD >/dev/null; then
  notes+=("ORIG_HEAD exists: 'git reset --hard ORIG_HEAD' undoes the last risky operation")
fi

status="safe"
[[ "$warn" == "1" ]] && status="warn"
[[ "$blocked" == "1" ]] && status="blocked"

if [[ "$json" == "1" ]]; then
  printf '{"branch":"%s","status":"%s","dirty":%s,"stashes":%s,' "$branch" "$status" "$dirty" "$stashes"
  printf '"upstream":"%s","notes":[' "$upstream"
  first=1
  for n in "${notes[@]:-}"; do
    [[ -z "$n" ]] && continue
    [[ "$first" == "0" ]] && printf ','
    printf '"%s"' "${n//\"/\\\"}"
    first=0
  done
  printf ']}\n'
else
  echo "branch:   ${branch:-<detached>}"
  echo "status:   $status"
  echo "dirty:    $dirty path(s)"
  echo "stashes:  $stashes"
  echo "upstream: ${upstream:-<none>}"
  for n in "${notes[@]:-}"; do [[ -n "$n" ]] && echo "  - $n"; done
fi

[[ "$blocked" == "1" ]] && exit 2
[[ "$warn" == "1" ]] && exit 1
exit 0
