#!/usr/bin/env bash
# Link every skill into ~/.agents/skills and ~/.claude/skills, agent-docs into ~/.claude, and hooks into ~/.claude/hooks.
# Safe to re-run. Re-run it after moving this folder to re-point the links.
set -euo pipefail
repo=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/.agents/skills ~/.claude/skills

link() { # link SRC DEST
  [ -e "$2" ] && [ ! -L "$2" ] && mv "$2" "$2.bak"
  ln -sfn "$1" "$2"
}

for s in "$repo"/skills/*/; do
  n=$(basename "$s")
  link "${s%/}" ~/.agents/skills/"$n"
  link ../../.agents/skills/"$n" ~/.claude/skills/"$n"
  echo "skill  $n"
done
for f in "$repo"/agent-docs/*; do
  link "$f" ~/.claude/"$(basename "$f")"
  echo "doc    $(basename "$f")"
done
# Link hook files one by one, so runtime state and logs stay in ~/.claude/hooks.
# _lib holds only code, so it is linked whole.
cd "$repo/hooks"
for f in $(find . -path ./_lib -prune -o -type f -print) ./_lib; do
  f=${f#./}
  mkdir -p ~/.claude/hooks/"$(dirname "$f")"
  link "$repo/hooks/$f" ~/.claude/hooks/"$f"
  echo "hook   $f"
done
[ -d "$repo/.git" ] && ln -sfn ../../scripts/check.sh "$repo/.git/hooks/pre-commit" && echo "git    pre-commit"
