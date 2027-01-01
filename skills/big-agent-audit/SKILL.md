---
name: big-agent-audit
description: Audit global agent instructions, settings, hooks, memory and skills against current guidance and past decisions.
disable-model-invocation: true
---

# Global agent audit

Use `/mnt/data/vault/notes/agents/notes/` for the dated reports and `global-agent-audit-log-aigen.md`. Keep secrets, private project details and transcript excerpts out of both.

1. Read the log and the latest dated review. For session evidence, use existing `${XDG_STATE_HOME:-$HOME/.local/state}/big-meta-retro/reports/*/report.md` files covering the period since the last audit. On a first run, start with the latest available report. Note gaps and overlapping windows. If none apply, continue with a configuration audit. Leave transcripts and retro cursors alone.
2. Check current official guidance for the installed agents and model generations. Look for independent evidence on disputed recommendations. Cite sources beside the claims they support. Reassess past decisions when the evidence changes.
3. Follow the [inspection guide](references/inspection.md). Test important rules with a realistic prompt in a fresh session where available. Flag rules that fail or duplicate another rule, and record untested cases. Distinguish observed failures, plausible risks and personal preferences.
4. Use `big-human-docs` to write `global-agent-review-YYYY-MM-DD-aigen.md` and index it in the notebook README. Add a time suffix for another run that day. Record versions, scope, evidence gaps and changes since the previous review. Number proposals by priority. Give the location, evidence, proposed edit, trade-off and cheapest useful check for each. Include what to keep and why.
5. Present one decision at a time unless I ask for a batch. Apply only approved changes. Verify each one before moving on. If I ask for a report only, stop after saving it and recording the run.
6. Append decisions to the log as we go. Link the report, record the reason, result and any pending check. On resume, pick up at the first unresolved item. Update affected docs and the report with the outcome. Preserve older entries. Flag changes that updates can undo.
