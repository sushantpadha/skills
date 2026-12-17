---
name: big-maintenance-skill
description: Scans the current project and files a maintenance issue for an agent to run later. The issue covers trimming docs, updating skills and deleting stale files.
disable-model-invocation: true
---

# Maintenance issue

File one maintenance issue for the current project. Only file it. Leave the maintenance itself to the agent that picks the issue up.

## Steps

1. **Scan.** List what the issue will cover:
   - agent-facing docs: `CLAUDE.md`, `AGENTS.md`, `docs/agents/*`, and anything they point to
   - project skills and configs under `.claude/`
   - stale files: old specs, notes, feedback and leftovers
   - repo hygiene: run `git status --ignored`, `git branch --merged` and `git branch -r --merged`, and `git worktree list`. Also check `.claude/worktrees/` and the project's memory directory, `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects/<project-slug>/memory/`.
   - for each stale file or branch, note the evidence on whether its purpose is done, for example Pages already enabled or the branch already merged
2. **Quote the hard gates.** Copy every rule the human wrote as a gate, verbatim, with its file and line. Examples are "only when the human asks" and "never point at production". The executing agent and the final report check each one off this list.
3. **Fill the template** below. Replace each `<slot>` with the scan results.
4. **File it.** Use the tracker the project documents in `docs/agents/issue-tracker.md` and `triage-labels.md`, with the label that marks work ready for an agent. Without those docs, run `gh issue create` if the remote is GitHub, and otherwise write a markdown file under `docs/`.
5. **Done** when the issue exists. Report its URL or path.

## Template

Title: `Maintenance session: settle project state, trim docs, review old conversations, HTML report`

```markdown
Ask the human at the start of the next session whether to run this now.

## Task

Run a maintenance session. Bring the docs in line with the project's current state:

- Review all old conversations and write a report.
- Delete stale info and trim the docs. Put the hard rules first in each doc.
- Update the docs, project-specific skills and skill configs.
- Plan how to run the maintenance first, then follow the plan.
- Spawn Sonnet or cheaper subagents to scan files and draft edits. Apply their changes one by one.

## Scope

- Agent-facing docs: <docs from scan>. Fix stale or contradictory info.
- Project skills and configs: <.claude/ paths from scan>.
- Trim and delete stale files: <stale files from scan>.
- Repo hygiene: <ignored files, local and remote merged branches, worktrees and memory entries from scan>.

## Deciding what to delete

- Delete a file or branch when its purpose is done or it can be regenerated, for example a script for Pages that are already enabled, a branch that is already merged, or build output. Having no references proves nothing. A finished one-off script and a live deploy script can both have zero references.
- If nothing shows whether an item is still needed, don't delete it. List it in the report as a question for the human.
- Each untracked file gets one decision: delete, commit or leave. Record the decision and the reason.

## Hard rules

- Edits are limited to docs, skills and configs, plus deletions that pass the rules above. Code stays untouched. Scripts count as code, including `scripts/` and `*.sh` files. Don't edit them. A finished one-off script may still be deleted.
- Local deletions such as build output, local branches and stale worktrees are allowed. Anything that changes remote state is gated: deleting remote branches, closing issues, pushing, or changing repo settings. List those as proposals in the report and don't run them.
- Hard gates the human added stay exactly as written:
  <quoted gates from scan>
- Clean text and HTML with `big-human-docs`, `unslop`, `writing-for-agents` and the `ponytail` skills, whichever are installed.
- The human will be away. Keep working until done, then leave an HTML report listing:
  - what changed
  - what was deleted, and why its purpose was done
  - what was kept and why, for example `target/` is regenerable but in use, and `ship.sh` is the live deploy script
  - the decision for each untracked file
  - gated remote actions proposed for the human, and open questions
  - each hard gate, confirmed intact
```
