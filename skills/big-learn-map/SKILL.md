---
name: big-learn-map
description: Set up a learning workspace, read its sources, and build or update a map of the core ideas and how they connect.
disable-model-invocation: true
argument-hint: "[folder or question, or new material to add]"
---

# Learning map

Use absolute paths. Set WS to the subject folder's `learn/` and TOOL to [learn.py](../big-learn/scripts/learn.py). Before answering, run `python3 "$TOOL" session "$WS" --summary "actual topic"` once per conversation. Add `--aigen` if required locally. Reuse the printed id for [updates](../big-learn/references/workspace.md#session-procedure). Experiments require [explicit approval](../big-learn/references/experiment.md) before coding, delegation or execution.

Build the understanding that `/big-learn` teaches from. The user can read any one source alone. What they lack is the frame that makes the sources one subject, so most of the work here is thinking across them.

Read `../big-learn/references/workspace.md`, the workspace format. Run `python3 "$TOOL" progress "$WS"`.

Read and think in this session, since a subagent's summary loses the details that connect sources. If you are a smaller model than `../big-learn/references/models.md` picks for a map, say so once, then carry on.

If the workspace has a map, go to [Update](#update).

## 1. Set up

Look at the folder first. Then send one message that proposes an answer to each of these, for the user to correct:

- **Mission.** What they want to understand or be able to do, as a question if they have one.
- **Flavour.** `explore` or `course`.
- **Background.** What they already know well.
- **Sources.** A short list to read now, reference works to look things up in, and what to leave out. Start with few, since material can join later.
- **Workspace.** If this is a git repository, say whether it tracks `learn/`.

Skip what `MISSION.md` and `include.txt` already answer. If both are complete, go on. Write the agreed answers to those two files.

## 2. Read

Run `scripts/extract.py ROOT WORKSPACE`. It reports each file's size and marks files over 40,000 words as `REFERENCE`.

Read the listed sources whole, starting with the ones that define terms for the others. For a course, that is course order. Three kinds differ:

- **Reference works and source code:** the contents page or outline, then only the parts another source leans on.
- **Scans:** see Scans in the workspace format.
- **Two versions of one work:** the newer, noting what changed.

After each file, write its section in the sources file before you open the next, so an interrupted run loses nothing. For a lecture, say what each page range claims or does. For a tutorial, list each problem and the idea it tests. For the user's own notes, record what they think and what puzzles them. For a paper, post or design document, record the argument:

```markdown
## papers/nixie.pdf
Paper, OSDI 2026. Read whole.
- Problem: ... (p. 1-2)
- Key move: the one decision the rest follows from (p. 3)
- Because: the constraint or observation that forces it (p. 2, 4)
- Costs: what it gives up, admitted or not (p. 11)
- Evidence: what was measured, on what, against what (p. 9-11)
- Assumes: what must hold for it to work
- Against others: where it agrees, disagrees or talks past them
```

This step is done when every file in `manifest.json` has a section, or a line saying how far you read it.

## 3. Find the frame

Do this before you write any node. If the learner wants to discover the structure, use Discover in `../big-learn/references/teaching.md` before revealing your synthesis. Work out:

- **The tension.** Which facts about the world make this hard? Often two things that everyone wants and can't have together.
- **The choices.** The few decisions that any solution must make. Each source is a set of answers to them.
- **The threads.** Ideas that keep returning under different names, including ones the user knows from their background.
- **The gaps.** Where sources conflict, or where all of them assume something nobody shows.

Then test the frame. From it alone, predict the main design decisions of two sources, or a lecture's main theorem, and compare with the text. A surprise means the frame is missing something, so fix it and try another source. Stop when the frame explains every source you read whole, or you can say which part it doesn't explain.

Write the result as `overview.md`, one page that the user could read first and explain to a friend. Use the `professor` style in `../big-learn/references/styles.md`. Start from the problem, bring in each term when the story needs it, and leave the details to the nodes.

## 4. Draft the map

Choose 10 to 20 nodes for a full subject, 5 to 10 for one question. Prefer ideas that explain or decide things: a constraint, a mechanism, a trade-off, a result. Particular systems, special cases and named results go in Details, as answers to a node's idea.

Title each node with the name the field or course uses, or a short claim if it has none. Write each Core as the idea itself, a sentence someone could use to work out the details:

- A core: "Two words are equivalent when no suffix tells them apart, and the classes are the states."
- Only a label: "Covers the Myhill-Nerode theorem."

Link by what an idea depends on. Lecture order and publication order are hints. Give `Same idea as` real thought, since these links are what the user is missing. Set Tests to the few abilities the mission needs on that idea. Start every node as `untested`, and put the gaps you found in the questions file.

Check each Core and Detail against its cited places. Then run `learn.py graph WORKSPACE` and `learn.py check WORKSPACE`, and fix what it reports.

## 5. Agree

Give the user the overview, the graph, one line per node, and the parts of the frame you are least sure of. Ask what is missing, too big or wrongly linked, and which part they are most curious about. Revise until they approve. Teaching starts with `/big-learn`.

## Update

Use this for new material, a changed source, or a user who sees the subject differently now.

1. Put new files in `inbox/`, or add them to `include.txt`. Save a web page the user links to there too. Run `extract.py` and read what is new or changed, as in Read.
2. Before you touch the map, ask what the new source does to the frame. It may support, narrow or contradict a claim, answer an open question, or show that the frame was drawn in the wrong place. Look for the one thing in it that the map can't say yet.
3. Tell the user what changed in the picture, in a paragraph, before any list. Then propose the changes to nodes, links, Cores and questions. If the frame is wrong, propose a new one, since patching around it makes the map harder to learn from.
4. Ask which changes the user approves and wait before editing the map or overview.
5. Apply what the user approves, and rewrite the overview so it reads as if written today. Keep ids and progress for unchanged ideas. For a materially different claim, propose a fresh id and keep the old attempts as history.

For a removed source, propose replacement citations. Finish with `learn.py graph` and `learn.py check`.
