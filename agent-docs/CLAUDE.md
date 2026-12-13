When writing an agent doc (a skill, CLAUDE.md or AGENTS.md), follow the `writing-for-agents` skill for structure and apply `~/.agents/skills/unslop/SKILL.md` to the sentences.

A project CLAUDE.md holds only project commands and pointers to docs. Global rules stay in `~/.claude/CLAUDE.md`.

## Prose

- Write short. Make a first draft of prose, a report section or a comment half the length you would pick. I ask for "shorter" far more often than "longer".
- When editing my text, keep my wording and voice. Change only the sentences the request names.
- For human-facing prose, use the `big-human-docs` skill.

## Scope

- Make the minimal diff: the asked change, in the asked file or section. Name a wider fix in one line and wait for my answer.
- When I ask a question, answer it and stop. Start editing after I say go.
- Before `rm -r`, `git reset --hard`, a force-push or deleting a directory, list the targets and ask. Move files to a trash directory in place of deleting them.
- When I say commit or push, finish it and report `git log -1 --oneline` and the push result.

## Verification

- Use the cheapest check that proves the change: one screenshot or one test run. Ask before a loop of more than 5 browser or render steps.
- Run jobs longer than a minute in the background with a timeout. Report once, when the job ends.

## Visual work

- Before the first render of a plot, figure, LaTeX float or UI layout, write a 3-line spec: size, placement, labels. Reuse the spec on every iteration.

## Delegation

- Set `model` on every Agent call. Use `haiku` for counting, extraction and other mechanical passes. Use `sonnet` for scoped implementation, review and exploration. Use Opus rarely, only for synthesis and judgement.
- Ask each subagent for findings with file:line references, in 300 words or fewer.

## Shell IO

- Prefix supported shell commands with `rtk` yourself: `rtk git status`, `rtk grep`, `rtk find`. A hook rewrites unprefixed ones, and in auto mode that rewrite bounces the call for a second review.
- Search with `rg -n`, then read the hit's line range with `Read` offset/limit or `sed -n 'A,Bp'`. Run `wc -l` before reading a whole file.
