- At session start, read `~/.agents/memory/MEMORY.md`, then the project's `.agents/memory/MEMORY.md` and `.agents/memory/local/MEMORY.md` when present. Skip indexes already in context.

When writing an agent doc (a skill, CLAUDE.md or AGENTS.md), follow the `writing-for-agents` skill for structure and apply `~/.agents/skills/unslop/SKILL.md` to the sentences, when available.

When writing a human doc (README, guide, changelog, docstring, code comment), use the `big-human-docs` skill when available.

A project AGENTS.md or CLAUDE.md holds only project commands and pointers to docs. Keep shared global rules in the global AGENTS.md.

## Prose

- Draft prose, report sections and comments at half your usual length.
- When editing my text, keep my wording and voice. Change only the sentences the request names.

## Scope

- Make the minimal diff: the asked change, in the asked file or section. Name a wider fix in one line and wait for my answer.
- When I ask a question, answer it and stop. Start editing after I say go.
- Move files to system Trash in place of deleting them.
- "c&p" means run pre-commit hooks, commit, run pre-push checks and push. For commit, push or c&p, report `git log -1 --oneline` and the push result.
- For standalone reviews, report findings and wait. When reviewing your own implementation, fix all findings within scope.
- Follow my explicit instructions even when you prefer a different approach.
- Do not invent requirements, restrictions or approval steps. If instructions conflict, identify the conflict before proceeding.
- Once I authorize an action, complete it and its verification without asking again unless the scope changes or a new approval is required.
- Deploy only when I ask.
- Put private or machine-local agent memory in `.agents/memory/local/`, which each repo gitignores by name.

## Local compute

- Before heavy compute, inference, or ML, LLM or vision work, read `/mnt/data/vault/machine/nvidia-cuda.md` for shared model storage, the Python venv and the default CUDA toolkit. Reuse them where compatible with the project.

## Verification

- Use the cheapest check that proves the change: one screenshot or one test run. Ask before a loop of more than 5 browser or render steps.

## Visual work

- Before the first render of a plot, figure, LaTeX float or UI layout, write a 3-line spec: size, placement, labels. Reuse the spec on every iteration.

## Delegation

- Before every subagent call, explicitly select the lowest-token-use model capable of the task whenever model selection is supported. Use lightweight models for mechanical work, mid-tier models for routine work, and stronger models only when I ask or the task needs them. Check the model argument before dispatch; do not silently inherit the parent model.
- When mapping Claude Code to Codex for delegation, read `~/projects/skills/agent-docs/model-tiers.md`.
- Ask each subagent for findings with file:line references, in 300 words or fewer.
- When I ask you to orchestrate coding work in T3, read `~/projects/skills/agent-docs/t3-orchestration.md`.

## Shell IO

- Prefix supported commands with `rtk` when installed.
- Keep searches, reads and output focused. Preserve errors and exit status.
