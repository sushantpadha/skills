# skills

[![skills.sh](https://skills.sh/b/sushantpadha/skills)](https://skills.sh/sushantpadha/skills)

My agent skills, the global docs I give Claude Code and Codex, Claude Code hooks, and a record of which outside skill sets I use. Each [Agent Skill](https://agentskills.io) has its own folder with a `SKILL.md`.

[Workflows](#workflows) | [Install](#install) | [Setup](#setup) | [Skill sets in use](#skill-sets-in-use)

## Workflows

For a small change, I give the agent the target, what to leave alone and one way to check the result. If I'm resuming work, I point it at the ticket or handoff first.

| What I'm doing | Where I start |
| --- | --- |
| Understanding a repo | `how` for the code, `why` for the decisions, `teach` for both. |
| Planning a change | `grilling` for open questions, `prototype` to try an idea. Use [Matt's loop](#matts-iteration-loop) when the work needs a spec or tickets. |
| Fixing a bug | `diagnosing-bugs` to reproduce and isolate it. Use `tdd` when a cheap test can catch it. |
| Checking a change | [Review the diff](#review-and-debugging), then run the cheapest check that proves the fix. |
| Publishing a change | I type `c&p` to run hooks, commit, run pre-push checks and push. Use `pr` to draft a PR body. |
| Writing | [Human and agent docs](#writing) or the [report workflow](#reports). |
| Switching sessions | [Resume from a ticket or write a handoff](#compaction-and-handoff). |
| Fixing the way I work | [Review a session, a report, a project or my global setup](#meta-workflow). |

I use Claude Code command names below. In Codex I ask for the installed skill by name. A nudge is a reminder to run a skill.

### Models and effort

My Claude Code default is Sonnet at medium effort. I use Sonnet at medium for routine edits, Opus for planning and review, and high or xhigh for hard debugging. [My delegation rules](agent-docs/CLAUDE.md) use Haiku for mechanical work and Sonnet for routine tasks.

For a multi-file change that skips `/to-spec`, I start in plan mode (Shift+Tab).

### Prompting

These come from Anthropic's prompting pages for Opus 5.5 and Sonnet 5.5, and from a review of my last 80 prompts:

- Change the effort level to change how much Claude thinks. "Think carefully" and "think less" lines don't work reliably.
- Name the exact thing to avoid, as in "don't add tests". Write "Use X when..." in place of "CRITICAL: you MUST use X".
- Give a deliverable and the freedom to decide. "Build the whole mini-games on your own" worked well.
- Name the target when resuming. "Keep working on ticket 12" beats "keep working".
- Number the asks when one prompt holds several.
- Sonnet 5.5 at low or medium effort may skip checks, and it adds tests and docs nobody asked for. At xhigh it starts its own review subagents.
- Opus 5.5 can stop early on long unattended runs. Give it a checklist.

### Matt's iteration loop

Run `/setup-matt-pocock-skills` once if the repo needs Matt's tracker and doc layout. If I already have a spec or tickets, I start there.

1. Use `grilling` to find gaps in the plan. `domain-modeling` records terms in `GLOSSARY.md` and decisions in ADRs.
2. Type `/to-spec` to publish the spec on the issue tracker.
3. Type `/to-tickets` to split the work and record which tickets block others.
4. Give `/implement` the spec or ticket numbers.
5. Ask for Matt's `code-review` against the spec and repo standards.
6. If the setup got in the way, type `/retro` before leaving the session.

### Reports

1. Run `/big-report-setup` once to write the project guide in `docs/agents/big-report.md`.
2. Use [`/big-report-writing`](skills/big-report-writing/SKILL.md) to draft or revise a section. Feedback mode turns reviewer comments into `<report>.feedback.md`.
3. Run `/big-report-auditing` and choose which findings to keep in `<report>.audit.md`.
4. Run `/big-report-writing` in apply spec mode with the audit or feedback file. Recheck repairs with `/big-report-auditing` until tiers 1 and 2 are clear. Ask for a full audit for a verdict on the whole report.
5. End with `/big-report-retro` to carry author decisions into the project guide and reconcile `PLAN.md`.

### Writing

- Human docs, such as READMEs, guides and comments, use `big-human-docs`. Claude starts it by itself.
- Agent docs, such as skills, `CLAUDE.md` and `AGENTS.md`, use Matt's `writing-for-agents` for structure and pstack's `unslop` for sentences. The global `AGENTS.md` calls for both when available.

### Review and debugging

- `/code-review` (built-in) finds bugs in a diff or PR. `/security-review` covers security.
- `diagnosing-bugs` (Matt) runs a diagnosis loop for hard bugs and regressions.
- `interrogate` and `blast-radius` (pstack) run an adversarial review and find what a change could break elsewhere.

### Compaction and handoff

- **The work is on a ticket.** Start a fresh session with the ticket number, spec and any decisions the next agent needs.
- **The chat holds decisions.** Type `/handoff` with the next task. It saves the file in the OS temp folder, such as `/tmp`, so it's gone after a reboot. Give the next session that path.
- **I'm staying in Claude Code.** Use `/compact` to summarize the same task in place or `/clear` to start an unrelated task.
- **I'm leaving the agent to work unattended.** Use `show-me-your-work` to keep a TSV decision log.

### Meta workflow

| Scope | What I run | What happens next |
| --- | --- | --- |
| One coding session | Matt's `/retro` | It proposes setup fixes. I pick which ones to make. |
| One report session | `/big-report-retro` | I approve edits to the project guide and plan. I make shared skill changes myself. |
| One project | `/big-maintenance-skill` | It scans the project and files one issue. The next agent asks before starting maintenance. |
| Global setup | `/big-meta-retro` | It reviews recent Claude Code and Codex sessions and any other available agent transcripts. I pick which changes to apply. |
| Every few months | `/big-agent-audit` | It checks the global setup against current guidance and past decisions. I approve changes one at a time. |

For token use alone, run `npx ccusage@latest daily` or `npx ccusage@latest weekly`. For tool output costs, see [Claude Code tool token usage](docs/claude-tool-tokens.md).

### Creating and editing skills

Run `skill-creator` in the session whose workflow I want to keep. It can also revise an existing skill. I follow [this repo's conventions](AGENTS.md) for both.

1. Put the skill in `skills/big-<name>/SKILL.md`. Set `disable-model-invocation: true` unless the agent should start it by itself.
2. Use `writing-for-agents` for structure and `unslop` for sentences.
3. Use `big-human-docs` to add a [Mine](#mine) row and list any skills to install with it.
4. Run [`scripts/check.sh`](#repo-check), then `./install.sh mine` to link new skills.

## Install

The skills only, into Claude Code, Codex, Cursor, OpenCode and other agents, using the [`skills` CLI](https://skills.sh):

```bash
npx skills add sushantpadha/skills
```

Everything, linked from a clone: my skills, global agent docs and hooks, Matt Pocock's skills and pstack:

```bash
git clone https://github.com/sushantpadha/skills ~/skills && ~/skills/install.sh
```

Claude Code uses `$CLAUDE_CONFIG_DIR` (default `~/.claude`) and Codex uses `$CODEX_HOME` (default `~/.codex`). The paths below assume those defaults.

Name parts to install only those. `install.sh mine` installs this repo and nothing else.

| Part | What `install.sh` does |
| --- | --- |
| `mine` | Links every skill in `skills/` into `~/.agents/skills/` and `~/.claude/skills/`, links `agent-docs/` into `~/.claude/` and `AGENTS.md` into `~/.codex/` (or `$CODEX_HOME`), and links each file in `hooks/` into `~/.claude/hooks/`. Also links `scripts/check.sh` as the git pre-commit hook. |
| `matt` | Installs Matt's native plugin in Claude Code, and the skills in the table below into `~/.agents/skills` for Codex. |
| `pstack` | Runs `npx skills add cursor/plugins -g -a codex` for the skills in the [pstack](#pstack) table, which installs them in `~/.agents/skills/`. The installer links them into Claude Code's skills directory. pstack lives in the `pstack/` folder of [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack). |

pstack installs only the skills listed in its table below. Add a row and re-run the script to install another one. The installer fetches the Claude adapter at the installed pstack revision. The Claude Code plugin installs Matt's whole set. Codex gets only the listed skills. The table lists the skills I use. Each agent handles plugin updates. `npx skills add sushantpadha/skills` doesn't run `install.sh`, so it installs my skills only.

A real file in the way is renamed to `<name>.bak`. A real skill folder in the way moves to `~/.agents/skills-backup/`, so agents don't load it twice. Re-run the script after you move the folder or add a skill.

The installer mirrors manual-only skills in Codex except for `unslop`, which the global writing rules require. I keep `research`, `grilling` and `wizard` manual-only in both agents. Claude Code skill sync is off so I use the local copies.

- After `npx skills update -g`, run `./install.sh adapter policies` to refresh the pstack adapter and restore invocation policies.
- After updating Matt's Claude plugin, run `./install.sh policies`. The update can replace the three edited skill files in Claude's cache.

At the end, the installer warns about broken global skill links, legacy Codex skills, and conflicting standalone Claude copies. Review them by hand; warnings do not fail the install. It does not scan project skills or plugin caches.

## Setup

### Agent docs

In [`agent-docs/`](agent-docs). Claude Code imports the shared instructions through `CLAUDE.md`. Codex reads `AGENTS.md` directly.

| File | What it is |
| --- | --- |
| [`AGENTS.md`](agent-docs/AGENTS.md) | Shared global instructions: short prose, minimal diffs, cheap checks, and cost-efficient delegation. |
| [`CLAUDE.md`](agent-docs/CLAUDE.md) | Imports `AGENTS.md` and sets Claude-specific subagent models. |
| [`model-tiers.md`](agent-docs/model-tiers.md) | Maps Claude Code models and effort levels to Codex for delegation. |
| [`t3-orchestration.md`](agent-docs/t3-orchestration.md) | Covers issue selection, child worktrees and PR monitoring in T3. |
| [`statusline.sh`](agent-docs/statusline.sh) | Status line with model name, effort level and context window use. |
| [`obsidian-edit.sh`](agent-docs/obsidian-edit.sh) | `$VISUAL` wrapper, so `Ctrl+G` edits the prompt in Obsidian. It copies the prompt into the vault, opens it, and waits for Enter in the terminal. I set `VISUAL` in the `env` block of `settings.json` by hand. |

### Hooks

In [`hooks/`](hooks). `install.sh` links each file on its own, so the state and logs the hooks write stay in `~/.claude/hooks/` and out of this repo. I add the `settings.json` entries that call them by hand.

| File | What it is |
| --- | --- |
| [`session-nudge.sh`](hooks/session-nudge.sh) | `UserPromptSubmit` hook that suggests `/big-meta-retro` on the first prompt of a session if the last reminder was at least a week ago. It ignores subagent reports and harness notifications. |
| `claude-notifier-on-*.js`, `_lib/`, `claude-notifier-config.json` | Desktop popup and sound when Claude finishes, asks a question or needs permission. Subagent alerts are off. |
| `cc_ring/` | Extra completion sound. Disabled. |
| [`trash-guard.py`](hooks/trash-guard.py) | `PreToolUse` hook on Bash that denies `rm`, `shred`, `find -delete` and `git clean` outside temp folders and tells the agent to use `trash-put` (from `trash-cli`). It reads only the command line, so a script that deletes files still runs. |

Codex runs `trash-guard.py` too. I add the same `PreToolUse` entry to `~/.codex/hooks.json` and trust it once with `/hooks`.

### Other setup

- [RTK](https://github.com/rtk-ai/rtk) 0.49 is installed hook-only, with `rtk init -g --hook-only`. Its `PreToolUse` hook, `rtk hook claude`, rewrites Bash commands to versions with shorter output. We skip `RTK.md`, because it adds about 400 tokens to every session. The shared `AGENTS.md` tells both agents to type the `rtk` prefix when RTK is installed. In Claude's auto mode, a command the hook rewrites goes back for a second review. Codex also supports RTK. Its hook setup stays manual, since `rtk init -g --codex` can modify the linked `AGENTS.md`.
- claude.ai connectors are off in Claude Code, with `ENABLE_CLAUDEAI_MCP_SERVERS=false` in `settings.json`. They added about 5k tokens to every session and most went unused. I add MCP servers back per project with `claude mcp add`.

See [Claude Code tool token usage](docs/claude-tool-tokens.md) for the session sample and the output limits it informed. The [HTML summary](docs/claude-tool-tokens.html) charts the estimates.

### Repo check

[`scripts/check.sh`](scripts/check.sh) runs as this repo's git pre-commit hook. `install.sh` links it into `.git/hooks/pre-commit`. It fails the commit when:

- `README.md` has non-ASCII characters.
- A tracked file matches a common secret pattern, such as an Anthropic, GitHub, AWS or Slack token, or a private key.
- A skill's `name` doesn't match its folder or lacks the `big-` prefix.
- A skill doesn't set `disable-model-invocation` to `true` or `false`.
- A skill has no row in `README.md`.
- An agent doc or skill names a skill, as in "the `x` skill", that isn't installed. This part runs only on a machine with skills installed.

Run it by hand with `scripts/check.sh`.

[`scripts/agents_migrate.py`](scripts/agents_migrate.py) moves project instructions to `AGENTS.md`, links `CLAUDE.md` to it, and moves Claude memory to `.agents/memory/`. Use `scan` to list projects. To scan outside your home folder, list extra folders in `~/.agents/migration/roots.txt`, one per line. Use `apply` to preview changes and add `--go` to apply them.

## Skill sets in use

Last updated: 2026-12-14.

| Set | Skills | Why |
| --- | --- | --- |
| [Mine](#mine) | 8 | Reports, human docs, project maintenance and a meta retro. |
| [Matt Pocock's](#matt-pococks-skills) | 17 | Plan, spec, ticket, build and review loop for multi-session work. |
| [pstack](#pstack) | 18 | Helpers for design, review and writing. |
| [Claude built-ins](#claude-built-ins) | 8 | Review, scheduling, config and skill creation. |
| [Other plugins](#other-plugins) | 2 | Minimal code and UI design. Both disabled. |

## Mine

In [`skills/`](skills). Every skill I write starts with `big-`, and runs only when I type its name, except `big-human-docs`.

| Skill | What it does |
| --- | --- |
| [`big-human-docs`](skills/big-human-docs/SKILL.md) | Writes READMEs, guides and comments by applying pstack's `unslop` with two rule changes. Claude starts it by itself. |
| [`big-maintenance-skill`](skills/big-maintenance-skill/SKILL.md) | Scans a project and files one maintenance issue for an agent to run later. |
| [`big-report-setup`](skills/big-report-setup/SKILL.md) | Records a report's core idea, audience, data, format and template in `docs/agents/big-report.md`. |
| [`big-report-writing`](skills/big-report-writing/SKILL.md) | Writes a report in seven modes: template, paraphrase, evaluation section, figures, feedback, finalize and apply a spec. |
| [`big-report-auditing`](skills/big-report-auditing/SKILL.md) | Reads a report as a co-researcher, raises concerns as questions, checks citations and writes `<report>.audit.md`. |
| [`big-report-retro`](skills/big-report-retro/SKILL.md) | Compares a finished session with `docs/agents/big-report.md` and proposes updates. |
| [`big-meta-retro`](skills/big-meta-retro/SKILL.md) | Reviews coding agent sessions and proposes shared and harness-specific setup changes. |
| [`big-agent-audit`](skills/big-agent-audit/SKILL.md) | Reviews global settings and existing retro reports. Saves a dated review and decision log in the agents notebook. |

Some of my skills call others. Install these together:

| Skill | Also install |
| --- | --- |
| `big-human-docs` | `unslop` (pstack) |
| `big-maintenance-skill` | `big-human-docs`, `unslop`, `writing-for-agents` (Matt) |
| `big-report-writing` | `big-report-setup`, `big-report-retro`, `unslop` |
| `big-report-auditing` | `big-report-setup`, `big-report-writing`, `unslop` |
| `big-report-retro` | `big-report-setup` |
| `big-meta-retro` | `big-human-docs`, `unslop` |
| `big-agent-audit` | `big-human-docs`, `unslop`, `writing-for-agents` (Matt) |

## Project skills

These skills belong to one project and live in its `.claude/skills/`. `install.sh` doesn't link them, and they don't take the `big-` prefix.

| Skill | Project | What it does |
| --- | --- | --- |
| `/release-pages` | crazyspotify | After a release, sorts each changelog entry into Shot, Line, Fix, Dev or Log and stops for my approval. Then it renders VHS screenshots, edits `docs/index.html` and `docs/changelog.html`, and commits for me to publish with `scripts/ship.sh --docs`. |

## Matt Pocock's skills

Source: [mattpocock/skills](https://github.com/mattpocock/skills). `install.sh matt` installs the whole plugin in Claude Code and the skills listed below in Codex. This table lists the skills I use. Skills shown with a `/` run only when I type them.

| Skill | What it does |
| --- | --- |
| `/grilling` | Questions me on a plan until the gaps show. |
| `domain-modeling` | Builds `GLOSSARY.md` and ADRs. |
| `/to-spec` | Turns the conversation into a spec on the issue tracker. |
| `/to-tickets` | Splits a spec or plan into tickets with blocking edges. |
| `/implement` | Builds from a spec or a set of tickets. |
| `code-review` | Reviews changes against repo standards and the originating spec. |
| `/retro` | Reviews a session and proposes fixes to the agent's setup. |
| `/handoff` | Writes a [handoff](#compaction-and-handoff) for a fresh session. |
| `codebase-design` | Gives shared vocabulary for deep modules and seams. |
| `/research` | Gathers findings from primary sources into a Markdown file. |
| `prototype` | Builds a throwaway prototype to answer a design question. |
| `diagnosing-bugs` | Runs a diagnosis loop for hard bugs and regressions. |
| `tdd` | Develops test-first. |
| `pr` | Writes a PR body. |
| `/wizard` | Generates a bash script that walks me through manual steps. |
| `writing-for-agents` | Sets structure rules for skills, `CLAUDE.md` and `AGENTS.md`. |
| `/setup-matt-pocock-skills` | Sets a repo's issue tracker, triage labels and doc layout. Run once per repo. |

## pstack

Source: [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack), by poteto. `install.sh pstack` installs the skills in this table with the `skills` CLI.

| Skill | What it does |
| --- | --- |
| `poteto-mode` | Sets a concise working style with deliberate subagents. |
| `poteto-help` | Helps me pick the right skill for a task. |
| `setup-pstack` | Sets which models pstack uses per role. |
| `architect` | Sketches types and module structure before code. |
| `figure-it-out` | Designs an auditable playbook for large changes. |
| `show-me-your-work` | Keeps a TSV decision log for unattended work. |
| `swarm` | Fans out parallel workers and returns one report. |
| `tdd` | Develops test-first, only when the test path is cheap. |
| `blast-radius` | Finds what a change could break elsewhere. |
| `interrogate` | Runs an adversarial review where only proven findings survive. |
| `benchmark-checklist` | Vets a performance measurement before I report it. |
| `how` | Explains how code works. |
| `why` | Explains why code was built that way. |
| `teach` | Combines `how` and `why` into one explanation. |
| `no-comments` | Replaces code comments with encodings and checks. |
| `no-prose` | Replaces agent prose with code and checks, then prunes the rest. |
| `technical-writing` | Sets a layered standard for docs, RFCs and commit messages. |
| `unslop` | Strips AI writing patterns. |

## Claude built-ins

These ship with Claude Code, except `skill-creator`, which comes from the anthropic-skills plugin.

| Skill | What it does |
| --- | --- |
| `/code-review` | Reviews a diff or PR for bugs. |
| `/simplify` | Cleans up changed code. |
| `/security-review` | Reviews pending branch changes for security issues. |
| `/init` | Generates a starter `CLAUDE.md`. |
| `/loop`, `/schedule` | Run a prompt on an interval or a cron schedule. |
| `/update-config` | Edits `settings.json` and hooks. |
| `/fewer-permission-prompts` | Builds a command allowlist from past sessions. |
| `skill-creator` | Writes a new skill or improves one, and can run evals on it. |

## Other plugins

Both are installed but disabled in `settings.json`. Ponytail's `SessionStart` hook added about 2.7k tokens to every session, and I used it in 2 of 157 sessions. I never used `frontend-design`.

| Plugin | What it does |
| --- | --- |
| [`ponytail`](https://github.com/DietrichGebert/ponytail) | Pushes code toward the shortest working solution. |
| `frontend-design` (claude-plugins-official) | Guides visual design when building UI. |

## Caveats

- `tdd` exists in both Matt's skills and pstack. Matt's loads as `mattpocock-skills:tdd` from the plugin, and pstack's as `tdd`.
- The built-ins list is what I use most. It is not every built-in skill.
- I have only run `/setup-matt-pocock-skills`, `/to-spec`, `/to-tickets` and `/implement` in one project so far.
