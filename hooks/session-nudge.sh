#!/usr/bin/env bash
# UserPromptSubmit hook. Prints a one-line nudge into Claude's context:
# - once a week, on the first prompt of a session: run a retro
# - after 3 corrections in a session: save the rule
# - at 60% context use: hand off to a fresh session
# Per-session counters live in /tmp and reset on reboot. statusline.sh writes
# the context percentage to $dir/<session>.ctx.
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

corr=$(cat "$dir/$sid.c" 2>/dev/null || echo 0)
if grep -qiE '(too long|shorter|simplify|trim|overdone|overcomplicat|keep it (simple|minimal)|^no[ ,.]|wrong|i said|again|revert|bring back|not what i)' <<<"$prompt"; then
  corr=$((corr + 1)); echo "$corr" > "$dir/$sid.c"
  [ "$corr" -eq 3 ] && echo "Nudge: the user has corrected you 3 times this session. Restate their standing rule in one line and offer to save it to CLAUDE.md or a skill."
fi

ctx=$(cat "$dir/$sid.ctx" 2>/dev/null || echo 0)
if [ "${ctx:-0}" -ge 60 ] && [ ! -e "$dir/$sid.h" ]; then
  touch "$dir/$sid.h"
  echo "Nudge: this session has used ${ctx}% of its context. Suggest the user type /handoff (Matt's skill) and continue in a fresh session, or /clear if the next task is unrelated."
fi
exit 0
