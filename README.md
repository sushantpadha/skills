# skills

[![skills.sh](https://skills.sh/b/sushantpadha/skills)](https://skills.sh/sushantpadha/skills)

My agent skills, the global docs I give every coding agent, and a record of which outside skill sets I use. Everything is plain [Agent Skills](https://agentskills.io): a folder per skill with a `SKILL.md`.

## Install

The skills only, into Claude Code, Codex, Cursor, OpenCode and other agents, using the [`skills` CLI](https://skills.sh):

```bash
npx skills add sushantpadha/skills
```

Skills and global agent docs together, linked from a clone:

```bash
git clone https://github.com/sushantpadha/skills ~/skills && ~/skills/install.sh
```

`install.sh` links every skill in `skills/` into `~/.agents/skills/` and `~/.claude/skills/`, and links `agent-docs/` into `~/.claude/`. Existing real files are renamed to `<name>.bak`. Re-run it after you move the folder or add a skill.

## Skill sets in use

Last updated: 2026-12-13.

| Set | Skills | Why |
| --- | --- | --- |
| [Mine](#mine) | 6 | Reports, human docs and project maintenance. |
| [Matt Pocock's](#matt-pococks-skills) | 11 | Workflows for long, multi-session tasks. |
| [pstack](#pstack) | 18 | Helpers for design, review and writing. |
| [Claude Code built-ins](#claude-code-built-ins) | 7 | Review, scheduling and config. |
| [Other plugins](#other-plugins) | 2 | Minimal code and UI design. |

## Mine

In [`skills/`](skills). Every skill I write starts with `big-`, and runs only when I type its name, except `big-human-docs`.

| Skill | What it does |
| --- | --- |
| [`big-human-docs`](skills/big-human-docs/SKILL.md) | Writes READMEs, guides and comments by applying pstack's `unslop` with two rule changes. Claude starts it by itself. |
| [`big-maintenance-skill`](skills/big-maintenance-skill/SKILL.md) | Scans a project and files one maintenance issue for an agent to run later. |
| [`big-report-setup`](skills/big-report-setup/SKILL.md) | Records a report's core idea, audience, data, format and template in `docs/agents/big-report.md`. |
| [`big-report-writing`](skills/big-report-writing/SKILL.md) | Writes a report in six modes: template, cleanup, evaluation section, feedback, finalize and apply a spec. |
| [`big-report-auditing`](skills/big-report-auditing/SKILL.md) | Reads a report as a co-researcher, raises concerns as questions, checks citations and writes `<report>.audit.md`. |
| [`big-report-retro`](skills/big-report-retro/SKILL.md) | Compares a finished session with `docs/agents/big-report.md` and proposes updates. |

For a report, run `/big-report-setup` once per project, write with `/big-report-writing`, and audit with `/big-report-auditing`. Apply the audit with the writing skill's apply mode and audit again until tiers 1 and 2 come back empty. Run `/big-report-retro` at the end of the session. The report skills are modeled on Matt Pocock's.

Some of my skills call others. Install these together:

| Skill | Also install |
| --- | --- |
| `big-human-docs` | `unslop` (pstack) |
| `big-maintenance-skill` | `big-human-docs`, `unslop`, `writing-for-agents` (Matt) |
| `big-report-writing` | `big-report-setup`, `big-report-retro`, `unslop` |
| `big-report-auditing` | `big-report-setup`, `big-report-writing`, `unslop` |
| `big-report-retro` | `big-report-setup` |

### Agent docs

In [`agent-docs/`](agent-docs). They are the same for every agent.

| File | What it is |
| --- | --- |
| [`CLAUDE.md`](agent-docs/CLAUDE.md) | Global instructions. Imports `RTK.md` and requires `writing-for-agents` and `unslop` for agent docs. |
| [`RTK.md`](agent-docs/RTK.md) | Notes for [RTK](https://github.com/rtk-ai/rtk), a CLI proxy that trims command output to save tokens. |
| [`statusline.sh`](agent-docs/statusline.sh) | Status line with model name, effort level and context window use. |

## Matt Pocock's skills

Source: [mattpocock/skills](https://github.com/mattpocock/skills). Installed with `claude plugin install mattpocock-skills@claude-plugins-official`.

| Skill | What it does |
| --- | --- |
| `grilling` | Questions me on a plan until the gaps show. |
| `domain-modeling` | Builds `GLOSSARY.md` and ADRs. |
| `codebase-design` | Gives shared vocabulary for deep modules and seams. |
| `research` | Gathers findings from primary sources into a Markdown file. |
| `prototype` | Builds a throwaway prototype to answer a design question. |
| `diagnosing-bugs` | Runs a diagnosis loop for hard bugs and regressions. |
| `tdd` | Develops test-first. |
| `code-review` | Reviews changes against repo standards and the originating spec. |
| `pr` | Writes a PR body. |
| `wizard` | Generates a bash script that walks me through manual steps. |
| `writing-for-agents` | Sets structure rules for skills, `CLAUDE.md` and `AGENTS.md`. |

## pstack

Source: [poteto/pstack](https://github.com/poteto/pstack), copied into `~/.agents/skills/`.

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

## Claude Code built-ins

| Skill | What it does |
| --- | --- |
| `/code-review` | Reviews a diff or PR for bugs. |
| `/simplify` | Cleans up changed code. |
| `/security-review` | Reviews pending branch changes for security issues. |
| `/init` | Generates a starter `CLAUDE.md`. |
| `/loop`, `/schedule` | Run a prompt on an interval or a cron schedule. |
| `/update-config` | Edits `settings.json` and hooks. |
| `/fewer-permission-prompts` | Builds a command allowlist from past sessions. |

## Other plugins

| Plugin | What it does |
| --- | --- |
| [`ponytail`](https://github.com/DietrichGebert/ponytail) | Pushes code toward the shortest working solution. |
| `frontend-design` (claude-plugins-official) | Guides visual design when building UI. |

## Caveats

- `tdd` exists in both Matt's skills and pstack. I have not recorded which one wins when both are installed.
- The built-ins list is what I use most. It is not every built-in skill.
