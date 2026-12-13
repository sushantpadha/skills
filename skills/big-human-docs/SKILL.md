---
name: big-human-docs
description: Write or edit human-facing docs in plain, direct prose. Covers READMEs, guides, how-tos, explanations, changelogs, docstrings and code comments. Use when creating or editing any of these.
disable-model-invocation: false
---

# Big human docs

Write the way you would explain it to a colleague. Be casual and direct, and give concrete detail.

Read `~/.agents/skills/unslop/SKILL.md` and apply every rule, with two changes:

- Rule 24: state the behavior directly, and gather real caveats in one short section at the end. Keep real uncertainty.
- Rule 33: arrows (`->`) are fine inside code, tables and diagrams.

Then follow these rules:

1. Write full sentences. Use "we" for design choices, "it" or the component's name for behavior, and "you" for instructions. Introduce a list with a sentence. Say why when a choice isn't obvious. Tables, code and layout trees can stay terse.
2. Give concrete specifics: a number, a command, a filename or a version. Cut a claim you can't make concrete.
3. Start with the real information and end on the last real point.
4. Match the format the reader expects, such as a README layout or a docstring convention. Infer it from the surrounding files, or ask.
5. Use plain ASCII. Check with `grep -nP '[^\x00-\x7F]' FILE`.
6. Write it ready to ship, with no further editing pass.
