# AGENTS.md

This repo stores my agent skills, forks of other skills, global agent docs and Claude Code hooks. It holds a record of what I use and how, with one-line justifications. It holds no notes or opinions.

- Put each skill I write in `skills/<name>/SKILL.md`. Name it with a `big-` prefix, so it is never confused with an installed skill.
- Set `disable-model-invocation: true` on a new skill unless it should start by itself.
- Put global agent docs in `agent-docs/`. `install.sh` links them into `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/` and links the shared `AGENTS.md` into Codex's home.
- Put Claude Code hook code in `hooks/`. `install.sh` links each file into `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/hooks/`, so runtime state stays out of the repo. Register the hook in `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/settings.json` by hand.
- Add a README row for every new skill, agent doc or hook. When the list of outside skills changes, update its "Last updated" date.
- Write agent docs (skills, `CLAUDE.md`, `AGENTS.md`) with the `writing-for-agents` skill for structure and `~/.agents/skills/unslop/SKILL.md` for sentences.
- Write human docs (README, guides, comments) with the `big-human-docs` skill.
- Keep `~/.agents/skills/` as the agent-neutral location. `install.sh` links each managed skill into `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/`.
- `scripts/check.sh` runs as the pre-commit hook. It checks README ASCII, secrets, skill frontmatter, README rows and skill references. Fix what it reports; run it by hand after edits.
- Track tickets as GitHub Issues on `sushantpadha/skills`, using the `gh` CLI.
- Build a skill in this order: `skill-creator`, then `writing-for-agents` and `unslop` on the text, then the README row with `big-human-docs`, then `scripts/check.sh`.
