# Sections

Pick what the goal needs, in this order. Each is `##`, titled under G.15. The work decides the shape: a pipeline, a measurement study, a proof and a market survey need different sections and figures. Examples below show markup, so take no content or titles from them.

## Snapshot

Always first, with no heading above the block. Four short entries.

```markdown
::: snapshot
Original goal
:   ...

Settled direction
:   ...

Current status
:   [active]{.pill .active} ...

Primary blocker
:   ...
:::
```

## Topic map

Always, right after the snapshot and with no heading, since it sits in the margin on wide screens. It shows the whole research area, including what was not tried. Use 6 to 12 topics, chosen and worded as in step 4 of `../big-learn-map/SKILL.md`: each is an idea that explains or decides something, and its sentence states the idea itself. A child depends on its parent. Link each topic to the section that covers it. Statuses are `active`, `pass`, `fail`, `dropped`, `blocked` and `open` (not explored).

```markdown
::: map
- [Caching](#introduction) Reusing a result is cheaper than computing it again.
    - [Eviction policy](#evaluation){.active} What to drop decides the hit rate.
    - [Prefetching]{.open} Loading early needs a predictable access pattern.
:::
```

## Goal and introduction

State what the work started with and what it settled on, with the side experiments that moved it. Then explain the problem from first principles, each term defined where it first appears.

## The field

What exists in this space, so the author can place the work. A table of the main models, tools or techniques: name, what it does, what it is used for, when to pick it, and whether we used it. Cover the ones we did not try. Then a short paragraph on how practitioners usually combine them, and a figure when the families or the pipeline positions are clearer drawn.

## Method

How we work, readable at a glance, and intuitive before precise:

- For each idea, first the problem it solves and a plain picture of how, then the mechanism and its numbers.
- The steps as a numbered list with bold lead-ins.
- For each choice a reader would question: what we use, why, and the alternative. Write "no reason recorded" where that is true.

## Implementation

Make the reader see the thing run, inside the parts you did not write too. Read the library or model code for them. Usually that means following **one real example from start to finish**, such as an input through a pipeline, one data point through an analysis, or one case through a proof. Name the example and where it came from.

1. **One detailed diagram first.** Every stage is a box with its name and the actual value for this example, such as a shape, count, size or setting. Arrows show what flows where, including loops and branches. Number the boxes. Tint boxes by role only when it helps (`class="box c1"`).
2. **Then one numbered paragraph per box**, in the same numbering: a bold lead-in that names the action, one to three sentences on what happens and why, then its real artifact (prompt, code excerpt of at most 6 lines, record, output). A stage with no artifact or value to show merges into its neighbour.
3. **End with the result itself**, visible or playable.

Get the values by reading or running the code. A box you could draw for any project is too shallow. One diagram carries both how the thing works and this example, so Method does not draw it twice.

Draw the diagram as inline SVG, on a grid, with no blank lines inside it. Every `.line` gets the arrowhead, so keep the `<marker id="a">`:

```html
<figure>
<svg class="diagram" viewBox="0 0 760 180" role="img" aria-label="...">
<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z"/></marker></defs>
<rect class="box" x="20" y="10" width="330" height="56"/>
<text class="s" x="24" y="22">1</text>
<text x="185" y="34" text-anchor="middle">Stage name</text>
<text class="s" x="185" y="50" text-anchor="middle">actual value</text>
<polyline class="line" points="185,66 185,110"/>
<rect class="box c1" x="20" y="110" width="330" height="56"/>
</svg>
<figcaption>What it shows and what to look at. Grey numbers match the steps below.</figcaption>
</figure>
```

## Evaluation

Follow `evaluation.md` in full: numbered questions, each with its metric, then setup, then one block per question, titled with the question.

Show the data as a figure wherever there is a trend, comparison or distribution: a plot per question, or a side-by-side of a good and a failing example. Use a table for exact values the reader will look up. Draw plots with a script in `figures/` that reads the run data and writes SVG, using `#2a78d6`, `#e0703a`, `#2e9e6a`, `#7a5cc7` and `#c8443a`. Under each figure, say what it shows and what it does not.

## Conclusions and next steps

What we concluded, then what the author should do next, most important first, with the reason and exact commands.

## Limits

The one home for caveats, including the bugs and inconsistencies your review found that bear on a conclusion. For each, give the background to judge it and what it changes about the conclusions. End with open questions.

## Sources

`## References`, a numbered list of the papers, model cards and docs the research read or relies on, cited as `[1](#references)` where the claim is made. Open each one before citing it. Then link the raw data and code.

## Blocks

A `<details>` block holds logs, long tables and deep steps. Leave a blank line after `<summary>` and before `</details>`.

```markdown
::: tree
<details open>
<summary>Root of an experiment or decision lineage</summary>

<details>
<summary>[dropped]{.pill .dropped} Branch name: one-line reason</summary>

...

</details>

</details>
:::

::: grid
![Good case](good.svg)

![Failing case](bad.svg)
:::
```

In a tree, open only the root and the active branch. Each figure or media element in a `grid` is its own paragraph. Add `{.keep}` to an SVG with true colors, such as a screenshot, so dark mode leaves it alone.
