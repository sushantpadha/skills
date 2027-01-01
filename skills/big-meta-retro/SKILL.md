---
name: big-meta-retro
description: Review recent coding agent sessions and propose changes to the shared setup and individual harnesses.
disable-model-invocation: true
---

# Meta retro

Review coding agent sessions across harnesses and write one report. Apply only the changes I approve. Keep credentials, raw settings values containing secrets, and private reasoning out of the report and any delegated work.

1. **Set scope and window.** Include every configured harness with accessible session records unless I name a subset. Read [Claude Code](references/claude-code.md) and [Codex](references/codex.md) for those harnesses. For another harness, use its documented session export or a transcript I provide. Record the sources, session counts, and any inaccessible history. Use the run start time as the window end. For each source, use its last completed review from `${XDG_STATE_HOME:-$HOME/.local/state}/big-meta-retro/cursors/`, or look back 14 days on its first run. Use the Claude legacy marker only as described in its reference.
2. **Collect evidence.** Review sessions with activity in the window. Group by harness and project, and deduplicate by session ID within each harness. Exclude approval replays, duplicate delegation messages and synthetic evaluations from human prompt counts. Count skills, tools, and commands where the records support it. Record repeated corrections, manual steps, hook problems, tool errors, and permission prompts. Capture the model only where recorded. Give each finding a session ID and a short excerpt or count. Record gaps instead of inferring metrics or treating unavailable history as zero use.
3. **Inventory the setup.** List shared instructions, skills, hooks and MCP servers once. Resolve symlinks to find the file to edit. Add the settings and integrations from each harness reference. Compare the inventory with the evidence and identify what to keep, change, remove, or add. Recommend removal for zero use only when coverage supports it and the item has no required purpose. Research new tools only for observed friction. Cite the source for each suggestion.
4. **Write the report.** Save it under `${XDG_STATE_HOME:-$HOME/.local/state}/big-meta-retro/reports/<YYYY-MM-DD-HHMMSS>/report.md`. List coverage, shared findings, and harness-specific findings. Number each proposal and give the evidence, target file or command, and exact change. Use `big-human-docs`.
5. **Ask and apply.** Show me the numbered proposals. Apply only the items I pick and follow the harness backup instructions before editing settings. After I decide, record the window end in each fully reviewed source's cursor as an ISO 8601 timestamp. Leave a partial or inaccessible source's cursor where it was. Report what changed and which files need a commit.

At the end of weekly maintenance, mention `/big-reflect` once if it is installed. I use it separately to review my work and learning.
