#!/bin/bash
# Statusline: model name + context window usage %.
input=$(cat)
model=$(jq -r '.model.display_name // .model.id // "?"' <<<"$input")
effort=$(jq -r '.effort.level // empty' <<<"$input")
# Prefer CLI-provided percentage; fall back to computing from current_usage.
pct=$(jq -r '
  .context_window as $c
  | if $c.used_percentage != null then $c.used_percentage
    elif $c.current_usage != null and ($c.context_window_size // 0) > 0 then
      (($c.current_usage.input_tokens // 0)
       + ($c.current_usage.cache_creation_input_tokens // 0)
       + ($c.current_usage.cache_read_input_tokens // 0)) * 100 / $c.context_window_size
    else 0 end
  | floor' <<<"$input" 2>/dev/null)
# Share context use with hooks/session-nudge.sh.
sid=$(jq -r '.session_id // empty' <<<"$input")
[ -n "$sid" ] && { d=${NUDGE_STATE:-/tmp/cc-nudge}; mkdir -p "$d"; echo "${pct:-0}" > "$d/$sid.ctx"; }
printf '\033[93m%s\033[0m%b \033[93mctx %s%%\033[0m ' "$model" "${effort:+ \033[33m($effort)\033[0m}" "${pct:-0}"
