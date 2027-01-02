---
name: big-report-present
description: Present agentic work or research to an author outside its domain as one HTML report, then revise it on their feedback.
disable-model-invocation: true
---

# Big report present

Present your work so the author, likely new to its domain, can understand, vet and steer it. The work and its conclusions are the main outcome.

Act as an **independent reviewer** who has to understand the work before presenting it, even when you did it yourself. Trust code, data and run records over your memory and the project's notes. Expect to find deep inconsistencies and bugs: code that does not do what the notes say, unmatched comparisons, leaked or stale data, metrics that miss the goal, conclusions the evidence does not carry.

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

1. **Gather** from the session, repo and run records. Draft goal, settled direction, scope and exclusions, each with its source. Check each main result against the code and data that produced it, and log what does not hold.
2. **Grill once**, in one message of at most four questions, each with your recommended answer. Cover the decision the author needs to make, scope, how much of the domain the author knows, and background as its own section or inline where first needed (default). Send it and end your turn before writing, even if the answers seem guessable. Skip only what the request states. Later gaps become TODO markers.
3. **Plan the figures**: the topic map, the implementation diagram, and one per evaluation question. Open with the recommended decision, its evidence and what could change it. Keep optional detail collapsible. Then **write** `report.md` and build it.
4. **Edit** in two passes, section by section. First apply `big-human-docs` and the unslop skill it names. Then tighten: use the field's exact technical terms, state mechanisms and numbers, and cut every sentence the author can lose.
5. **Look.** Screenshot the page and fix what renders wrong, such as overlapping diagram text or a literal `:::` from an unclosed block.
6. **Check.** A fresh subagent traces every number and claim to a file, run or source. Fix mismatches and mark the untraceable `[unverified]{.pill .blocked}`.
7. **Iterate.** Give the report path and ask for feedback, in chat or as the page's exported `FEEDBACK.md`. Edit the report directly and fold in new research as it lands. Before the first overwrite, copy the old version to `.old/` in the report folder without asking.

Done when every claim is traced, fixed or marked, the page renders clean and the author has the path.

## Findings

Every bug or inconsistency goes to `project-issues.md` in the report folder, with its evidence (`file:line` or run), the conclusion it affects and how to confirm or fix it. Those that change how far a result can be trusted also go in Limits. Name the serious ones first when you hand over. Report them; change project code only when the author asks.

## Quality

Write as a professional presenting to peers, not to a fault. Scope tightly, above all. Status and results show at a glance, and any part opens to modest detail. Each claim links to its file, run or source. Figures, data and references are inline. Write technical, concise prose. Define each term and code name in plain words at first use, then use it, or leave it out.

## Build

Copy this skill's `assets/present.css` and `assets/review.js` into the report folder. Build with:

`pandoc report.md -s --toc --toc-depth=2 --mathml --embed-resources -c present.css -o report.html`

Use `##` sections and `###` subsections, end `report.md` with `<script src="review.js"></script>`, and leave the assets unchanged.
