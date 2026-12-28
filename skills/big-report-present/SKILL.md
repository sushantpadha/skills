---
name: big-report-present
description: Present agentic work or research to an author outside its domain as one HTML report, then revise it on their feedback.
disable-model-invocation: true
---

# Big report present

Present your work so the author, likely new to its domain, can understand, vet and steer it. The work and its conclusions are the main outcome.

## Read first

Before writing, read all of these. The report is judged on what they ask for.

- [`sections.md`](sections.md): what each section holds, with its markdown.
- `general.md`, `intro.md`, `background.md`, `design.md`, `evaluation.md` and `figures.md` in `../big-report-writing/rules/`.
- `../big-human-docs/SKILL.md`: how every sentence reads.

These override the rules:

- **G.3, E.5.** One central Limits section holds every caveat and the background to judge it. Give it your hardest thought.
- **G.4.** Include the side experiments that explain how the original goal became the settled direction.
- **G.15** stands. Put deeper hierarchy in collapsible blocks.
- **F.10.** Diagram boxes may carry a light tint.

## Project doc

No setup gate. If `docs/agents/big-report.md` is missing, follow steps 7 to 9 and the build check of `../big-report-setup/SKILL.md`, filled from repo and session, with markdown in `.scratch/report/`. Create `.scratch/.gitignore` containing `*`. Record the overrides above under its Project rules, so audit and retro honour them.

## Flow

1. **Gather** from the session, repo and run records. Draft goal, settled direction, scope and exclusions, each with its source.
2. **Grill once**, in one message of at most four questions, each with your recommended answer. Cover scope, how much of the domain the author knows, and background as its own section or inline where first needed (default). Send it and end your turn before writing, even if the answers seem guessable. Skip only what the request states. Later gaps become TODO markers.
3. **Plan the figures**: the topic map, the implementation diagram, and one per evaluation question. Then **write** `report.md` and build it.
4. **Edit** the prose against `big-human-docs`, section by section.
5. **Look.** Screenshot the page and fix what renders wrong, such as overlapping diagram text or a literal `:::` from an unclosed block.
6. **Check.** A fresh subagent traces every number and claim to a file, run or source. Fix mismatches and mark the untraceable `[unverified]{.pill .blocked}`.
7. **Iterate.** Give the report path and ask for feedback, in chat or as the page's exported `FEEDBACK.md`. Edit the report directly and fold in new research as it lands. Before the first overwrite, copy the old version to `.old/` in the report folder without asking.

Done when every claim is traced, fixed or marked, the page renders clean and the author has the path.

Problems in the project itself, including ones writing exposes, go to `project-issues.md` in the report folder. Name them to the author.

## Quality

Write as a professional presenting to peers, not to a fault. Scope tightly, above all. Status and results show at a glance, and any part opens to modest detail. Each claim links to its file, run or source. Figures, data and references are inline. Define each term and code name in plain words at first use, or leave it out.

## Build

Copy this skill's `assets/present.css` and `assets/review.js` into the report folder. Build with:

`pandoc report.md -s --toc --toc-depth=2 --mathml --embed-resources -c present.css -o report.html`

Use `##` sections and `###` subsections, end `report.md` with `<script src="review.js"></script>`, and leave the assets unchanged.
