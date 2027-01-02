# Orchestrating in T3 Code

When I ask you to orchestrate coding work in T3 and `delegate_task` is available, check `orchestrator_capabilities` before the first `delegate_task` call. Follow the [model guide](models.md).

## Tasks

- If you're picking issues, choose open, unblocked ones labelled `ready-for-agent`.
- Child worktrees start from your last commit. Commit only the work the child needs first.
- Use `delegate_task` with `isolation: "worktree"` for implementation, one issue per child. Don't use native subagents for implementation.
- Link each issue to your thread and watch the PRs yourself. Children can't watch PRs.
- Use `task_cancel` for workers you replace.
- Use `schedule_task` once per agreed restart. Tell me if a model, handoff or timer is unavailable.

## Close a batch

Before trashing a batch workspace, run `git worktree list --porcelain` for each repo. Check staged, modified, untracked and ignored files. Verify that each branch or detached commit you need is reachable outside the worktree. Settle the linked worktrees before you trash the parent folder. Record any worktree you leave in place and why.
