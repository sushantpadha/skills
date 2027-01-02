#!/usr/bin/env bash
# Install my skills, agent docs and hooks, plus the outside skill sets I use.
# This installer targets Claude Code, Codex and Antigravity.
#   install.sh                  everything: mine, matt, pstack
#   install.sh mine             only this repo
#   install.sh matt pstack      only the named parts
# Safe to re-run. Re-run it after moving this folder to re-point the links.
set -euo pipefail
repo=$(cd "$(dirname "$0")" && pwd)
parts=${*:-mine matt pstack}
if [[ $parts == verify ]]; then exec python3 "$repo/scripts/verify-skills.py"; fi
claude_dir=$(realpath -m -- "${CLAUDE_CONFIG_DIR:-$HOME/.claude}")
mkdir -p ~/.agents/skills "$claude_dir/skills"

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
    link "$HOME/.agents/skills/$n" "$claude_dir/skills/$n" "$skill_bak"
    echo "skill  $n"
  done
  for f in "$repo"/agent-docs/*; do
    [ "$(basename "$f")" = antigravity-skills.json ] && continue
    link "$f" "$claude_dir/$(basename "$f")"
    echo "doc    $(basename "$f")"
  done
  mkdir -p "${CODEX_HOME:-$HOME/.codex}"
  link "$repo/agent-docs/AGENTS.md" "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
  echo "doc    Codex AGENTS.md"
  mkdir -p "$HOME/.gemini/config"
  link "$repo/agent-docs/AGENTS.md" "$HOME/.gemini/config/AGENTS.md"
  link "$repo/agent-docs/antigravity-skills.json" "$HOME/.gemini/config/skills.json"
  echo "doc    Antigravity AGENTS.md and skills.json"
  # Link hook files one by one, so runtime state and logs stay in the Claude config directory.
  # _lib holds only code, so it is linked whole.
  ( cd "$repo/hooks"
    for f in $(find . -path ./_lib -prune -o -type f -print) ./_lib; do
      f=${f#./}
      mkdir -p "$claude_dir/hooks/$(dirname "$f")"
      link "$repo/hooks/$f" "$claude_dir/hooks/$f"
      echo "hook   $f"
    done )
  mkdir -p "$HOME/.local/bin" && link "$repo/scripts/find-skill" "$HOME/.local/bin/find-skill"
  echo "bin    find-skill"
  link "$repo/skills/big-reflect/scripts/reflect.py" "$HOME/.local/bin/big-reflect"
  echo "bin    big-reflect"
  if [ -d "$repo/.git" ]; then
    ln -sfn ../../scripts/check.sh "$repo/.git/hooks/pre-commit"
    echo "git    pre-commit"
  fi
}

# Every skill name in the first column of the README table under heading $1.
# A row can list several, as in "`grilling`, `grill-with-docs`". Names carry no leading /.
listed() {
  awk -v h="$1" '$0 == h {f=1; next} /^## /{f=0} f' "$repo/README.md" \
    | awk -F'|' '/^\| `/ {print $2}' \
    | grep -Eo '`/?[a-z0-9-]+`' | tr -d '`/' || true
}

# Install the skills listed under a README heading with the skills CLI.
# `npx skills update -g` updates them later.
npx_add() { # npx_add LABEL OWNER/REPO HEADING
  local names n
  names=$(listed "$3")
  [ -n "$names" ] || { echo "$1: no skills found under '$3' in README.md" >&2; return 1; }
  if ! command -v npx >/dev/null; then
    echo "$1: skipped, npx is not on PATH" >&2
    return
  fi
  # shellcheck disable=SC2086 # one -s argument per skill name
  npx -y skills@latest add "$2" -g -y -a codex -s $names
  for n in $names; do
    [ -f "$HOME/.agents/skills/$n/SKILL.md" ] || { echo "$1: missing shared skill $n" >&2; return 1; }
    link "$HOME/.agents/skills/$n" "$claude_dir/skills/$n" "$skill_bak"
  done
}

# Use native plugins for Matt's skills to keep their namespaces and updates.
install_matt() {
  if command -v claude >/dev/null; then
    claude plugin install mattpocock-skills@claude-plugins-official
  else
    echo "matt: skipped Claude Code, claude is not on PATH" >&2
  fi
  # Codex reads only Codex plugin manifests, and Matt's repo ships a Claude one.
  # Install the listed skills with the skills CLI instead, into ~/.agents/skills.
  # Drop the Codex plugin from older runs, so Codex lists one copy of each skill.
  if command -v codex >/dev/null; then
    codex plugin remove mattpocock-skills@mattpocock >/dev/null 2>&1 || true
    codex plugin marketplace remove mattpocock >/dev/null 2>&1 || true
  fi
  local names
  names=$(listed "## Matt Pocock's skills")
  if ! command -v npx >/dev/null; then
    echo "matt: skipped Codex, npx is not on PATH" >&2
  elif [ -z "$names" ]; then
    echo "matt: no skills found under '## Matt Pocock's skills' in README.md" >&2
    return 1
  else
    # shellcheck disable=SC2086 # one -s argument per skill name
    npx -y skills@latest add mattpocock/skills -g -y -a codex -s $names
  fi
}

install_pstack_adapter() {
  local commit content target="$HOME/.agents/docs/harness/claude-code.md"
  local alias_path="$claude_dir/docs/harness/claude-code.md"
  commit=$(jq -er '[.skills[] | select(.source == "cursor/plugins" and (.skillPath | contains("pstack/"))) | .commit] | unique | if length == 1 then .[0] else error("Expected one pstack revision") end' "$HOME/.agents/.skill-lock.json")
  [[ $commit =~ ^[0-9a-f]{40}$ ]] || return 1
  content=$(curl -fsSL "https://raw.githubusercontent.com/cursor/plugins/$commit/pstack/docs/harness/claude-code.md")
  [[ $content == '# pstack in Claude Code'* ]] || return 1
  mkdir -p "$(dirname "$target")" "$(dirname "$alias_path")"
  printf '%s\n' "$content" > "$target"
  if ! [[ $alias_path -ef $target ]]; then
    ln -s "$target" "$alias_path"
  fi
}

# Install pstack once in ~/.agents/skills, then link it for Claude Code.
install_pstack() {
  npx_add pstack cursor/plugins "## pstack"
  install_pstack_adapter
}

for p in $parts; do
  case $p in
    policies) ;;
    adapter) install_pstack_adapter ;;
    mine|matt|pstack) "install_$p" ;;
    *) echo "unknown part '$p'. Parts: mine, matt, pstack" >&2; exit 1 ;;
  esac
done

sync_codex_policies() {
  local name dir file
  while read -r name; do
    dir="$HOME/.agents/skills/$name"
    [[ $name != unslop && -f "$dir/SKILL.md" ]] || continue
    sed -n '1,/^---$/p' "$dir/SKILL.md" | grep -Eq '^disable-model-invocation: +true *$' || continue
    file="$dir/agents/openai.yaml"
    if [[ -e $file ]]; then
      grep -Eq '^ +allow_implicit_invocation: +false *$' "$file" ||
        echo "Review existing Codex policy: $file" >&2
      continue
    fi
    mkdir -p "$dir/agents"
    printf 'policy:\n  allow_implicit_invocation: false\n' > "$file"
  done < <(
    for dir in "$repo"/skills/*/; do basename "$dir"; done
    listed "## Matt Pocock's skills"
    listed "## pstack"
  )
}

sync_codex_policies

python3 "$repo/scripts/manual-skills.py" "$claude_dir"

warn_installs() {
  local shared="$HOME/.agents/skills" legacy="${CODEX_HOME:-$HOME/.codex}/skills"
  local personal="$claude_dir/skills" dir path n
  local -a warnings=()
  for dir in "$shared" "$personal" "$legacy" "$HOME/.gemini/config/skills"; do
    for path in "$dir"/*; do
      if [ -L "$path" ] && [ ! -e "$path" ]; then
        warnings+=("Broken skill link: $path")
      fi
    done
  done
  for path in "$legacy"/*/SKILL.md; do
    [ -f "$path" ] || continue
    n=$(basename "$(dirname "$path")")
    if [ -f "$shared/$n/SKILL.md" ]; then
      warnings+=("Possible duplicate Codex skill: $path and $shared/$n/SKILL.md")
    else
      warnings+=("Legacy Codex skill (review): $path")
    fi
  done
  for path in "$shared"/*/SKILL.md; do
    [ -f "$path" ] || continue
    n=$(basename "$(dirname "$path")")
    if [ -e "$personal/$n" ] && ! [ "$path" -ef "$personal/$n/SKILL.md" ]; then
      warnings+=("Possible stale Claude skill: $personal/$n (differs from $shared/$n)")
    fi
  done
  # Each listed skill must reach Codex and Antigravity through $shared. Claude Code reads
  # its own folder for mine and pstack, and Matt's plugin cache for his skills.
  local matt pstack_names plugin_cache="$claude_dir/plugins/cache/claude-plugins-official/mattpocock-skills"
  matt=$(listed "## Matt Pocock's skills")
  pstack_names=$(listed "## pstack")
  while read -r n; do
    [ -n "$n" ] || continue
    [ -f "$shared/$n/SKILL.md" ] || warnings+=("Missing skill for Codex and Antigravity: $shared/$n")
    if grep -qx "$n" <<<"$matt"; then
      [ -n "$(find "$plugin_cache" -path "*/skills/*/$n/SKILL.md" -print -quit 2>/dev/null)" ] ||
        warnings+=("Missing Claude skill from Matt's plugin: $n (run ./install.sh matt)")
    else
      [ -e "$personal/$n/SKILL.md" ] || warnings+=("Missing Claude skill: $personal/$n")
    fi
  done < <(
    for dir in "$repo"/skills/*/; do basename "$dir"; done
    case " $parts " in *" matt "*) printf '%s\n' "$matt" ;; esac
    case " $parts " in *" pstack "*) printf '%s\n' "$pstack_names" ;; esac
  )
  if (("${#warnings[@]}")); then
    printf '\n=== INSTALL WARNINGS (review manually) ===\n' >&2
    printf 'WARNING: %s\n' "${warnings[@]}" >&2
  fi
}

warn_installs
