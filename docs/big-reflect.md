# Review your week

Run `/big-reflect` in Claude Code or ask Codex to use `big-reflect`. The agent reviews your work and saves a report of up to 500 words. You can stop after a batch and resume later.

## First run

> Use big-reflect. Include my skills and shcripts repos. Review the full index and rank the findings by what I can change.

The first scan lists local Claude Code and Codex sessions, including archived Codex sessions. It also remembers any Git repos and individual files you add. Give it an exported chat or notes file for work it can't see. A repo includes its commits and the `sessions.md` and `attempts.md` logs under `learn/`, including both `-aigen.md` variants. Each new scan picks up new commits and changed files.

## Each week

> Use big-reflect. Check last week's experiment. What changed, and where am I still repeating work?

A finding should tell you which decision to change. For example, a review of scheduled jobs might say this.

> Two checks found the same quota reset time. Once the agent knows when it can resume, schedule one check after the reset. Evidence 8 and 12.

Ask for a monthly review to compare past experiments or a quarterly review to find rules worth retiring. Use `/big-meta-retro` for a full setup review and to choose edits.

## Keep a lesson

Pick the numbered lessons you want to keep after each report. You can also say "Log this lesson" and give the wording at any time. The agent reads `lessons.md` beside the reports before each review. Only approved lessons go into it.

## Privacy and storage

The helper indexes paths and commit IDs locally. The agent sees the material it reviews. Only use a model allowed to read it. For a separate review, say "Use scope course and only this file" with a fresh scope name. This keeps a separate history. The default scan still lists local session paths across projects.

Reports and notes live in `~/.local/state/big-reflect/<scope>/` unless you set `XDG_STATE_HOME`. The default scope is `personal`. After `./install.sh mine`, run `big-reflect history` to find the latest report or `big-reflect pending` to see what's left. Run `big-reflect show 8 12` to look up the example IDs. The skill also works without the shell command.
