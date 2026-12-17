#!/usr/bin/env bash
# Install my skills, agent docs and hooks, plus the outside skill sets I use.
# This installer targets Claude Code and Codex only.
#   install.sh                  everything: mine, matt, pstack
#   install.sh mine             only this repo
#   install.sh matt pstack      only the named parts
# Safe to re-run. Re-run it after moving this folder to re-point the links.
set -euo pipefail
repo=$(cd "$(dirname "$0")" && pwd)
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
  mkdir -p "${CODEX_HOME:-$HOME/.codex}"
  link "$repo/agent-docs/AGENTS.md" "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
  echo "doc    Codex AGENTS.md"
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

# Skill names in the README table under heading $1, without a leading /.
listed() {
  awk -v h="$1" '$0 == h {f=1; next} /^## /{f=0} f' "$repo/README.md" \
    | sed -n 's/^| `\/\{0,1\}\([a-z0-9-]*\)`.*/\1/p'
}

# Install the skills listed under a README heading with the skills CLI.
# `npx skills update -g` updates them later.
npx_add() { # npx_add LABEL OWNER/REPO AGENT HEADING
  local names
  names=$(listed "$4")
  [ -n "$names" ] || { echo "$1: no skills found under '$4' in README.md" >&2; return 1; }
  if ! command -v npx >/dev/null; then
    echo "$1: skipped, npx is not on PATH" >&2
    return
  fi
  # shellcheck disable=SC2086 # one -s argument per skill name
  npx -y skills@latest add "$2" -g -y -a "$3" -s $names
}

# Matt Pocock's skills, as a Claude Code plugin. The plugin prefixes each skill
# with mattpocock-skills:, so it can't clash with a same-named skill.
install_matt() {
  if ! command -v claude >/dev/null; then
    echo "matt: skipped, claude is not on PATH" >&2
    return
  fi
  claude plugin install mattpocock-skills@claude-plugins-official
}

# pstack lives in cursor/plugins under pstack/. The codex agent's folder is
# ~/.agents/skills, where pstack has always gone.
install_pstack() {
  npx_add pstack cursor/plugins codex "## pstack"
}

for p in $parts; do
  case $p in
    mine|matt|pstack) "install_$p" ;;
    *) echo "unknown part '$p'. Parts: mine, matt, pstack" >&2; exit 1 ;;
  esac
done
