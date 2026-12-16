When writing an agent doc (a skill, CLAUDE.md or AGENTS.md), follow the `writing-for-agents` skill for structure and apply `~/.agents/skills/unslop/SKILL.md` to the sentences.

When writing a human doc (README, guide, changelog, docstring, code comment), use the `big-human-docs` skill.

A project CLAUDE.md holds only project commands and pointers to docs. Global rules stay in `~/.claude/CLAUDE.md`.

## Prose

- Write short. Make a first draft of prose, a report section or a comment half the length you would pick. I ask for "shorter" far more often than "longer".
- When editing my text, keep my wording and voice. Change only the sentences the request names.

## Scope

- Make the minimal diff: the asked change, in the asked file or section. Name a wider fix in one line and wait for my answer.
- When I ask a question, answer it and stop. Start editing after I say go.
- Move files to a trash directory in place of deleting them.
- When I say commit or push, finish it and report `git log -1 --oneline` and the push result.
- After a review, fix every finding unless I say otherwise.
- When I say "keep working" after a stop, re-read the task list or plan and continue without asking.
- Deploy only when I ask.

## Verification

- Use the cheapest check that proves the change: one screenshot or one test run. Ask before a loop of more than 5 browser or render steps.

## Visual work

- Before the first render of a plot, figure, LaTeX float or UI layout, write a 3-line spec: size, placement, labels. Reuse the spec on every iteration.

## Delegation

- Set `model` on every Agent call, since an unset model inherits Opus. Default to `sonnet`. Use `haiku` for mechanical passes like counting and extraction. Use Opus only when I ask or the task truly needs it.
- Ask each subagent for findings with file:line references, in 300 words or fewer.

## Shell IO

- Prefix supported shell commands with `rtk` yourself: `rtk git status`, `rtk grep`, `rtk find`. A hook rewrites unprefixed ones, and in auto mode that rewrite bounces the call for a second review.
- Run `wc -l` before reading a whole file.
