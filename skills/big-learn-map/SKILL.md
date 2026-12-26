---
name: big-learn-map
description: Set up a learning workspace, read its sources, and build or update a map of the core ideas and how they connect.
disable-model-invocation: true
argument-hint: "[folder or question, or new material to add]"
---

# Learning map

Build the understanding that `/big-learn` teaches from. The user can read any one source alone. What they lack is the frame that makes the sources one subject, so most of the work here is thinking across them.

Read the workspace format in `../big-learn/references/workspace.md`. It belongs to the `big-learn` skill, which must be installed. So does `../big-learn/scripts/learn.py`.

This work needs the strongest model the user has. If you know you are a smaller one, say so once and carry on. Read and think in this session. A summary from a subagent loses the details that connect sources.

If the workspace has a map, go to [Update](#update).

## 1. Set up

Look at the folder first. Then send one message that proposes an answer to each of these, for the user to correct:

- **Mission.** What they want to understand or be able to do, as a question if they have one.
- **Style.** `explore` or `course`.
- **Background.** What they already know well.
- **Sources.** A short list to read now, reference works to look things up in, and what to leave out. Fewer is better to start with: material can join later.
- **Workspace.** `learn/` in this folder by default. If the folder is a git repository, say whether these files would be tracked.

Skip what `MISSION.md` and `include.txt` already answer. If both are complete, go on. Write the agreed answers to those two files.

## 2. Read

Run `scripts/extract.py ROOT WORKSPACE`. It reports each file's size and marks files over 40,000 words as `REFERENCE`.

Read the listed sources whole, starting with the ones that define terms for the others. For a course, that is course order. For a reference work or source code, read its contents page or outline, then only the parts another source leans on. When two files are versions of one work, read the newer and note what changed.

After each file, write its section in the sources file before you open the next, so an interrupted run loses nothing. For a lecture, say what each page range claims or does. For a tutorial, list each problem and the idea it tests. For a paper, post or design document, record the argument:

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

Do this before you write any node. Work out:

- **The tension.** Which facts about the world make this hard? Often two things that everyone wants and can't have together.
- **The choices.** The few decisions that any solution must make. Each source is a set of answers to them.
- **The threads.** Ideas that keep returning under different names, including ones the user knows from their background.
- **The gaps.** Where sources conflict, or where all of them assume something nobody shows.

Then test the frame. Take two sources and predict their main design decisions, or a lecture's main theorem, from the frame alone. Go back to the text and compare. A decision that surprises you means the frame is missing something, so fix it and try another source. Stop when the frame explains every source you read whole, or you can say which part it doesn't explain.

Write the result as `overview.md`, one page of connected prose that the user could read first and explain to a friend. Start from the problem, in plain words. Bring in each term when the story needs it. Leave the details to the nodes.

## 4. Draft the map

Choose 10 to 20 nodes for a full subject, 5 to 10 for one question. Prefer ideas that explain or decide things: a constraint, a mechanism, a trade-off, a result. Particular systems, special cases and named results go in Details, as answers to a node's idea.

Title each node with the name the field or course uses, or a short claim if it has none. Write each Core as the idea itself, a sentence someone could use to work out the details. "Two words are equivalent when no suffix tells them apart, and the classes are the states" is a core. "Covers the Myhill-Nerode theorem" is a label.

Link by what an idea depends on. Lecture order and publication order are hints. Give `Same idea as` real thought, since these links are what the user is missing. Start every node as `untested`, and put the gaps you found in the questions file.

Check each Core and Detail against its cited places. Then run `learn.py graph WORKSPACE` and `learn.py check WORKSPACE`, and fix what it reports.

## 5. Agree

Give the user the overview, the graph, one line per node, and the parts of the frame you are least sure of. Ask what is missing, too big or wrongly linked, and which part they are most curious about. Revise until they approve. Teaching starts with `/big-learn`.

## Update

Use this for new material, a changed source, or a user who sees the subject differently now.

1. Put new files in `inbox/`, or add them to `include.txt`. Save a web page the user links to there too. Run `extract.py` and read what is new or changed, as in Read.
2. Before you touch the map, ask of the new source what it does to the frame. It may support a claim, narrow it, contradict it, answer an open question, or show that the frame was drawn in the wrong place. A source that fits perfectly was probably read too fast, so look for the one thing in it that the map can't say yet.
3. Tell the user what changed in the picture, in a paragraph, before any list. Then propose the difference: nodes to add, split, merge or remove, links and Cores to change, questions opened or closed. If the frame is wrong, propose a new one. Patching around it makes the map harder to learn from.
4. Apply what the user approves, and rewrite the overview so it reads as if written today. Keep each surviving node's id and Status, so its attempts still match. If a Core changed in a way that affects what the user learned, tell them and offer to go over it.

For a removed source, propose replacement citations. Finish with `learn.py graph` and `learn.py check`.
