---
name: big-learn-revise
description: Write a short revision guide and problem set from the mistakes logged on a learning map.
disable-model-invocation: true
argument-hint: "[topic or exam, or blank for everything]"
---

# Revise

Use absolute paths. Set WS to the subject folder's `learn/` and TOOL to [learn.py](../big-learn/scripts/learn.py). Before answering, run `python3 "$TOOL" session "$WS" --summary "actual topic"` once per conversation. Add `--aigen` if required locally. Reuse the printed id for [updates](../big-learn/references/workspace.md#session-procedure). Experiments require [explicit approval](../big-learn/references/experiment.md) before coding, delegation or execution.

Write a guide for this user's gaps. It covers what they got wrong and leaves out what they know.

Read `../big-learn/references/workspace.md`, the workspace format. Run `python3 "$TOOL" progress "$WS"`.

## 1. Find the pattern

Without a map, use the session record to offer a diagnostic, save the results there and stop. With a map, run `learn.py gaps WORKSPACE`, then read every attempt that wasn't unaided. Look past the topics to what the misses share: a failure type, a question style, or one shaky node under several others. State the pattern in a sentence, with the attempts that show it and any that don't fit.

Entries marked `explained` are not attempts. They are a likely gap when no later attempt on the node went well.

With fewer than five attempts in scope, say there isn't enough to go on. Offer a diagnostic of five problems on different nodes and styles, asked one at a time and logged with `learn.py log`. Then continue.

## 2. Write the problems

Write 5 to 8 problems that aim at the pattern. Use tutorial problems the user hasn't tried, then variations, then your own, marked as yours.

- In the `explore` flavour, ask for judgement: predict a result, choose a design under a constraint, explain why two sources disagree, or attack a claim.
- Mix topics without labels. Give only the inputs, constraints and goal in every problem. Keep method names, source citations, theorem statements, intermediate constructions and proof steps in the answers.
- For `wrong-tool` misses, use the same question across different inputs that need different methods. Ask for the final decision and a justification. Vary the input, keeping the question fixed.

Work out every answer and check it against the sources. Then read the problem sheet alone. Can the learner identify the method from the question with the input covered up? If so, move that question to the worked answer as a step and ask for the final decision instead. A theorem written out without its name still gives the method away.

If the user asks for a final assessment, cover every node in scope instead, mixed, plus one problem that needs several of them. Ask them one at a time with no hints, log each, and report what is still weak.

Save them as `guides/<date>-<topic>-problems.md`, and the worked answers as `guides/<date>-<topic>-answers.md`. Each answer gives the cue, the method and why the tempting method fails.

## 3. Write the guide

Open the cited pages before you write from them, and use the `professor` style in `../big-learn/references/styles.md`. Save `guides/<date>-<topic>.md`, two pages at most:

1. **The pattern**, with its evidence.
2. **Where it sits.** A Mermaid graph of the weak nodes and their direct neighbours, and a paragraph on how they connect.
3. **Each gap.** What they did, the principle that fixes it, and the cue to look for next time, with pages cited. Group gaps with one cause. When the gap is choosing a method, say when each candidate applies.
4. **Still open.** In the `explore` flavour, the unsettled questions that touch these gaps, so the user doesn't mistake them for things they failed to learn.
5. **Skip these.** Nodes with evidence for all required tests, in one line.

## 4. Practise

Tell the user the pattern, and ask them to do the problems before reading the guide. Give the first one in chat. Mark each answer as it comes and log it with `learn.py log`. If they want to work offline, give them the paths and ask for their answers next time.
