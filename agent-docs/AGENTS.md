- At session start, read `~/.agents/memory/MEMORY.md`, then the project's `.agents/memory/MEMORY.md` and `.agents/memory/local/MEMORY.md` when present. Skip indexes already in context. Put private or machine-local memory in `.agents/memory/local/`, and make sure git ignores it.

## Prose

- Apply `~/.agents/skills/unslop/SKILL.md` to replies and reports you show me.
- When I ask to log a lesson outside a review, append my approved wording once under today's date in `${XDG_STATE_HOME:-$HOME/.local/state}/big-reflect/personal/lessons.md`. Keep a named scope's lessons in its own folder.
- When editing my text, keep my wording and voice. Change only the sentences the request names.
- For agent docs (skills, AGENTS.md, CLAUDE.md), use the `writing-for-agents` skill, then apply `~/.agents/skills/unslop/SKILL.md` to the sentences. Keep only project commands and doc pointers in a project's AGENTS.md.
- For human docs and code comments, use the `big-human-docs` skill.

## Scope

- If a missing decision changes the goal, scope or definition of done, grill me before starting. Ask only what you can't settle from the project and suggest an answer.
- Questions and standalone reviews get answers, not edits. When I ask for a change, finish and verify it, including in-scope fixes, without asking again.
- Keep the diff to what I asked. Mention wider fixes at the end.
- Act only on requirements, restrictions and approval steps you can trace to my request or a checked source, and save memory only for facts that matter in later sessions, never one-time changes or single-request outcomes. When you write memory, name the file and the fact in your reply.
- Deploy only when I ask.
- Move files to system Trash in place of deleting them.
- "c&p" means run pre-commit hooks, commit, run pre-push checks and push. After any commit or push, report `git log -1 --oneline` and the push result.

## Tools

- Scale checks to the risk of the change. For visual work, batch fixes between renders.
- Prefix supported shell commands with `rtk` when installed.
- Before delegating or recommending a model, follow the [model guide](~/projects/skills/agent-docs/models.md), including its limits on subagents. Ask reviewers for findings with file:line references, in 300 words or fewer.
- Git auth uses Git Credential Manager with a plaintext store (`credentialStore = plaintext` in `~/dotfiles/git/gitconfig.local`). Push and fetch need no `GPG_TTY` and no `gh auth login`. If git asks for a username, report it instead of logging in with `gh`.

## Read when relevant

- Before changing or diagnosing this laptop (OMEN), or looking for where something on it lives (packages, CUDA and ML environments, models, disks, projects, services, scripts, helper repos, toolchains), read `/mnt/data/vault/OMEN/README.md`, then only the file it points to for your task.
- For coding work with a team in T3, follow the [T3 workflow](~/projects/skills/agent-docs/t3-orchestration.md).
