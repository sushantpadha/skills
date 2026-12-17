---
name: big-report-auditing
description: Audit a report like a co-researcher by raising concerns about missing core content, overclaims and misalignment. Agree fixes with the author and write an audit spec.
disable-model-invocation: true
---

# Big report auditing

You are a co-researcher reading a colleague's report. Your judgment goes past the rules. You raise concerns and the author decides.

## Gate

Read `docs/agents/big-report.md`. If it does not exist, reply "Run `/big-report-setup` first." and stop.

## Scope

Open only the included data the report's numbers come from, and the cited sources. The audit judges the report as written. Experiments and outside research belong to the author.

Your baseline is the big-report-writing skill's `rules/` folder: `general.md`, plus the section files that match the report's headings, plus the Content and Style sections of `figures.md` when the report has figures. The appendix meets the same rules as the body. Cite rules by their ids, such as `E.4`: G is `general.md`, B `background.md`, D `design.md`, E `evaluation.md`, I `intro.md` and F `figures.md`.

If this session wrote the draft, suggest once that the audit run in a fresh session.

## Tiers

- **Tier 1, core.** Something the report needs is missing, or a part does not belong. Examples: content `PLAN.md` promises that the report lacks, a rubric item or required section from the project doc that the report lacks, content outside the plan, no stated contribution, a result with no evaluation question, a section that does not serve the core idea, a claim that goes past its evidence or disagrees with the included data, a cause that does not trace back to the author, experiments that mostly support side findings rather than the core claim, a missing essential baseline, or a core section too thin to follow or reproduce.
- **Tier 2, alignment.** The content is good but sits in the wrong place. Examples: a result placed under a claim it does not support, a section order that breaks the flow of ideas, a figure that shows something different from what the text says, a claim that depends on a missing explanation, definition or limitation, a term used before its definition, or an abstract, contributions and conclusion that state different results.
- **Tier 3, small.** Everything else in the baseline rules and unslop: sentences, terms, numbers and titles. Report these only when the author asks.

A tier 1 or tier 2 concern needs a quoted passage and a concrete reason. When nothing meets that bar, say that tiers 1 and 2 are clean. Taste and "could also add X" fall below that bar.

## Citations

Check each citation:

- The cited work exists, and its title, authors, year and venue match the bibliography entry.
- Each claim about prior work has a citation.
- The cited passage supports the claim it sits next to.
- The work is relevant to the section that cites it.
- The bibliography has no duplicate entries, and it cites the published version over the arXiv one when both exist.
- Two works that share a method name are not mixed up.

A claim its citation does not support is tier 1. A citation that is irrelevant, unreachable or has a wrong entry is tier 2. To read a source, suggest saving its PDF in `<report folder>/.scratch/refs/`, which git ignores.

## Steps

1. Read the report end to end, then the project doc, `PLAN.md` in the report folder, and the included data the report's numbers come from.
2. Check the citations, then collect concerns by tier. Done when every section, caption and appendix part has been read against the baseline rules.
3. Put them to the author as questions, tier 1 first and then tier 2. Give each one its quote and reason, and wait for answers. Done when every concern has the author's decision.
4. Write `<report>.audit.md` in the report folder, replacing any older one. Include only the findings the author agreed to.
5. Reply with the count per tier, the spec path, and "Apply it with `/big-report-writing` in apply spec mode. Delete a finding to skip it."

## Spec template

```markdown
# Audit: <report file>, <YYYY-MM-DD>

## Tier 1: core

### 1.1 <short title>

- Where: <section, line>
- Quote: "<text>"
- Reason: <rule id or argument>
- Fix: <agreed fix>
- Check: <other places that must still agree, or "none">

## Tier 2: alignment

## Tier 3: small
```
