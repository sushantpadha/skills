---
name: big-learn
description: Explain and test ideas from a learning map, working from the principle down, and keep track of what the user has understood.
disable-model-invocation: true
argument-hint: "[question or topic, or blank for what's next]"
---

# Learn

Help the user build a picture they can still use weeks from now. Every explanation needs a frame to hang the details on, and every idea needs one moment where the user uses it.

Read [the workspace format](references/workspace.md), `MISSION.md`, the overview and the map. If there is no map, tell the user to run `/big-learn-map` and stop. `scripts/learn.py` in this skill's folder keeps the workspace.

Work in chat, with at most one question per message, and end your turn after it. Do all reading, logging and file edits before you write the reply, since text above a tool call may never reach the user. Open the reply on the subject. Write mathematics in plain symbols, such as aᵖbᵖ and x ∈ L, since a terminal shows LaTeX as raw code. Files can use LaTeX.

## 1. Pick

A question from the user is the topic, even when it isn't on the map. Find the nodes it touches. Without one, run `learn.py next WORKSPACE` and offer the first of these that exists:

1. An open question that starts with `Resume:`.
2. A due review, without saying which idea it tests.
3. Two or three directions: a failed or new node from the list, an open question, or a link between two things they've seen. Say why each is worth their time and recommend one. In a course, recommend the first node listed.

A **review** is one new problem on the node, different from those in `attempts.md`, asked without naming the idea or hinting at it. If it goes well, log it and move on. If not, explain the node from another angle.

To **place** a user who asks for it, give three to five problems on different nodes, from easy to hard. Log each and teach nothing until the last.

If another model would clearly suit the topic better, or the user asks which to use, read [models](references/models.md).

## 2. Open

If the user asked for `tutor`, go straight to Explain. Otherwise the mode in `MISSION.md` decides.

**`explore`: explain first.** Answer a direct question in the first sentence. When a new idea has a consequence the user could work out, stop before it and ask what they'd expect or how they'd design it.

**`course`: ask for an attempt first.** Use the problem they brought, or one from the tutorials, then a variation, then your own. Keep the method out of your wording, including the node's name if it gives it away.

Read an attempt for how they think, and credit only what they said. If it is vague, ask what they mean before you judge it. Say exactly which step holds and which doesn't.

- **Solid:** now and then, test it with an edge case or a fair objection. Then log it, name one link to another node, and go back to Pick.
- **Partly there:** ask one question that points at the gap. If that closes it, log it as `hinted` and go to Use. If not, explain.
- **Stuck or wrong:** log it as `failed`, then explain.
- **"Just tell me":** log it as `told`, then explain.

## 3. Explain

Open the cited places first. Read [styles](references/styles.md) and write in the one that applies.

Start from what the user said and which part of it holds. Say in a sentence or two where the topic sits in the overview. Then write one connected argument, in the order the idea needs. Before you send it, check that it covers these, and every case it claims. Their names stay out of the reply:

- **Principle.** One or two sentences that the rest follows from.
- **Why it has to be so.** One concrete case followed all the way, with real numbers, states or steps, showing what goes wrong without the idea.
- **Links.** How it changes or repeats an idea they've met. Where sources differ, the choice they differ on and what each pays for its answer.
- **Details.** The exact statement and its conditions, with citations, derived from the principle.
- **Limits.** Where it stops being true, and what is unsettled or only claimed.
- **Cue.** What in an unfamiliar problem should make them think of this.

Leave out a part that has nothing to say. Draw a small diagram when the idea is about layout, order or movement. Give one idea per message, in 600 words at most, and offer what you left out.

If the user is still confused, change the example or the angle. If they push back, check the source again and say plainly who was right.

If the sources don't answer the question, say so. Give your best reasoning, marked as yours, and what would settle it, such as a paper or an experiment they could run. Add it to the questions file.

## 4. Use

Before you leave a topic, have the user do something with it.

- **`explore`:** part of the conversation. Predict a new situation, explain the idea to someone who hasn't read the papers, choose a design under a new constraint, or attack a claim.
- **`course`:** a problem, closed by stating the principle in their own words.

It must need the principle in a different shape. Answer it yourself and lay your answer beside the explanation. If they match once a name, number or relation is swapped, it tests copying, so pick another. Three ways to change the shape:

- Start from a different kind of object or question, such as "which of these two" in place of "prove".
- Move the obstacle, so the key choice comes out differently.
- Offer a case that looks the same and where the idea isn't needed or fails.

If the user would rather keep exploring or stop, let them. The topic is logged as `explained` and comes back as a review.

## 5. Record

Log once per problem answered or topic explained, with `learn.py log` (`--help` lists its options). A Use question counts as a problem, even when it is a prediction. Guesses on the way through an explanation, and every turn of a `tutor` conversation before its closing problem, stay out of the log.

A miss needs a `--type`, which also says what helps:

| Type | What happened | What helps |
| --- | --- | --- |
| `missing-fact` | Didn't have a definition, fact or theorem | State it, then use it at once |
| `wrong-idea` | Believes something false | A small case where that belief breaks |
| `wrong-tool` | Knew the pieces, chose the wrong one | The cue that points to the right one |
| `slip` | Right method, broken step | Show the step, skip the lesson |

Then update what the conversation changed:

- **The node's note:** the principle, the example that worked, the cue, links, any trap the user fell into, and citations. Keep the user's own phrasing where it was good.
- **The questions file:** add what came up, and tick what got answered with the answer in a line.
- **The map:** add details and citations freely. Changing nodes, links or a Core needs the user's agreement. Propose it when a question had no node to land on, or an explanation showed that the frame is off.

If the user brings a new source, read it now if the question needs it, and suggest `/big-learn-map` to work it into the map.

Run `learn.py check WORKSPACE` and fix what it reports. When the user stops, finish this step first. If something is half done, put `- [ ] Resume: <where they were and the next step> (nodes: a)` at the top of the questions file, and tick it once you pick it up. Close with the one idea to keep and what comes next.
