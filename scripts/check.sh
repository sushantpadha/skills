#!/usr/bin/env bash
# Repo checks. install.sh links this as .git/hooks/pre-commit.
# Run by hand with: scripts/check.sh
cd "$(git rev-parse --show-toplevel)" || exit 1
fail=0
err() { echo "check: $*" >&2; fail=1; }

# Human docs are plain ASCII.
grep -nP '[^\x00-\x7F]' README.md && err "non-ASCII in README.md"

# No secrets in tracked or staged text files.
git ls-files -z --cached --others --exclude-standard -- . ":!scripts/check.sh" \
  | xargs -0 grep -nIE 'sk-ant-[A-Za-z0-9_-]{10,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_|AKIA[0-9A-Z]{16}|xox[abpr]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY' \
  && err "possible secret above"

# Each skill: name matches folder, starts with big-, sets disable-model-invocation, has a README row.
for f in skills/*/SKILL.md; do
  dir=$(basename "$(dirname "$f")")
  name=$(sed -n 's/^name: *//p' "$f" | head -1)
  [ "$name" = "$dir" ] || err "$f: name '$name' does not match folder '$dir'"
  [[ $dir == big-* ]] || err "$f: name must start with big-"
  grep -qE '^disable-model-invocation: *(true|false)$' "$f" || err "$f: set disable-model-invocation to true or false"
  grep -qF "\`$dir\`" README.md || err "$dir: no row in README.md"
done

# Every "`x` skill" named in agent docs and skills is installed. Skipped when nothing is installed, as in CI.
claude_dir=${CLAUDE_CONFIG_DIR:-$HOME/.claude}
installed=$( { ls skills ~/.agents/skills "$claude_dir/skills" 2>/dev/null
  find "$claude_dir/plugins/cache" "${CODEX_HOME:-$HOME/.codex}/plugins/cache" -name SKILL.md -printf '%h\n' 2>/dev/null | sed 's|.*/||'; } | sort -u)
if [ -n "$(ls ~/.agents/skills 2>/dev/null)" ]; then
  for ref in $(grep -rhoP '`\K[a-z0-9:-]+(?=` skill)' agent-docs skills CLAUDE.md | sort -u); do
    grep -qx "${ref##*:}" <<<"$installed" || err "skill '$ref' is referenced but not installed"
  done
fi

exit $fail
