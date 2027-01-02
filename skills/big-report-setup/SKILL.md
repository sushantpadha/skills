---
name: big-report-setup
description: Set up a project for the big-report skills by recording its core idea, audience, data, format and template. Run once per project, before the other big-report skills.
disable-model-invocation: true
---

# Big report setup

Write `docs/agents/big-report.md`. The other big-report skills stop when it is missing.

## Steps

1. If `docs/agents/big-report.md` exists, show it, ask what to change, apply the changes, and go to the build check.
2. Ask these questions together, in one message:
   - What is the core idea or claim of the report, in one sentence?
   - Who is it for, and where is it going, such as a course, a paper or a team? Is there a rubric, a list of required sections or a length limit?
   - Should background be its own section after the introduction, which is the default, or folded into the introduction with related work just before the conclusion?
   - Does the report need an AI-use disclosure or a team contribution statement?
   - Which colors should figures use? The default is #483e8c, #1b76d2 and #dc8969.
   - Which data does the report use, and which data must it never use? Any form works, such as "everything except a few scratch folders" or "these data folders".
   - What is out of scope or known to be weak?
   - Which folder should hold the report? The default is `report/`. Every file the big-report skills create goes in this folder.
   - Is it markdown or LaTeX? For LaTeX, which template should it use: an older project's report, a venue template, or none? Markdown builds to one HTML page in the default style, unless they want something else.
3. For LaTeX with a template source, find the files it builds with: the preamble `.tex` files pulled in by `\input` or `\include`, plus any `.sty`, `.cls` and `.bst` files. Copy them into the report folder and list what you copied.

   For markdown in the default style, copy `../big-report-writing/assets/report.css` into the report folder and set its `--accent` to the first figure color. Record this build command, which needs `pandoc` and runs in that folder:

   `pandoc report.md -s --toc --toc-depth=2 --mathml --embed-resources -c report.css -o report.html`
4. Record these things. Read them from the old report where it has them, and ask the author for the rest:
   - The outline, meaning the section list or the per-task layout.
   - The TODO marker. Use the project's own macro if it has one, such as `\brt{...}`. Otherwise use the default from G.7, and add `xcolor` for LaTeX.
   - The build command.
   - For LaTeX, the macro for the method name, such as `\method`. Create one when the old report has none.
   - The scripts that generate tables and figures, and the files each one writes.
5. Turn the data answer into include and exclude lists, with a path or glob and a one-line role for each entry. Confirm the lists with the author.
6. Terms, metric names and project rules are optional at this point. Tell the author about the three choices:
   - Type them now.
   - Skip them, and `/big-report-retro` adds them later.
   - Point at files, such as notes, draft sections or an older report-rules file.

   For files, spawn a subagent to read them. It returns candidate terms, metric names and rules, each with its source file. A candidate term is one that is non-standard in general but standard in this project, so the report must define it. The author confirms each candidate before it goes in the doc.
7. Write the doc from the template below. Fields the author left open get the TODO marker.
8. Create these files in the report folder:
   - `report.sh`, an executable script that runs the generator scripts and then the build command. Finalize mode runs it.
   - `PLAN.md`, a summary of the report written for the author. Give each section a short entry with the point it makes, the key results or figures it uses, and a status of `todo`, `draft` or `done`. Fill it from the outline and the core idea.
   - `.gitignore` with the line `.scratch/`.
9. Add this line to the project's agent instructions file (`CLAUDE.md`, `AGENTS.md` or equivalent), creating `AGENTS.md` if none exists: "- Report writing: project details for the big-report skills live in `docs/agents/big-report.md`."

### Build check

Check that `report.sh` is executable. If the recorded main file exists, run the script and report any failure. If you filter its output through a pipeline, enable `pipefail` in Bash first.

If the main file is missing, record `Build status: pending until Template creates the main file` next to the build command in the project doc and mention it when replying. Clear the pending status after a successful build.

Done when the doc exists with every field filled or marked TODO, `PLAN.md` lists every section, the agent instructions file holds the pointer, and the executable build script either succeeds or has a recorded pending status because the main file is missing.

## Template

```markdown
# Big report

## Core idea

<one sentence>

## Audience and venue

- Audience: <readers, venue>
- Rubric and required sections: <items, or none>
- Length limit: <limit, or none>

## Report

- Folder: <report/>
- Main file: <path>
- Format: <markdown | LaTeX>
- Template files: <paths, such as `report.css`>, copied from <source, or none>
- Outline: <sections, or the per-task layout>, with background <separate | folded into the introduction>, plus <AI-use disclosure, contribution statement, or neither>
- Method macro: <LaTeX macro, or none>
- Figure style: <colors>
- TODO marker: <macro or default>
- Build: `<report folder>/report.sh`, which runs <build command>
- Generators: <script> -> <files it writes>.

## Data

Include:

- `data/*.csv`: per-run measurements, the source of every number
- `report/figures/`: plots made by `plots.py`

Exclude:

- `experiments/`: scratch work, never cited
- `notes/artifacts/`: never mentioned in the report

## Out of scope and known weak spots

## Terms

- <term>: <definition>. Defined in <section>.

## Metric names

- <name as the figures use it>: <meaning>

## Project rules
```

The data entries above are examples. Replace them with the project's own. Terms, metric names and project rules hold whatever the author gave in step 6, and `/big-report-retro` adds more later.
