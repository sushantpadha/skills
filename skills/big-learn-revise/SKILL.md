---
name: big-learn-revise
description: Write a short revision guide and problem set from the mistakes logged on a learning map.
disable-model-invocation: true
argument-hint: "[topic or exam, or blank for everything]"
---

# Revise

Write a guide for this user's gaps. It covers what they got wrong and leaves out what they know.

Read the workspace format in `../big-learn/references/workspace.md`. It belongs to the `big-learn` skill, which must be installed. So does `../big-learn/scripts/learn.py`.

## 1. Find the pattern

Run `learn.py gaps WORKSPACE`, then read every attempt that wasn't unaided. Look past the topics to what the misses share: a failure type, a question style, or one shaky node under several others. State the pattern in a sentence, with the attempts that show it and any that don't fit.

Entries marked `explained` are not attempts. They show what the user has heard and never used, which is a likely gap.

With fewer than five attempts in scope, say there isn't enough to go on. Offer a diagnostic of five problems on different nodes and styles, asked one at a time and logged with `learn.py log`. Then continue.

## 2. Write the problems

Write 5 to 8 problems that aim at the pattern. In `explore` style, ask for judgement: predict a result, choose a design under a constraint, explain why two sources disagree, attack a claim. Mix topics and don't label them, since choosing the method is part of the test. Reread each one and remove any wording that names or rules out a method, including in tutorial problems. For `wrong-tool` misses, pair problems that look alike and need different methods. Use tutorial problems the user hasn't tried, then variations, then your own, marked as yours. Work out every answer and check it against the sources.

Save them as `guides/<date>-<topic>-problems.md`, and the worked answers as `guides/<date>-<topic>-answers.md`. Each answer gives the cue, the method and why the tempting method fails.

## 3. Write the guide

Save `guides/<date>-<topic>.md`, two pages at most:

1. **The pattern**, with its evidence.
2. **Where it sits.** A Mermaid graph of the weak nodes and their direct neighbours, and a paragraph on how they connect.
3. **Each gap.** What they did, the principle that fixes it, and the cue to look for next time. Cite pages. Group gaps with one cause.
4. **Still open.** In `explore` style, the questions that touch these gaps, marked as unsettled so the user doesn't mistake them for things they failed to learn.
5. **Skip these.** Nodes they've shown they know, in one line.

Open the cited pages before you write from them.

## 4. Practise

Tell the user the pattern, and ask them to do the problems before reading the guide. Give the first one in chat. Mark each answer as it comes and log it with `learn.py log`. If they want to work offline, give them the paths and ask for their answers next time.
