# Orchestrating in T3 Code

When I ask you to orchestrate coding work and `delegate_task` is available:
- If you're picking issues, choose open, unblocked ones labelled `ready-for-agent`.
- Commit first. Child worktrees start from your last commit.
- Use `delegate_task` with `isolation: "worktree"` for implementation, one issue per child. Don't use native subagents for implementation.
- Link each issue to your thread and watch the PRs yourself. Children can't watch PRs.
