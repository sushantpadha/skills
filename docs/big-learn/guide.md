---
title: "The big-learn skills"
subtitle: "Turn scattered sources into a map of ideas, then learn it and keep it"
date: 2026-12-27
---

# What they are for

An explanation can be easy to follow and still be gone a week later, and a pile of papers, slides and notes gives you no shared picture of the subject. These three skills handle both. You **map** the sources into one frame and a set of core ideas, **learn** those ideas by explanation and by using them, come back on later days to **review**, and **revise** what you got wrong. Figure 1 shows the parts. The `learn/` folder sits beside your sources.

![The three skills pass everything through `learn/`, so none depends on an earlier chat.](loop.svg)

# How to use it

## Install

The skills need Claude Code and Python 3, plus `poppler-utils` to read PDFs, `pandoc` and `graphviz` for reports, and optionally [`omafind`](https://github.com/CanadaApollo6/omafind) with its vision model to search scanned pages. Install them with the skills they read. `-a codex` puts `unslop` where `big-human-docs` looks for it:

```
npx skills add sushantpadha/skills -g -a claude-code -s big-learn-map \
  big-learn big-learn-revise big-human-docs big-report-writing
npx skills add cursor/plugins -g -a codex -s unslop
```

## Run the loop

Start Claude Code in the folder that holds your sources. The skills run only when you type their names.

1. **Map.** Type `/big-learn-map`, optionally followed by a folder or your question. It proposes a mission, a mode (`explore` or `course`), your background, a short source list and the workspace location in one message, and you correct it. It then reads the sources and returns a one-page overview, a graph of the nodes (one idea each), a line per node and the parts it is least sure of. Say what is missing or wrong until you approve.
2. **Learn.** Type `/big-learn` with a question, or alone. Alone, it offers a session you left half done, then a due review, then two or three directions with a recommendation, including ideas you failed before. You get at most one question per message. Figure 2 shows a session.
3. **Review on a later day.** Type `/big-learn` again. A due review is one new problem that doesn't name the idea it tests. A good answer is logged and rescheduled. A miss gets the idea explained from another angle.
4. **Add material.** Drop files in `learn/inbox/` and type `/big-learn-map`. It tells you in a paragraph what the material changes in the picture, then proposes edits to the map for you to approve. Node ids and your progress survive.
5. **Revise.** Type `/big-learn-revise`, optionally with a topic or exam. It states the pattern in your misses and asks you the first of 5 to 8 problems. It saves the problems, answers and a guide of at most two pages in `learn/guides/`. Try the problems before you read the guide.

![One `/big-learn` session. The mode only changes how it opens. A solid first attempt skips straight to the record, and a due review is a single problem outside this flow.](session.svg)

# Use cases

| Situation | What to type | What you get |
|:-----------|:-------------------|:--------------------------|
| Exploring papers, docs, code | `/big-learn-map <your question>`, choose `explore` | A frame across the sources, with disagreements and gaps listed as open questions |
| Taking a course | `/big-learn-map`, choose `course` | Nodes from the syllabus, then problems that you attempt first |
| A new paper arrives | Put it in `learn/inbox/`, then `/big-learn-map` | What it supports, contradicts or reframes |
| You want to be walked there | `/big-learn <topic>, tutor style` | A conversation that motivates each step, ending in a problem |
| You know some of it already | `/big-learn place me` | Three to five problems, easy to hard, with no teaching until the last |
| You need a document | `/big-learn write a report on <topic>` | `learn/reports/<topic>.html` with figures and citations |
| An exam | `/big-learn-revise <exam>, final assessment` | Every node in scope, mixed, no hints, and what is still weak |
| A scanned book or handwritten slides | List it in `include.txt` or put it in `inbox/`, then run as usual | Short scans are read as images. Long ones get a page index to search |

# Features worth knowing

## Modes are not styles

A **mode** is a property of the workspace, set in `MISSION.md`, and decides who goes first. A **style** is how explanations are written. What you ask for in the moment beats the mode.

| | Choices | Effect |
|:-----------|:------------------------------|:---------------------------|
| Mode | `explore` for scattered or changing material | It explains first, then has you use the idea |
| | `course` for a settled syllabus with problems | You attempt first |
| Style | `professor`, the default | Connected textbook prose, result and reasons |
| | `tutor`, only when you ask, for that topic | Starts from the problem, lets you guess, follows wrong guesses until they break |

## Statuses and review dates

A node starts `untested` and becomes `seen` once explained. An unaided answer makes it `passed`, and another on a later day makes it `mastered`. A hinted, failed or told answer makes it `failed`, even if it was mastered. Hearing an idea explained, or solving it once, brings a review in 2 days. Successes on later days stretch that to 7, 21 and then 60, and a miss brings it back to 2. Guesses during an explanation aren't logged.

## Outputs, citations and your files

Ask for notes, a summary, reference notes, a report or an interactive walkthrough, each saved under `learn/`. Claims that carry weight cite a page, a section heading or a line range. Anything from the model's own knowledge is marked "not from your sources", and its own reasoning "my inference". Your notes are read as evidence of what you think and are edited only if you ask. AI-written files are treated as leads, so their claims are traced to a primary source before being taught.

## Models

The skills suggest a switch once per topic: Claude Opus for maps, analogies and visual explainers, GPT Astra for formal proofs and counterexamples, and Claude Sonnet for quick questions. Open the same folder with the other model and run the same skill. When you stop midway, a `Resume:` line in the questions file marks the next step.

# Why it is built this way

**The map comes first** because each source can be read alone, and what is missing is the frame that makes them one subject. It also gives every later answer a node to be recorded against.

**The frame is tested by prediction** because a summary can sound right while explaining nothing. From the frame alone, the agent predicts the main design decisions of two sources, or a lecture's main theorem, and any surprise shows what the frame lacks.

**Practice changes the problem's shape** because an exercise that matches the explanation with the names swapped tests copying.

**Three skills share one plain-Markdown folder** because mapping, learning and revising happen on different days, often on different models. The files carry the state, you can read and edit them, and a script (`learn.py`) keeps statuses and dates so the model doesn't have to.

**There is no setup skill** since the map always comes first and can ask the setup questions itself.

**Only scans are embedded** because text can be searched and cited by page directly. A scan has none, so its pages are indexed as images, at about a second a page on a laptop CPU.

# Limits

- **Retention is untested.** Nobody has checked whether you remember more after weeks. Interactive walkthroughs are untested too.
- **Evaluation is thin.** The latest runs, one each on Sonnet over an automata course, passed every check: map 10/10, teaching 15/15, revision 13/13, report 14/14. Scripts and a Sonnet grader did the checking. The GPU-papers case hasn't been re-run since the latest changes.
- **Big maps cost real money.** On an earlier version, an Opus run on the GPU papers (a map, two questions and a new paper) took about 9 minutes and cost about $12 at API prices.
- **No reminders.** Reviews appear only when you run `/big-learn`.
- **Page search can miss.** It always returns five pages, relevant or not. In one test on 26 textbook pages, the right one was among them for all 11 queries and first for 8.
- **Text extraction loses layout.** Superscripts flatten and diagrams drop out, so check formulas against the page itself.
- **The record rests on the model's judgement** of your answers, so say so when you think it graded you wrongly.
