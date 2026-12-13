# General report rules

These apply to every section in every mode. Audits cite them as `general N`.

1. Keep the author's content. Every fact, number, name and term the author wrote stays. Every claim traces back to the author's notes or data.
2. Match each claim to its evidence and to the setup that produced it: "on the three datasets we tested, A was faster than B". Use "significant" only with a significance test behind it.
3. Put one idea in each sentence, with at most two clauses and about 25 words. Split a sentence that carries several numbers, causes or comparisons.
4. Write in the active voice with "we". Explain what we did and what we found, politely, the way you would to a colleague.
5. Use plain verbs such as use, show, find, cut and rise. Give the number in place of an adverb or adjective.
6. Call each metric, quantity and component by one name everywhere. Use the name from the figures, tables, code and the project doc's metric list.
7. Define every non-trivial term at its first use, in the introduction, background or setup. Describe the idea in words first, then give its name once, and keep that one name for the concept. The project doc's term list gives the accepted definition and section for each term. For a non-standard term missing from the list, ask the author for its definition and where it goes, and note the answer for `/big-report-retro`.
8. Make every "it", "this" and "they" point at one obvious noun. Keep "only" and "not" next to the word they change.
9. State each main result plainly. Put its caveats once, in the limitations part of its section.
10. Use only the report's sources: the data the project doc includes, the figures, and what the author gives you. Never cite or mention anything the project doc excludes. Side experiments and exploration seen in the conversation or repo stay out unless the author asks for them.
11. Mark every gap with the TODO marker in the project doc and leave it unfilled. Without one, use the default:
    - Markdown: `<span style="color:red">**[TODO: one-line description]**</span>`
    - LaTeX: `\textcolor{red}{\textbf{[TODO: one-line description]}}` (needs `xcolor`)
12. Finish with an unslop pass. Read `~/.agents/skills/unslop/SKILL.md` and apply every rule. Arrows (`->`) are fine inside code, tables and diagrams.
13. Never edit a file that a generator script writes. Change the script and rerun it.
