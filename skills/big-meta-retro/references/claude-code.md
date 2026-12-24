# Claude Code

- Resolve the config directory as `${CLAUDE_CONFIG_DIR:-$HOME/.claude}`. Review its `projects/**/*.jsonl` transcripts. Group by project and use the session timestamps where present. If the `claude-code` cursor is missing, use the mtime of `.last-meta-retro` in this directory as the prior review time when present.
- Inventory `CLAUDE.md` and its imports, settings hooks, permissions, enabled plugins, env key names, skills, installed plugin metadata, hook scripts, and `claude mcp list` when available.
- If the current session can run Claude Code slash commands, ask me for `/insights` and `/skill-doctor`, and ask whether to chart daily usage by model. Use available reports from `usage-data/session-meta` and `usage-data/facets` as supporting evidence. If a command or report is unavailable, continue with the transcripts and record the gap. If I ask for the chart, read [Usage stats](usage-stats.md).
- Before editing `settings.json`, back it up to `settings.json.bak`. Follow links to the source files for managed instructions and hooks.
