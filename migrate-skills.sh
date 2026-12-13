#!/usr/bin/env bash
# Re-point skill symlinks after moving the claude-skills folder.
# usage: migrate-skills.sh OLD_DIR NEW_DIR
# Run after moving the folder. Only links whose stored target starts with OLD_DIR are touched.
set -euo pipefail

[ $# -eq 2 ] || { echo "usage: $0 OLD_DIR NEW_DIR" >&2; exit 2; }
old=${1%/}
new=$(realpath -m "$2")
[ -d "$new" ] || { echo "new dir not found: $new" >&2; exit 1; }

agents=${AGENTS_SKILLS:-$HOME/.agents/skills}
claude=${CLAUDE_SKILLS:-$HOME/.claude/skills}
fail=0

for dir in "$agents" "$claude"; do
  [ -d "$dir" ] || continue
  for link in "$dir"/*; do
    [ -L "$link" ] || continue
    target=$(readlink "$link")
    case "$target" in
      "$old"/*) ;;
      *) continue ;;
    esac
    rel=${target#"$old"/}
    if [ ! -e "$new/$rel" ]; then
      echo "SKIP  $link: $new/$rel does not exist" >&2
      fail=1
      continue
    fi
    ln -sfn "$new/$rel" "$link"
    echo "OK    $link -> $new/$rel"
  done
done

# Report anything still dangling in the two skill dirs
for dir in "$agents" "$claude"; do
  [ -d "$dir" ] || continue
  while IFS= read -r broken; do
    echo "BROKEN $broken" >&2
    fail=1
  done < <(find "$dir" -maxdepth 1 -xtype l)
done

exit $fail
