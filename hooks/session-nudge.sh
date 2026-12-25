#!/usr/bin/env bash
# UserPromptSubmit hook. Prints a one-line nudge into Claude's context:
# - once a week, on the first prompt of a session: run a retro
# Set NUDGE_STATE to a scratch directory to test without touching real state.
in=$(cat)
sid=$(jq -r '.session_id // "x"' <<<"$in")
prompt=$(jq -r '.prompt // ""' <<<"$in")
dir=${NUDGE_STATE:-/tmp/cc-nudge}; mkdir -p "$dir"

# Subagent reports and harness notifications arrive as prompts. Skip them.
grep -qE '^(Another Claude session sent a message|\[SYSTEM NOTIFICATION)|<agent-message|<task-notification' <<<"$prompt" && exit 0

prompts=$(( $(cat "$dir/$sid.p" 2>/dev/null || echo 0) + 1 ))
echo "$prompts" > "$dir/$sid.p"

week=${NUDGE_STATE:-${CLAUDE_CONFIG_DIR:-$HOME/.claude}}/.last-retro-nudge
if [ "$prompts" -eq 1 ] && [ -z "$(find "$week" -mtime -7 2>/dev/null)" ]; then
  touch "$week"
  echo "Nudge: weekly retro due. Before starting, suggest the user type /big-meta-retro (all sessions since its last run, against the global setup). For one session, /retro (Matt's) or /big-report-retro after report work."
fi
exit 0
