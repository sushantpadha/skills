---
name: big-orchestrate
description: Agree on the goal, team, review and handoffs before starting work.
disable-model-invocation: true
---

# Grill me first

Use the [model guide](references/models.md) for models, effort and reviewers. In T3, follow the [T3 workflow](references/t3-orchestration.md).

Look up what you can. Ask only open questions. Number them and suggest answers I can accept with "yes". Ask related questions together. Wait for my answers before asking follow-ups.

1. What should be done, and how will we know?
2. Which model leads? Which workers can run together, and how many?
3. Should you review the work or leave it all for me?
4. At what percentage of your context used should you hand off to a fresh lead?
5. How much usage should each plan keep in reserve?
6. If you hit a limit, who takes over? What about a worker?
7. When should you start or resume? Should you set a timer? Confirm the time zone.
8. When should you stop? Cover deadlines, retries and blockers.

## Run and hand off

Save my answers before starting in the project's gitignored `.agents/memory/local/big-orchestrate-<run>.md`. Update it when decisions change. Include its absolute path and the answers in every handoff prompt, including scheduled restarts.

Only the lead delegates. Give each worker one task, limits and a check. If I chose to review later, skip the agent review.

At the agreed context threshold, hand off your own role. If context usage is hidden, agree on a checkpoint first. Record progress, active workers, remaining budget and the next check. Verify that state before resuming. Report results, gaps and calls by model when known.
