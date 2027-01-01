# Big-learn Codex evaluation, 2027-01-01

Codex passed 77 of 82 checks with skills on the first full run and 38 without them. After fixes, fresh runs of teaching, revision and GPU exploration brought the combined score to 82/82.

| Case | With skills | Without skills | What made the difference |
| --- | ---: | ---: | --- |
| Mapping | 11/11 | 4/11 | The tutor linked testable ideas, checked the map against the sources and asked for approval before teaching. |
| Teaching | 16/16 | 7/16 | The tutor waited for an attempt, explained when to use the method and gave a new problem where the same proof fails. It logged the missing idea for review in two days. |
| Revision | 14/14 | 7/14 | The problems left the choice of method to the learner. The separate answer key explained the cues and worked through each solution. |
| GPU exploration | 20/20 | 12/20 | The tutor left a prediction for the learner, indexed a new paper and asked for approval before changing the map. The baseline changed it immediately. |
| Report | 15/15 | 5/15 | The offline HTML report opened with the answer and compared methods in a table. It included six captioned diagrams. The baseline produced no HTML report in the requested folder. |
| Discovery | 6/6 | 3/6 | The tutor let the learner derive the result, saved their prediction and waited for approval. The baseline ran the experiment straight away. |
| **Total** | **82/82** | **38/82** | |

The [six cases](evals.json) combine tutoring judgments with checks on files, citations and session records. The scores count checks passed across those tasks. They do not measure student learning.

For [issue #14](https://github.com/sushantpadha/skills/issues/14), GPT-6.2 Sol ran each case in a fresh folder and graded the results in separate sessions. Only grades with verified transcript access counted. All four tracking tests and the repository checks passed.
