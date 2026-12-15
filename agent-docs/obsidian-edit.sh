#!/usr/bin/env bash
# $VISUAL wrapper: edit the given file in Obsidian, return when Enter is pressed.
set -eu
vault=/mnt/data/vault
dir=_prompts
src=$1
name=prompt-$(date +%s).md
mkdir -p "$vault/$dir"
cp "$src" "$vault/$dir/$name"
xdg-open "obsidian://open?vault=$(basename "$vault")&file=$dir/${name%.md}" >/dev/null 2>&1
printf 'Edit in Obsidian, press Enter here when done. ' >/dev/tty
read -r _ </dev/tty
cp "$vault/$dir/$name" "$src"
rm -f "$vault/$dir/$name"
