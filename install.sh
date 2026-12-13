#!/usr/bin/env bash
# Link every skill into ~/.agents/skills and ~/.claude/skills, and agent-docs into ~/.claude.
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
