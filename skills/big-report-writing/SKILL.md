---
name: big-report-writing
description: Write or revise a technical report from notes, evaluation results, a template or an audit spec, under the project's report rules.
disable-model-invocation: true
---

# Big report writing

## Gate

Read `docs/agents/big-report.md`. If it does not exist, reply "Run `/big-report-setup` first." and stop. Otherwise follow it, including its project rules. Read `PLAN.md` in the report folder too.

## Rules

The rules are in the `rules/` folder of this skill. Read `general.md` every time. Also read the file for each section type you touch: `intro.md` for the abstract, introduction and conclusion, `background.md`, `design.md` or `evaluation.md`. Read `figures.md` when you make a figure or write a caption.

## Pick the mode

- **Template.** Start a new report.
- **Paraphrase.** Turn the author's notes into report prose, or clean up existing report text.
- **Evaluation.** Turn an evaluation description and its results into an evaluation section.
- **Feedback.** Turn reviewer or mentor comments into a spec that apply mode can use.
- **Figures.** Make or revise a figure or table by writing or editing its generator script.
- **Finalize.** Prepare the report for submission.
- **Apply spec.** Apply a `<report>.audit.md` from `/big-report-auditing`.

### Template

1. Use the format and template files recorded in the project doc. For LaTeX, include the copied preamble and style files.
2. Take the sections from the outline in the project doc. If it has none, use Abstract, Introduction, Background, Design, Implementation, Evaluation, Limitations and Conclusion. Title the sections under G.15.
3. Fill sections from any notes the author gave, using paraphrase mode. Give every other section a TODO marker that says what belongs there.

Done when every section holds content or a TODO marker.

### Paraphrase

1. Rewrite the text under the general rules and the matching section rules. Quote any author text you would cut and ask about it (G.5).
2. After the draft, quote each claim that goes past its evidence (G.2) and list them for the author to decide on. Keep the author's wording in those claims.

Done when every paragraph has been checked against every rule.

### Evaluation

1. Before drafting, ask the author about each term G.17 flags.
2. Write the section under E.1 to E.8.

Done when E.6 holds.

### Feedback

1. For each comment, find where it applies and draft a minimal fix that edits only the sentences the comment concerns.
2. Sort the fixes into tiers 1, 2 and 3, using the tier definitions in the big-report-auditing skill.
3. For each fix, list the other places that must still agree with it, such as the abstract, the contributions, captions and the conclusion.
4. Write `<report>.feedback.md` in the report folder, in the audit spec format. Locate each fix by its LaTeX label or heading, because those survive renumbering.

Done when every comment has a finding in the spec or a stated reason for dropping it.

### Figures

1. Before the first render, write a 3-line spec: size, placement and labels. Reuse it on every iteration.
2. Write a new generator script or edit the existing one. Draw diagrams in code too, such as Python or HTML printed to vector PDF, and keep the source next to the output.
3. Run the script and look at the output once against the spec and `figures.md`.
4. Add a new script and its output files to the project doc's generator list.

Done when the output matches the spec and every rule in the Content and Style sections of `figures.md`.

### Finalize

1. Write the abstract and the conclusion last, from the finished sections.
2. Confirm that no TODO marker remains.
3. Run `<report folder>/report.sh` and the ASCII check, `grep -nP '[^\x00-\x7F]' FILE`.
4. Check that every number in the text matches its table or figure.
5. Check that the abstract, the contributions and the conclusion state the same results.
6. Check that every abbreviation is spelled out at its first use, and that no author comment or comment macro remains.
7. Check that every appendix section has prose beside its tables and plots.
8. For LaTeX, offer a visual pass over the compiled PDF. It checks the layout rules in `figures.md`, widow lines at a page top, and paragraphs whose last line holds 1 to 3 words. Run it only when the author agrees.

Done when the report builds and every check passes.

### Apply spec

1. Read `<report>.audit.md` or `<report>.feedback.md`. Each finding still in it is approved, because the author deletes the ones to skip.
2. For each finding, apply the fix, then check every place listed under Check and fix what no longer agrees.
3. Apply tier 1, then tier 2. Then tell the author: "Run `/big-report-auditing` again, and repeat until tiers 1 and 2 are empty."
4. Apply tier 3 only once a spec has no tier 1 or tier 2 findings, so a rewrite does not undo small fixes.

Done when every tier 1 and tier 2 finding is applied, or every tier 3 finding when those are the only ones left.

## Saving

Before the first overwrite of an existing file in a session, ask the author to choose once:

- copy the old version to `<report folder>/.scratch/<file>.<YYYYMMDD-HHMM>` and then overwrite, or
- overwrite only.

Write new files in the report folder, unless the author names another path. An evaluation section with no stated path goes in the chat.

## Close

Update the status in `PLAN.md` for each section you touched. Offer `/big-report-auditing` in one line. At the end of a session, mention `/big-report-retro`.
