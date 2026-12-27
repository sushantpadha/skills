# Figure and table rules

## Content

- F.1 Make each key figure and table readable without the body text. Give it a caption that states what it shows and what to look at.
- F.2 Draw the core idea in one simple figure. Compare against the baseline side by side, with the same structure in both halves.
- F.3 Put the core claim's result in a full-width figure. Side analyses and ablations can share a row.
- F.16 Before the first render, write a 3-line spec: size, placement, labels. Reuse it on every iteration.

## Style

The project doc's figure style sets the palette.

- F.4 Set all figure text in a sans-serif font such as Helvetica, at about the caption size when the figure sits at its printed width.
- F.5 Export plots and diagrams as vector PDF, cropped to the content. For markdown reports, export SVG.
- F.6 Make line and scatter plots wider than tall.
- F.7 Set y-axis ticks to round values by hand.
- F.8 Draw bars as sharp rectangles.
- F.9 Add faint dashed grid lines when readers need to read values off a plot.
- F.10 Draw diagram boxes and arrows thin and pure black. Make black the darkest color, and use gray only for secondary elements. Fit the text to its box, in normal weight and normal case.
- F.11 Draw tables with horizontal rules only, as `booktabs` does.

## Layout, LaTeX only

- F.12 Place each figure within half a page of its first reference.
- F.13 Put figure captions below the figure and table captions above the table, unless the template says otherwise. Set them one or two sizes smaller than the body text.
- F.14 Center the gap between side-by-side figures on the page, and align their titles and captions.
- F.15 Put a figure narrower than the text width in a `wrapfigure` or mid-page, never alone at the top.

## Layout, markdown with the default style only

- F.17 Write a figure as `![Caption](figure.svg)`, and add `{.wide}` to let it run past the text. The page numbers figures in order, so refer to them as "Figure 1". Set a key idea in a `::: idea` block and an open question in a `::: open` block.
