# skills

[![skills.sh](https://skills.sh/b/sushantpadha/skills)](https://skills.sh/sushantpadha/skills)

My agent skills, the global docs I give Claude Code and Codex, Claude Code hooks, and a record of which outside skill sets I use. Everything is plain [Agent Skills](https://agentskills.io): a folder per skill with a `SKILL.md`.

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

pstack installs only the skills listed in its table below. Add a row and re-run the script to install another one. Update pstack with `npx skills update -g`. The Claude Code plugin installs Matt's whole set. Codex gets only the listed skills. The table lists the skills I use. Each agent handles plugin updates. `npx skills add sushantpadha/skills` doesn't run `install.sh`, so it installs my skills only.

A real file in the way is renamed to `<name>.bak`. A real skill folder in the way moves to `~/.agents/skills-backup/`, so agents don't load it twice. Re-run the script after you move the folder or add a skill.

At the end, the installer warns about broken global skill links, legacy Codex skills, and conflicting standalone Claude copies. Review them by hand; warnings do not fail the install. It does not scan project skills or plugin caches.

## Setup

### Agent docs

In [`agent-docs/`](agent-docs). Claude Code imports the shared instructions through `CLAUDE.md`. Codex reads `AGENTS.md` directly.

| File | What it is |
| --- | --- |
| [`AGENTS.md`](agent-docs/AGENTS.md) | Shared global instructions: short prose, minimal diffs, cheap checks, and cost-efficient delegation. |
| [`CLAUDE.md`](agent-docs/CLAUDE.md) | Imports `AGENTS.md` and sets Claude-specific subagent models. |
| [`statusline.sh`](agent-docs/statusline.sh) | Status line with model name, effort level and context window use. Writes the context use to `/tmp/cc-nudge/` for `session-nudge.sh`. |
| [`obsidian-edit.sh`](agent-docs/obsidian-edit.sh) | `$VISUAL` wrapper, so `Ctrl+G` edits the prompt in Obsidian. It copies the prompt into the vault, opens it, and waits for Enter in the terminal. I set `VISUAL` in the `env` block of `settings.json` by hand. |

### Hooks

In [`hooks/`](hooks). `install.sh` links each file on its own, so the state and logs the hooks write stay in `~/.claude/hooks/` and out of this repo. I add the `settings.json` entries that call them by hand.

| File | What it is |
| --- | --- |
| [`session-nudge.sh`](hooks/session-nudge.sh) | `UserPromptSubmit` hook that adds one-line nudges to Claude's context: a weekly retro, saving a rule after 3 corrections, and `/handoff` at 60% context use. It ignores subagent reports and harness notifications. |
| `claude-notifier-on-*.js`, `_lib/`, `claude-notifier-config.json` | Desktop popup and sound when Claude finishes, asks a question, needs permission or a subagent stops. |
| `cc_ring/` | Plays a sound on `Stop`. |

Two hooks live only in `settings.json`:

| Hook | What it does |
| --- | --- |
| `PreToolUse` on Bash: `rtk hook claude` | Rewrites Bash commands to shorter-output versions. See [Other setup](#other-setup). |
| `SessionStart` with the `compact` matcher | Echoes a nudge to suggest `/handoff` right after a compaction. |

Matt's `/retro` and `/handoff` run only when I type them, so the nudges tell Claude to suggest them, not run them.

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

[`scripts/review_repos.py`](scripts/review_repos.py) checks the owner and visibility of each `origin` and flags memory Git would include in a public repo. Use `--all` for a summary or open the menu to stage and commit.

## Skill sets in use

Last updated: 2026-12-14.

| Set | Skills | Why |
| --- | --- | --- |
| [Mine](#mine) | 7 | Reports, human docs, project maintenance and a meta retro. |
| [Matt Pocock's](#matt-pococks-skills) | 17 | Plan, spec, ticket, build and review loop for multi-session work. |
| [pstack](#pstack) | 18 | Helpers for design, review and writing. |
| [Claude built-ins](#claude-built-ins) | 8 | Review, scheduling, config and skill creation. |
| [Other plugins](#other-plugins) | 2 | Minimal code and UI design. Both disabled. |

## Workflows

Each workflow below lists the few skills I reach for. The per-set sections after it describe every skill in one line.

### Models and effort

The default is Opus at medium effort, set in `settings.json`. Use Sonnet 5.5 at medium for routine edits, Opus for planning and review, and high or xhigh only for hard debugging. Subagents use Haiku or Sonnet, as the global `CLAUDE.md` says; hooks can't set that.

For a multi-file change that skips `/to-spec`, start in plan mode (Shift+Tab).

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

For a feature or a multi-file change, I run Matt's loop. Each step writes a doc or a ticket that the next step reads, so no step depends on chat history. Run `/setup-matt-pocock-skills` once per repo to set the issue tracker and doc layout.

1. `/grilling` questions the plan until the gaps show. `/domain-modeling` records terms and decisions in `GLOSSARY.md` and ADRs along the way.
2. `/to-spec` turns the conversation into a spec on the issue tracker.
3. `/to-tickets` splits the spec into tickets with blocking edges.
4. `/implement` builds from the spec or tickets. Claude can't start it, so I type it.
5. `/code-review` (Matt's) checks the change against repo standards and the spec.
6. `/retro` reviews the session and proposes fixes to the setup.

`tdd`, `diagnosing-bugs` and `prototype` slot in during step 4.

### Reports

Run `/big-report-setup` once per project, write with `/big-report-writing`, and audit with `/big-report-auditing`. Apply the audit with the writing skill's apply mode, and audit again until tiers 1 and 2 come back empty. Run `/big-report-retro` at the end of the session. The report skills are modeled on Matt's loop.

### Writing

- Human docs, such as READMEs, guides and comments, use `big-human-docs`. Claude starts it by itself.
- Agent docs, such as skills, `CLAUDE.md` and `AGENTS.md`, use Matt's `writing-for-agents` for structure and pstack's `unslop` for sentences. The global `AGENTS.md` calls for both when available.

### Review and debugging

- `/code-review` (built-in) finds bugs in a diff or PR. `/security-review` covers security.
- `diagnosing-bugs` (Matt) runs a diagnosis loop for hard bugs and regressions.
- `interrogate` and `blast-radius` (pstack) run an adversarial review and find what a change could break elsewhere.

### Compaction and handoff

Matt's loop makes this easy. Specs, tickets, ADRs and `GLOSSARY.md` hold the state, so a fresh session reads them and carries on. Prefer that loop for anything that will outlast one session.

When the work isn't tracked in docs:

- `/handoff` (Matt) writes a handoff doc to `.agents/memory/local/handoffs/` that names the skills the next session should load. Start a fresh session from it.
- `/compact` (built-in) summarizes the conversation in place. It is cheaper than a handoff but loses detail.
- `/clear` (built-in) starts over between unrelated tasks.
- `show-me-your-work` (pstack) keeps a TSV decision log during unattended work, which a later session can read.

The [`session-nudge.sh`](#hooks) hook suggests `/handoff` at 60% context use. A `SessionStart` hook with the `compact` matcher suggests it right after a compaction.

### Meta workflow

Reviewing sessions:

- `/retro` (Matt) reviews one session and proposes setup fixes: checks, navigation, steering docs and tool cost.
- `/big-report-retro` does the same for report sessions, against `docs/agents/big-report.md`.
- `/big-meta-retro` reviews every session since its last run against my global setup, and proposes what to remove, change or add. It asks me to run `/insights` and `/skill-doctor` first, and applies only the items I pick.
- `npx ccusage@latest daily` or `weekly` shows token use by day or session.

`session-nudge.sh` suggests `/big-meta-retro` on the first prompt of a session, at most once every 7 days. After 3 corrections in one session, it asks Claude to restate the rule and offer to save it.

Maintaining a project:

- `/big-maintenance-skill` scans the current project for bloated docs, outdated skills and stale files, branches and worktrees. It files one maintenance issue with the evidence and the human's gates quoted. A later agent runs the issue.

Creating and editing skills:

- `skill-creator` (anthropic-skills) writes a new skill, including one from the current conversation. Run it in the session whose workflow you want to keep.
- `/retro` edits existing skills and docs when a session shows a gap.

Neither skill knows this repo's conventions, so apply them by hand:

- Put the skill in `skills/<name>/SKILL.md` and start the name with `big-`.
- Set `disable-model-invocation: true` unless Claude should start the skill by itself.
- Add a row to the [Mine](#mine) table, and to the install-together table if it calls another skill.
- Re-run `install.sh mine` to link it.
- Write the skill text with `writing-for-agents` and `unslop`, and the README row with `big-human-docs`.

The [pre-commit check](#repo-check) fails the commit if any of the first three is missing.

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
| [`big-meta-retro`](skills/big-meta-retro/SKILL.md) | Reads all conversations since the last run and proposes changes to my global config, skills, plugins, MCP servers and hooks. |

Some of my skills call others. Install these together:

| Skill | Also install |
| --- | --- |
| `big-human-docs` | `unslop` (pstack) |
| `big-maintenance-skill` | `big-human-docs`, `unslop`, `writing-for-agents` (Matt) |
| `big-report-writing` | `big-report-setup`, `big-report-retro`, `unslop` |
| `big-report-auditing` | `big-report-setup`, `big-report-writing`, `unslop` |
| `big-report-retro` | `big-report-setup` |
| `big-meta-retro` | `big-human-docs`, `unslop` |

## Project skills

These skills belong to one project and live in its `.claude/skills/`. `install.sh` doesn't link them, and they don't take the `big-` prefix.

| Skill | Project | What it does |
| --- | --- | --- |
| `/release-pages` | crazyspotify | After a release, sorts each changelog entry into Shot, Line, Fix, Dev or Log and stops for my approval. Then it renders VHS screenshots, edits `docs/index.html` and `docs/changelog.html`, and commits for me to publish with `scripts/ship.sh --docs`. |

## Matt Pocock's skills

Source: [mattpocock/skills](https://github.com/mattpocock/skills). `install.sh matt` installs the whole set as a native plugin in Claude Code and Codex. This table lists the skills I use. Skills shown with a `/` run only when I type them.

| Skill | What it does |
| --- | --- |
| `grilling` | Questions me on a plan until the gaps show. |
| `domain-modeling` | Builds `GLOSSARY.md` and ADRs. |
| `/to-spec` | Turns the conversation into a spec on the issue tracker. |
| `/to-tickets` | Splits a spec or plan into tickets with blocking edges. |
| `/implement` | Builds from a spec or a set of tickets. |
| `code-review` | Reviews changes against repo standards and the originating spec. |
| `/retro` | Reviews a session and proposes fixes to the agent's setup. |
| `/handoff` | Writes a handoff doc to `.agents/memory/local/handoffs/` so a fresh session can pick up the work. |
| `codebase-design` | Gives shared vocabulary for deep modules and seams. |
| `research` | Gathers findings from primary sources into a Markdown file. |
| `prototype` | Builds a throwaway prototype to answer a design question. |
| `diagnosing-bugs` | Runs a diagnosis loop for hard bugs and regressions. |
| `tdd` | Develops test-first. |
| `pr` | Writes a PR body. |
| `wizard` | Generates a bash script that walks me through manual steps. |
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
