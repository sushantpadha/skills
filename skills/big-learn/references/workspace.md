# Workspace

The workspace is the folder that holds `MISSION.md` and the map, usually `learn/`. Look there first, then ask. Source paths are relative to its root, normally the folder above it.

| File | Holds |
| --- | --- |
| `MISSION.md` | Why the user is learning this, what success looks like, their mode, background and constraints. The user's words. |
| `include.txt` | Which files are sources, one glob per line from the root. `!` excludes. |
| `inbox/` | New material. Always indexed. |
| `overview.md` | The big picture in one page. |
| `map.md` | Nodes, their links and their status. |
| `sources.md` | What each source says and where. |
| `questions.md` | Open questions, as `- [ ] question (nodes: a, b)`. |
| `attempts.md` | One entry per attempt or explanation. `learn.py log` writes it. |
| `nodes/<node>.md` | A short note on a node. |
| `guides/<date>-<topic>.md` | Revision guides. |
| `notes/`, `summaries/`, `references/`, `reports/` | What the user asked for in writing. See [outputs.md](outputs.md). |
| `.cache/` | Extracted text, `manifest.json` and the page index. Rebuilt by the scripts. |

If the project's instructions ask for a suffix on AI-written notes, such as `-aigen`, add it to every Markdown file here except `MISSION.md`: `map-aigen.md`. `learn.py` finds either name.

## Modes

- **`explore`**: scattered, changing material, such as papers, docs, code and the user's own experiments. The user is building a picture that nobody has written down. Explaining comes first and testing keeps it.
- **`course`**: a settled syllabus with problems to solve. Attempts come first.

A mode sets who goes first. What the user asks for in the moment wins: "just explain", "test me".

## Terms

- **Node**: one idea that explains or decides something, small enough to test. "Pumping lemma" is a node. So is "a running kernel can't lose its memory safely". "Lecture 4" and "the Nixie paper" are sources.
- **Seen**: explained, not yet tested.
- **Passed**: solved or explained unaided once.
- **Mastered**: unaided again on a later day. A miss sends it back to failed.

## Map

A node section looks like this:

```markdown
## subword-pumping: Subword pumping lemma
- Core: A long stretch anywhere in a word can be made to repeat, so the pump can be aimed past a prefix that hides the problem.
- Needs: pumping-lemma
- Same idea as: jaffe (both repair the one-way pumping lemma)
- Details:
  - Fixing u and v protects the part of the word that must not change.
- Unsettled: none
- Sources: slides/l5.pdf p. 5-19; tutorials/tut2.pdf p. 1
- Status: untested
```

- **Needs** lists only the nodes without which this one makes no sense. Write `none` if there are none.
- **Same idea as** links two views of one idea. Say what they share.
- **Unsettled** records where sources disagree, or what nobody has shown.
- `learn.py log` writes the Status line, and `learn.py graph` draws the Mermaid graph from the sections. Edit the sections, then redraw.

## Citations

Cite the place beside each claim that carries weight:

- PDF: `papers/nixie.pdf p. 5-7, 9`
- HTML: `docs/mps.html "Client-server Architecture"`, using a heading from `manifest.json`
- Notes and code: `src/alloc.cpp:120-140`

Mark anything from your own knowledge "not from your sources", and anything you worked out yourself "my inference".

When it matters, say what supports a claim: documentation, a paper's measurement of its own system, the user's experiment, or an argument. Give the version, hardware or workload it holds for.

When sources disagree, look for the difference in assumptions that explains it, and tell the user. In a course, the lecture slides settle notation and definitions.

## Opening sources

Open only the cited places, in `.cache/text/<file>.txt`, by searching for `[p. N` or `[s. Heading`. Leave dot folders alone, since the user hides material there.

Extraction flattens superscripts and drops diagrams. Before you rely on a formula or a page marked `figure`, render it and look:

`pdftoppm -r 80 -png -singlefile -f N -l N FILE.pdf OUT`

## Scans

A scan has no text to search. Read a short one page by page as images. For a long one, use `../scripts/pages.py`:

1. `pages.py index WORKSPACE` embeds every page once, at about a second a page, so run it in the background. It skips PDFs with text unless you name one, which helps to find a diagram in a slide deck.
2. `pages.py find WORKSPACE "what the page shows"` lists the five closest pages, relevant or not. Look at them and their neighbours before you cite. A miss doesn't prove the source lacks the topic.

## Written outputs

When the user asks for something in writing, read [outputs.md](outputs.md). Before you research a topic again, look in `references/`.

## Whose writing

Sources can include the user's own notes and AI-written artifacts, so note which is which in `sources.md`. Ask when you can't tell.

- **The user's notes** show what they think and what they care about. Quote or paraphrase them in your files. Edit theirs only when asked, keeping their words, and put new material in a file of your own.
- **AI-written artifacts** are leads. Trace a claim to its primary source before you teach it, and cite that source. When the user hands you one to keep, treat it as new material.
