# CLAUDE.md

This repo stores my agent skills, forks of other skills, and global agent docs. It holds a record of what I use and how, with one-line justifications. It holds no notes or opinions.

- Put each skill I write in `skills/<name>/SKILL.md`. Name it with a `big-` prefix, so it is never confused with an installed skill.
- Put global agent docs in `agent-docs/`. `install.sh` links them into `~/.claude/`.
- Write agent docs (skills, `CLAUDE.md`, `AGENTS.md`) with the `writing-for-agents` skill for structure and `~/.agents/skills/unslop/SKILL.md` for sentences.
- Write human docs (README, guides, comments) with the `big-human-docs` skill. Check for non-ASCII with `grep -nP '[^\x00-\x7F]' FILE`.
- Set `disable-model-invocation: true` on a new skill unless it should start by itself.
- Keep `~/.agents/skills/` as the agent-neutral location. `install.sh` links `~/.claude/skills/` to it with a relative link.
- When the list of outside skills in `README.md` changes, update its "Last updated" date.
- Before committing, check that no skill or doc contains an API key, token or other secret.
