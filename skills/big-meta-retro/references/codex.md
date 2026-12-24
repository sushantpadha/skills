# Codex

- Resolve the config directory as `${CODEX_HOME:-$HOME/.codex}`. Look for JSONL rollouts under `sessions/` and `archived_sessions/` when present. Use `session_meta` for identity and project, and `turn_context` for the model when recorded. Review timestamped user messages, tool calls and results in the window. Match call IDs where present and count a call once if both a response record and an event describe it.
- If T3 Code thread tools are available, use the thread list and read tools to cover Codex threads missing from the local rollouts. Use thread or session IDs to avoid counting a session twice. Use separate cursors for independently collected sources and report any T3 threads the current environment cannot read.
- Read T3 Code user messages from the messages view and use activity for tool and run outcomes. Keep the two coverage counts separate and record pagination or text truncation.
- Inventory the effective global and project `AGENTS.md` files, `config.toml` and applicable project settings, skills, hooks, profiles, approvals and sandbox settings, and `codex mcp list` when available. Record the configured model or model provider separately from the model observed in a session.
- Back up the Codex config before an approved edit and follow symlinks to managed instructions. Use the harness management tool for settings it owns, such as T3 Code MCP servers.
