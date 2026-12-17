---
name: big-meta-retro
description: Reviews all Claude conversations since the last run and proposes changes to my global setup. Covers CLAUDE.md, settings, skills, plugins, MCP servers and hooks, plus new tools found online. Can chart daily usage by model.
disable-model-invocation: true
---

# Meta retro

Read every conversation since the last meta retro, compare it with my global setup, and write one report of proposed changes. Apply only the changes I approve.

Resolve the Claude config directory with `claude_dir=${CLAUDE_CONFIG_DIR:-$HOME/.claude}` before running commands that use `$claude_dir`.

## Hard rules

- Propose first. Change files only after I pick items from the report.
- Back up `$claude_dir/settings.json` to `settings.json.bak` before you edit it.
- Global agent docs live in `/mnt/linuxdata/projects/skills/agent-docs/`, and hook scripts in `/mnt/linuxdata/projects/skills/hooks/`. Edit both there, since `$claude_dir/` holds links to them.
- Every proposal cites evidence: a session id with a short quote, a usage count, or a URL.
- Leave secrets out of the report. That covers API keys, tokens and `env` values.

## Steps

1. **Set the window.** The window starts at the mtime of `$claude_dir/.last-meta-retro`, or 14 days ago if the file is missing. List its transcripts with `find "$claude_dir/projects" -name '*.jsonl' -newer <stamp>`. Done when you have the file count per project.

2. **Collect the built-in reports.** `/insights` and `/skill-doctor` are built-in commands, so only I can run them. Ask me to type both, and wait. In the same message, ask: "Also chart daily usage by model? This keeps a CSV and a chart of prompts, tool calls and tokens." Ask both now, so the later steps need no input.
   - `/insights` writes per-session counts to `$claude_dir/usage-data/session-meta/*.json`, and goals, outcomes and `friction_counts` to `facets/*.json`. Read the files for sessions in the window, and use their friction in step 4.
   - `/skill-doctor` prints a health report on the installed skills. Use its findings in step 5.
   - On yes to the chart, read [references/usage-stats.md](references/usage-stats.md) and follow it through the run.

3. **Inventory the setup.** Give each item one row:
   - `$claude_dir/CLAUDE.md` and the files it imports
   - the `hooks`, `enabledPlugins` and `permissions` in `$claude_dir/settings.json`, and the names of its `env` keys
   - skills in `~/.agents/skills/` and `$claude_dir/skills/`, and plugin skills from `$claude_dir/plugins/installed_plugins.json`
   - MCP servers from `claude mcp list`
   - hook scripts in `$claude_dir/hooks/`

   Done when every skill, plugin, MCP server and hook has a row.

4. **Mine the transcripts.** Send each project's transcripts to a `haiku` subagent. Ask it to parse them with `jq` and report these, in 300 words or fewer:
   - the count of each Skill call, each `mcp__*` tool call and each slash command
   - my corrections, quoted with the session id, and any correction I made more than once
   - hook output that I ignored, or that ran during a failure
   - tool errors and permission prompts that repeated
   - tasks I did by hand more than twice, which a skill or tool could do

   Done when every project in the window has a report.

5. **Score the setup.** Match the counts against the inventory.
   - **Remove or disable.** The item had zero uses in the window, overlaps a built-in or another installed skill, or causes harm. Harm means a hook that slows every prompt, or a skill I keep overriding.
   - **Change config.** A correction repeats and no rule covers it. A `CLAUDE.md` rule is one I contradict in the transcripts, or it is stale. A permission prompt repeats.
   - **Keep.** Everything else, listed in one line.

6. **Research.** Search the web for tools that fix the friction from step 4. Check the Claude Code changelog for built-ins that replace an installed item. Check skills.sh, `anthropics/skills`, `mattpocock/skills` and pstack in `cursor/plugins` for new or changed skills. Suggest a new skill, MCP server or tool only with the friction it fixes and a source URL. Done when each friction has a candidate or "none found".

7. **Write the report** to `$claude_dir/meta-retros/<YYYY-MM-DD>/report.md`. Use the sections Remove or disable, Change config, Add, Keep and Questions, plus Usage if I asked for the chart in step 2. Number each item and give the exact change: the file, the line and the command. Apply `big-human-docs`.

8. **Ask and apply.** Show me the numbered list and ask which items to apply. Apply the ones I pick, then run `touch "$claude_dir/.last-meta-retro"`. Report what changed, and whether the files in this repo need a commit.
