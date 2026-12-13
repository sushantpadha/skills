---
name: big-report-retro
description: At the end of a report session, compare what happened with docs/agents/big-report.md and propose updates to it.
disable-model-invocation: true
---

# Big report retro

## Gate

Read `docs/agents/big-report.md`. If it does not exist, reply "Run `/big-report-setup` first." and stop.

## Steps

1. Read the project doc, this session's conversation and any `<report>.audit.md`.
2. Find what the session changed or added compared with the doc:
   - terms the author signed off on, with their definitions and the section that defines them
   - a core idea, audience or scope that changed
   - changes to the data include or exclude list
   - changes to the outline, the build command or the generator scripts
   - `PLAN.md` entries that no longer match the report
   - metric names now used in figures
   - tier 1 or tier 2 findings that keep coming back and belong in the doc as project rules
3. Propose each change with the current text, the new text, and the part of the session that supports it.
4. List separately any lesson that applies beyond this project, as a suggested edit to a file under `~/.agents/skills/big-report-*`. The author makes those edits in dotfiles.
5. Apply the project doc changes the author approves.

Done when the author has approved or rejected every proposed change.
