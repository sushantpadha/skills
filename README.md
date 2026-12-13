# skills

My agent skills, forks of other people's skills, and the global docs I give every coding agent. It also records which outside skills I use and why. It holds no notes or opinions beyond a one-line reason per choice.

Everything here is plain [Agent Skills](https://agentskills.io): one folder per skill with a `SKILL.md`. Claude Code reads the skills through `~/.claude/skills/`, and any other agent can read them from `~/.agents/skills/`.

## Install

Clone the repo, then link each skill into `~/.agents/skills/` and link that into `~/.claude/skills/`. Link the agent docs into `~/.claude/` too.

```bash
git clone https://github.com/sushantpadha/skills ~/projects/skills
cd ~/projects/skills
for s in big-*/; do
  n=${s%/}
  ln -sfn "$PWD/$n" ~/.agents/skills/"$n"
  ln -sfn ../../.agents/skills/"$n" ~/.claude/skills/"$n"
done
for f in agent-docs/*; do ln -sfn "$PWD/$f" ~/.claude/"$(basename "$f")"; done
```

After moving the folder, run `./migrate-skills.sh OLD_DIR NEW_DIR`. It re-points every link under `~/.agents/skills/` and `~/.claude/skills/` whose target starts with `OLD_DIR`, and reports links that still dangle.

## Philosophy

- **Own what I wrote, point to the rest.** Skills I wrote or forked live here in full. Skills I only install get a link and a line in the index below.
- **Big prefix.** Every skill I write starts with `big-`, so it is never confused with an installed one.
- **Long tasks use workflows, small jobs use helpers.** For work that spans several sessions I use workflow skills in the style of Matt Pocock's and poteto's (write a plan, work through it, audit it). Single-purpose helpers such as `unslop` cover the small jobs.
- **One source of truth, symlinked.** This folder is the authoritative copy. `~/.agents/skills/` is the agent-neutral location, and `~/.claude/skills/` links through it.
- **Plain prose.** Agent docs follow `writing-for-agents` for structure and `unslop` for sentences. Human docs follow `big-human-docs`.
- **Manual by default.** My skills set `disable-model-invocation`, so they run only when I type their name. `big-human-docs` is the exception.

## Skills

All skills here are mine and live in this folder.

| Skill | What it does |
| --- | --- |
| [`big-human-docs`](big-human-docs/SKILL.md) | Writes READMEs, guides and comments by applying pstack's `unslop` with two rule changes. Claude starts it by itself. |
| [`big-maintenance-skill`](big-maintenance-skill/SKILL.md) | Scans a project and files one maintenance issue for an agent to run later. |
| [`big-report-setup`](big-report-setup/SKILL.md) | Records a report's core idea, audience, data, format and template in `docs/agents/big-report.md`. |
| [`big-report-writing`](big-report-writing/SKILL.md) | Writes a report in six modes: template, cleanup, evaluation section, feedback, finalize and apply a spec. |
| [`big-report-auditing`](big-report-auditing/SKILL.md) | Reads a report as a co-researcher, raises concerns as questions, checks citations and writes `<report>.audit.md`. |
| [`big-report-retro`](big-report-retro/SKILL.md) | Compares a finished session with `docs/agents/big-report.md` and proposes updates. |

Some skills call other skills. Install these together:

| Skill | Also install |
| --- | --- |
| `big-human-docs` | `unslop` (pstack) |
| `big-maintenance-skill` | `big-human-docs`, `unslop`, `writing-for-agents` (Matt Pocock) |
| `big-report-writing` | `big-report-setup`, `big-report-retro`, `unslop` |
| `big-report-auditing` | `big-report-setup`, `big-report-writing`, `unslop` |
| `big-report-retro` | `big-report-setup` |

The report skills are modeled on Matt Pocock's skills.

## Agent docs

These files are the same for every agent. Claude Code reads them through symlinks in `~/.claude/`.

- [`agent-docs/CLAUDE.md`](agent-docs/CLAUDE.md) is the global instruction file. It imports `RTK.md` and requires `writing-for-agents` and `unslop` for agent docs.
- [`agent-docs/RTK.md`](agent-docs/RTK.md) describes [RTK](https://github.com/rtk-ai/rtk), a CLI proxy that trims command output to save tokens.
- [`agent-docs/statusline.sh`](agent-docs/statusline.sh) prints the model name, effort level and context window use.

## Workflow

For a task that runs over many sessions:

1. Pick the shape of the work. Use `/architect` to sketch types and structure first, or `/figure-it-out` for a large migration.
2. Log decisions as you go with `/show-me-your-work`, so a reviewer can check the trail afterward.
3. Write tests first with `/tdd` when the bug has a cheap local test target.
4. Check the change with `/blast-radius` and `/interrogate` before it ships.
5. Run `unslop` or `big-human-docs` over any prose you wrote.

For a report, run `/big-report-setup` once per project, then write with `/big-report-writing` and audit with `/big-report-auditing`. Apply the audit with the writing skill's apply mode and audit again until tiers 1 and 2 come back empty. Run `/big-report-retro` at the end of the session.

## Skills I use from elsewhere

Last updated: 2026-12-13. This list changes, so check the date.

### Claude Code built-ins

| Skill | Use |
| --- | --- |
| `/code-review` | Review a diff or PR for bugs. |
| `/simplify` | Clean up changed code. |
| `/security-review` | Review pending branch changes for security issues. |
| `/init` | Generate a starter `CLAUDE.md`. |
| `/loop`, `/schedule` | Run a prompt on an interval or a cron schedule. |
| `/update-config` | Edit `settings.json` and hooks. |
| `/fewer-permission-prompts` | Build a command allowlist from past sessions. |

### Plugins

| Plugin | Source | Use |
| --- | --- | --- |
| `ponytail` | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Pushes code toward the shortest working solution. |
| `frontend-design` | claude-plugins-official | Guides visual design when building UI. |
| `mattpocock-skills` | claude-plugins-official | Workflow skills, listed below. |

Install with `/plugin marketplace add <repo>`, then `/plugin install <name>`.

### Matt Pocock's skills (`mattpocock-skills`)

| Skill | Use |
| --- | --- |
| `grilling` | Questions me on a plan until the gaps show. |
| `domain-modeling` | Builds `GLOSSARY.md` and ADRs. |
| `codebase-design` | Vocabulary for deep modules and seams. |
| `research` | Gathers findings from primary sources into a Markdown file. |
| `prototype` | Builds a throwaway prototype to answer a design question. |
| `diagnosing-bugs` | Loop for hard bugs and regressions. |
| `tdd` | Test-first development. |
| `code-review` | Reviews changes against repo standards and the originating spec. |
| `pr` | Writes a PR body. |
| `wizard` | Generates a bash script that walks me through manual steps. |
| `writing-for-agents` | Structure rules for skills, `CLAUDE.md` and `AGENTS.md`. |

### pstack ([poteto/pstack](https://github.com/poteto/pstack))

Installed in `~/.agents/skills/`.

| Skill | Use |
| --- | --- |
| `poteto-mode`, `poteto-help` | Concise working style, and a guide to picking a skill. |
| `setup-pstack` | Sets which models pstack uses per role. |
| `architect` | Sketches types and module structure before code. |
| `figure-it-out` | Designs an auditable playbook for large changes. |
| `show-me-your-work` | Keeps a TSV decision log for unattended work. |
| `swarm` | Fans out parallel workers and returns one report. |
| `tdd` | Test-first, only when the test path is cheap. |
| `blast-radius` | Finds what a change could break elsewhere. |
| `interrogate` | Adversarial review where only proven findings survive. |
| `benchmark-checklist` | Vets a performance measurement before I report it. |
| `how`, `why` | Explain how code works and why it was built that way. |
| `teach` | Combines `how` and `why` into one explanation. |
| `no-comments`, `no-prose` | Replace comments and agent prose with code and checks, then prune the rest. |
| `technical-writing` | Layered standard for docs, RFCs and commit messages. |
| `unslop` | Strips AI writing patterns. |

## Caveats

- `tdd` exists in both Matt Pocock's skills and pstack. I have not recorded which one wins when both are installed.
- `plain-docs/` contains only an empty `assets/` folder and has no `SKILL.md`. It does not use the `big-` prefix and is not listed above.
- The built-in list is what I use most. It is not every built-in skill.
