# General report rules

## Content

- G.1 Serve the core idea in the project doc. Include what a reader needs to follow it, and nothing past that.
- G.2 Match each claim to its evidence and to the setup that produced it: "on the three datasets we tested, A was faster than B". Use "significant" only with a significance test behind it.
- G.3 State each main result plainly. Put its caveats once, in the limitations part of its section.
- G.4 Draw only on the report's sources: the data the project doc includes, the figures, and what the author gives you. Every claim traces back to one of them. Anything the project doc excludes stays out of both text and citations. Side experiments and exploration seen in the conversation or repo stay out unless the author asks for them.
- G.5 Keep the author's content. Every fact, number, name and term the author wrote about the core idea stays. Before cutting anything else the author wrote, quote it and ask the author.
- G.6 Give the reason for each choice a reader would question, such as a design decision, a baseline or a metric. Name an alternative only when we considered it, and say why we chose against it.
- G.7 Mark every gap with the TODO marker in the project doc and leave it unfilled. Without one, use the default:
  - Markdown: `<span style="color:red">**[TODO: one-line description]**</span>`
  - LaTeX: `\textcolor{red}{\textbf{[TODO: one-line description]}}`, which needs `xcolor`
- G.8 Change a generated file through its generator script, then rerun the script.

## Sentences

- G.9 Use "we" as the actor. Write for a reader outside the project, who follows each sentence on the first read.
- G.10 Mix short and long sentences. Split a sentence that chains clauses with "which", "that" or "and", or that carries several numbers, causes or comparisons.
- G.11 Make every "it", "this" and "they" point at one obvious noun.
- G.12 Use the simple present for the system, claims and results, as in "A is faster". Use the past for the steps of an experiment we ran. Write without contractions.
- G.13 Describe our own work with neutral words such as "new" or "simple". Leave quality judgments such as "novel", "critical" and "great" to the reader.

## Structure

- G.14 Give each paragraph one point that a reader can sum up in one short sentence. Merge a paragraph of one or two sentences into its neighbour.
- G.15 Title each section in 1 to 4 words that name its question or finding, such as "Where is the signal?". The outline's generic names are hints for content, not titles. A section the rubric names keeps the rubric's name. Give a section two or more subsections or none, and no subsubsections.

## Terms and numbers

- G.16 Give each term, metric, quantity and component one name, taken from the figures, tables, code and the project doc's metric list. Write "e.g." and "i.e." in one style.
- G.17 Coin a term only when the report needs it, which in most reports is once at most. At first use, describe the idea in words, then give its name. Spell out each abbreviation at first use. Take definitions from the project doc's term list. Ask the author about a term missing from it, and note the answer for `/big-report-retro`.
- G.18 Give the precision the measurement supports, usually three significant figures, such as 81.2% over 81.23%. Use the same decimal places within a table column. In LaTeX, put numbers in math mode everywhere or nowhere.

## Figures and citations

- G.19 Refer to every figure and table in the text, and say what to look at in it.
- G.20 Cite a source for each claim about prior work. List several citations in date order. In LaTeX, use `\citet` when the citation is part of the sentence, as in "\citet{x} show", and `\citep` when the sentence stays complete without it.

## Final pass

- G.21 Finish with an unslop pass that applies every rule of the unslop skill. Arrows (`->`) are fine inside code, tables and diagrams.
