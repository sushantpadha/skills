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

# Clone or update a shallow copy of one folder of a GitHub repo in the cache.
fetch() { # fetch OWNER/REPO DIR PATH
  if [ -d "$2/.git" ]; then
    git -C "$2" fetch -q --depth 1 origin
    git -C "$2" reset -q --hard FETCH_HEAD
  else
    git clone -q --depth 1 --filter=blob:none --sparse "https://github.com/$1" "$2"
    git -C "$2" sparse-checkout set "$3"
  fi
}

# Skill names in the README table under heading $1, without a leading /.
listed() {
  awk -v h="$1" '$0 == h {f=1; next} /^## /{f=0} f' "$repo/README.md" \
    | sed -n 's/^| `\/\{0,1\}\([a-z0-9-]*\)`.*/\1/p'
}

# Link each listed skill found under SRC_ROOT into DEST.
link_listed() { # link_listed LABEL HEADING SRC_ROOT DEST
  local names n d
  names=$(listed "$2")
  [ -n "$names" ] || { echo "$1: no skills found under '$2' in README.md" >&2; return 1; }
  for n in $names; do
    # Skills sit at SRC_ROOT/<name> or one folder down, as in SRC_ROOT/engineering/<name>.
    d=
    for c in "$3/$n" "$3"/*/"$n"; do
      case $c in */deprecated/*) continue ;; esac
      [ -f "$c/SKILL.md" ] && { d=$c; break; }
    done
    if [ -n "$d" ]; then
      link "$d" "$4/$n" "$skill_bak"
      printf '%-6s %s\n' "$1" "$n"
    else
      echo "$1 $n: not in upstream, skipped" >&2
    fi
  done
}

# Matt Pocock's skills: the ones in the README table, through the skills CLI into
# ~/.claude/skills. `npx skills update -g` updates them later.
install_matt() {
  local names
  names=$(listed "## Matt Pocock's skills")
  [ -n "$names" ] || { echo "matt: no skills found in README.md's table" >&2; return 1; }
  if ! command -v npx >/dev/null; then
    echo "matt   skipped: npx is not on PATH" >&2
    return
  fi
  # shellcheck disable=SC2086 # one -s argument per skill name
  npx -y skills@latest add mattpocock/skills -g -y -a claude-code -s $names
  if command -v claude >/dev/null && claude plugin list --json 2>/dev/null | grep -q '"mattpocock-skills@'; then
    echo "matt   the mattpocock-skills plugin is also installed, so Claude sees these skills twice." >&2
    echo "       Remove it with: claude plugin uninstall mattpocock-skills@claude-plugins-official" >&2
  fi
}

# pstack lives in cursor/plugins under pstack/: the ones in the README table, linked into ~/.agents/skills.
install_pstack() {
  mkdir -p "$cache"
  fetch cursor/plugins "$cache/cursor-plugins" pstack
  link_listed pstack "## pstack" "$cache/cursor-plugins/pstack/skills" ~/.agents/skills
}

for p in $parts; do
  case $p in
    mine|matt|pstack) "install_$p" ;;
    *) echo "unknown part '$p'. Parts: mine, matt, pstack" >&2; exit 1 ;;
  esac
done
