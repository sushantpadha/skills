# Workspace

Use `<subject>/learn/` for all three commands. Create paths as needed. Source paths are relative to `<subject>/`.

| File | Holds |
| --- | --- |
| `MISSION.md` | Why the user is learning this, what success looks like, their flavour, background and constraints. The user's words. |
| `include.txt` | Which files are sources, one glob per line from the root. `!` excludes. |
| `inbox/` | New material. Always indexed. |
| `overview.md` | The big picture in one page. |
| `map.md` | Nodes, their links and their status. |
| `sources.md` | What each source says and where. |
| `questions.md` | Open questions, as `- [ ] question (nodes: a, b)`. |
| `sessions.md` | One compact entry per study conversation, including quick questions, mapping and revision. |
| `experiments/<slug>/` | Approved code, inputs and results. |
| `attempts.md` | One entry per attempt or explanation. `learn.py log` writes it. |
| `nodes/<node>.md` | A short note on a node. |
| `guides/<date>-<topic>.md` | Revision guides. |
| `notes/`, `summaries/`, `references/`, `reports/` | What the user asked for in writing. See [outputs.md](outputs.md). |
| `.cache/` | Extracted text, `manifest.json` and the page index. Rebuilt by the scripts. |

If the project's instructions ask for a suffix on AI-written notes, such as `-aigen`, add it to every Markdown file here except `MISSION.md`: `map-aigen.md`. `learn.py` finds either name.

## Glossary

- **Flavour** (formerly Mode in `MISSION.md`) sets the default opening. In `course`, try a problem first. In `explore`, make sense of scattered material together.
- **Activity** is the current move. Explain, derive, discover, experiment, examine or explore outside sources. A request overrides the default.
- **Style** is how an explanation reads. Professor gives a connected argument. Tutor builds it in dialogue.
- **Node** is one testable idea. A **test** is an ability the mission requires on that node. The log calls the question type `--style`.
- **Session** is one study conversation. An **attempt** is one answer to a substantive problem, including the hints leading to it.

## Session procedure

Set `WS` to the subject's `learn/` folder and `TOOL` to [learn.py](../scripts/learn.py). Use absolute paths. Before answering, start one entry per conversation and check progress. Add `--aigen` to the first command if the project requires it.

```sh
python3 "$TOOL" session "$WS" --summary "actual topic"
python3 "$TOOL" progress "$WS"
```

Update the entry with the printed id.

```sh
python3 "$TOOL" session "$WS" --id ID --summary "Attention. Asked why logits grow. Untested." --next "Predict how doubling width changes variance."
```

Reuse the id whenever evidence or the next step changes. Replace the summary with the cumulative takeaway, any misconception and what the learner did independently. Omit `--next` when done. Keep it to a few lines. Without a mapped node, the session entry suffices.

For each mapped problem, run `learn.py log` once. Skip intermediate guesses. If the learner tried and got stuck, log `failed` even if they then ask for the answer. Record the explanation in the session. Use `told` if they abandon an attempt before showing where they got stuck. Reserve `explained` for problems they never attempted.

```sh
python3 "$TOOL" log "$WS" --node attention --question "Why scale?" --source "lecture 3" --style derive --result hinted --type missing-fact --why "Needed the variance sum rule"
```

Use `log --help` for choices. For a miss, give the cause in `--type` and what they tried and missed in `--why`. Keep a useful example or trap in the node note. Put unresolved subject questions in `questions.md`. Ask before changing a node, its links or tests. Run `check "$WS"` after map edits.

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
- Tests: prove, apply
- Status: untested
```

- **Needs** lists only the nodes without which this one makes no sense. Write `none` if there are none.
- **Same idea as** links two views of one idea. Say what they share.
- **Unsettled** records where sources disagree, or what nobody has shown.
- `learn.py log` writes the Status line, and `learn.py graph` draws the Mermaid graph from the sections. Edit the sections, then redraw.

Tests use the question types in `log --help`. Pick only the ones the mission calls for. Seen means explained. Passed means one unaided success. Mastered requires unaided wins on separate days and evidence for every listed test since the last miss. At least one win must go beyond recall. Recheck marks older mastery records with incomplete evidence. A miss resets the streak. Prefer missing tests on review. Preserve existing records and check older mastery claims against `progress`.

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
