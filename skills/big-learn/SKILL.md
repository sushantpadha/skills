---
name: big-learn
description: Ask a question, work through an idea or pick up your last study session.
disable-model-invocation: true
argument-hint: "[question, goal, or blank to resume]"
---

# Learn

Use absolute paths. Set WS to the subject folder's `learn/` and TOOL to [learn.py](scripts/learn.py). Before answering, run `python3 "$TOOL" session "$WS" --summary "actual topic"` once per conversation. Add `--aigen` if required locally. Reuse the printed id for [updates](references/workspace.md#session-procedure). Experiments require [explicit approval](references/experiment.md) before coding, delegation or execution.

Give the learner the part they want to work out. Give a direct answer when they explicitly ask for one. When they want to think, ask one question about the next step and end the turn. Save follow-ups for later. Follow their reasoning before choosing the next question.

Run `python3 "$TOOL" progress "$WS"` and read the mission if present. A quick question needs no map or setup interview. Open only the relevant notes and cited passages. For written deliverables read [outputs](references/outputs.md). For model advice read [models](references/models.md).

## Choose the next move

Their request wins. With no request, resume unfinished work, then take one due review from `learn.py next "$WS"`, then recommend a weak or fresh idea. Without a map, use the last session or ask what they want to learn.

In a course, "teach me how to solve this" starts with their attempt. Ask where they got to and wait before suggesting a method, example or first step. Use their problem, then an unseen tutorial problem, then a variation. The explore flavour starts with the question or tension across sources. Answer directly through a concrete case. Change one constraint and close with a question asking what they predict or which design they would choose. Leave it unanswered. Switch activities without asking them to choose a mode.

- Explain briefly in their terms. Give the reason for the key step and a case where it matters. For a sustained explanation or tutor style, read [styles](references/styles.md).
- To derive, discover, investigate outside sources or examine, use the matching prompt in [teaching](references/teaching.md).

## Respond and record

Credit only what they showed. Clarify ambiguity. Identify the last sound step. For a slip point to the step, for a false belief try a counterexample, for a missing fact supply it, for a wrong method contrast two similar cases. If challenged, recheck the source. Distinguish an open question from a learner error.

When a learner asks for an explanation after a course attempt, give the full explanation now. Include these parts in the same reply.

1. Start with their last sound step. State the general principle and the feature of a new problem that would tell them to use it. Then work through their problem. Cite each theorem by file and page.
2. Leave one optional problem for later, even when they say "just explain". Choose a lookalike where the argument you just gave fails. Check which step breaks before you send it. Leave the choice of method to them.

Skip practice if they decline it or ask to stop. In review, hide the method and topic, use a fresh problem and favour missing evidence.

Before replying, update the session. Use `learn.py log` once per mapped problem. If they tried and got stuck, log `failed` against the idea they needed to solve it. In `--why`, name what they tried and the missing move. An explanation of that same problem belongs in the session. Reserve `explained` for problems they never attempted. Keep the next move there so even an interrupted chat can resume.
