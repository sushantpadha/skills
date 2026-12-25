# Orchestrating in T3 Code

When I ask you to orchestrate coding work and `delegate_task` is available:
- If you're picking issues, choose open, unblocked ones labelled `ready-for-agent`.
- Child worktrees start from your last commit. Commit only the work the child needs first.
- Use `delegate_task` with `isolation: "worktree"` for implementation, one issue per child. Don't use native subagents for implementation.
- Link each issue to your thread and watch the PRs yourself. Children can't watch PRs.

## Model tiers

Use this table when delegating between Claude Code and Codex.

| Claude Code | Codex |
|---|---|
| Haiku medium | GPT-6.2 Sol low |
| Sonnet medium | Sol low-medium |
| Sonnet high | Sol medium |
| Opus medium | Sol high |
| Opus high | GPT-6.3 Astra medium-high |
| Fable | Astra high-xhigh |
