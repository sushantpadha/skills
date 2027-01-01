# Written outputs

The user's word picks the format. Files go in the workspace.

| They ask for | Write |
| --- | --- |
| report | `reports/<topic>.html`, built as in [Reports](#reports) |
| visual or interactive walkthrough | `reports/<topic>.html`, written by hand with inline CSS and JavaScript |
| notes, or an explainer to keep | `notes/<topic>.md`, what the user would want to reread |
| summary | `summaries/<topic>.md`, one page at most |
| reference notes | `references/<topic>.md`, as in [Reference notes](#reference-notes) |

Follow [styles](styles.md) for every one the user will read, and `../../big-human-docs/SKILL.md` for notes and summaries. HTML is always one file that opens offline.

Start from the overview's frame and cover only what the topic needs. Keep citations beside the claims, and keep the marks for inference, outside knowledge and unsettled points.

## Reference notes

These are for you, in later sessions. Write them after your own research, or when a topic took real work to piece together. Go to primary sources, and save any new one in `inbox/`.

Start with the date and the question. Record what you would otherwise have to look up again: definitions, numbers with their conditions, how sources differ, dead ends and where you looked. Terse is fine. When you use a note later, cite the primary source it names.

## Reports

A report argues one answer to one question, for a reader who hasn't seen the sources.

1. **Read the rules** in `../../big-report-writing/rules/general.md` and `figures.md`. Skip the LaTeX ones. Where they name a project doc, use `MISSION.md` for the core idea and audience, and `sources.md` for the allowed sources.
2. **Plan the sections and figures.** Write down the one thing each figure shows. Include the map. Give each main mechanism or method its own diagram showing how it works. When there are several sources or methods, add a table that compares them on the choices from the overview.
3. **Write** `reports/<topic>/report.md`, with `title`, `subtitle` and `date` in YAML front matter. Answer the question in the first two sentences. For a comparison, say what decides the choice there. Put the figures beside the file as SVG.
4. **Trace every claim**, including those in tables, captions, figures and advice. Each has a citation or a mark such as "my example". An example or proof that you worked out needs the mark even when its method is cited.
5. **Build** it from that folder, where `REPORT_CSS` is the full path to `../../big-report-writing/assets/report.css`:

   `pandoc report.md -s --toc --toc-depth=2 --mathml --embed-resources -c REPORT_CSS -o ../<topic>.html`

6. **Look** at every figure, then at the page. Fix clipped text, crossing arrows and labels too small to read. With Chrome, using a larger height for the page:

   `google-chrome --headless --screenshot=OUT.png --window-size=1200,900 FILE`

Making the figures:

- **Map:** `learn.py graph WORKSPACE --svg reports/<topic>/map.svg`, with `--node a,b,c` for part of it. The caption explains the colours: blue seen, yellow passed, green mastered, red failed.
- **Architecture and flow:** Graphviz `dot`, or SVG by hand when position carries meaning, such as memory layout or a timeline. Check each box and arrow against a cited page. Put compared systems side by side in the same layout.
- **Markup:** as in F.17 of `figures.md`. Use `::: idea` for a principle and `::: open` for an unsettled point.

Check the built HTML for the map and each planned diagram. Done when the page builds without warnings, every figure has a caption and a reference in the text, and `learn.py check WORKSPACE` passes. Give the user the path and the answer in two sentences.
