#!/usr/bin/env bash
# Install my skills, agent docs and hooks, plus the outside skill sets I use.
#   install.sh                  everything: mine, matt, pstack
#   install.sh mine             only this repo
#   install.sh matt pstack      only the named parts
# Safe to re-run. Re-run it after moving this folder to re-point the links.
set -euo pipefail
repo=$(cd "$(dirname "$0")" && pwd)
cache=${XDG_CACHE_HOME:-$HOME/.cache}/skill-sets
parts=${*:-mine matt pstack}
mkdir -p ~/.agents/skills ~/.claude/skills

link() { # link SRC DEST [BACKUP_DIR]: move a real file or folder at DEST aside, then link
  if [ -e "$2" ] && [ ! -L "$2" ]; then
    if [ -n "${3:-}" ]; then
      mkdir -p "$3" && mv "$2" "$3/$(basename "$2").$(date +%Y%m%d%H%M%S)"
    else
      mv "$2" "$2.bak"
    fi
  fi
  ln -sfn "$1" "$2"
}
# Skill folders backed up next to the others would load as duplicate skills.
skill_bak=~/.agents/skills-backup

install_mine() {
  for s in "$repo"/skills/*/; do
    n=$(basename "$s")
    link "${s%/}" ~/.agents/skills/"$n" "$skill_bak"
    link ../../.agents/skills/"$n" ~/.claude/skills/"$n" "$skill_bak"
    echo "skill  $n"
  done
  for f in "$repo"/agent-docs/*; do
    link "$f" ~/.claude/"$(basename "$f")"
    echo "doc    $(basename "$f")"
  done
  # Link hook files one by one, so runtime state and logs stay in ~/.claude/hooks.
  # _lib holds only code, so it is linked whole.
  ( cd "$repo/hooks"
    for f in $(find . -path ./_lib -prune -o -type f -print) ./_lib; do
      f=${f#./}
      mkdir -p ~/.claude/hooks/"$(dirname "$f")"
      link "$repo/hooks/$f" ~/.claude/hooks/"$f"
      echo "hook   $f"
    done )
  if [ -d "$repo/.git" ]; then
    ln -sfn ../../scripts/check.sh "$repo/.git/hooks/pre-commit"
    echo "git    pre-commit"
  fi
}

# Matt Pocock's skills come as a Claude Code plugin, which updates itself.
install_matt() {
  local id=mattpocock-skills@claude-plugins-official
  if ! command -v claude >/dev/null; then
    echo "matt   skipped: claude is not on PATH. Run: claude plugin install $id"
  elif claude plugin list --json 2>/dev/null | grep -q '"mattpocock-skills@'; then
    echo "matt   already installed"
  else
    # A fresh Claude Code may not know the official marketplace yet.
    claude plugin marketplace list --json 2>/dev/null | grep -q '"claude-plugins-official"' \
      || claude plugin marketplace add anthropics/claude-plugins-official
    claude plugin install "$id"
    echo "matt   installed $id"
  fi
}

# pstack lives in cursor/plugins under pstack/. Keep a shallow clone of only that
# folder in the cache, and link the skills listed in README.md's pstack table.
install_pstack() {
  local src=$cache/cursor-plugins names n
  if [ -d "$src/.git" ]; then
    git -C "$src" fetch -q --depth 1 origin
    git -C "$src" reset -q --hard FETCH_HEAD
  else
    mkdir -p "$cache"
    git clone -q --depth 1 --filter=blob:none --sparse https://github.com/cursor/plugins "$src"
    git -C "$src" sparse-checkout set pstack
  fi
  names=$(awk '/^## pstack/{f=1; next} /^## /{f=0} f' "$repo/README.md" | sed -n 's/^| `\([a-z0-9-]*\)`.*/\1/p')
  [ -n "$names" ] || { echo "pstack: no skills found in README.md's pstack table" >&2; return 1; }
  for n in $names; do
    if [ -d "$src/pstack/skills/$n" ]; then
      link "$src/pstack/skills/$n" ~/.agents/skills/"$n" "$skill_bak"
      echo "pstack $n"
    else
      echo "pstack $n: not in upstream, skipped" >&2
    fi
  done
}

for p in $parts; do
  case $p in
    mine|matt|pstack) "install_$p" ;;
    *) echo "unknown part '$p'. Parts: mine, matt, pstack" >&2; exit 1 ;;
  esac
done
