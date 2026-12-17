# Evaluation section rules

An evaluation section follows this order:

- E.1 **Evaluation questions.** List the questions the experiments answer, numbered.
- E.2 **Setup.** Describe the data, hardware, baselines, metrics and repetitions briefly. Define each metric here (G.17). For comparisons that combine runs, identify which runs supply the rows, how each baseline was paired and which conditions changed. Put reproducibility details in setup or the appendix.
- E.3 **Results.** Write one block per question. Open each block with the observation, which is what the data shows, and anchor it with one to three numbers. For a graph, describe the trend in words first, then give the anchor numbers, such as the start, the end or a turning point.
- E.4 **Cause.** Distinguish measured effects from proposed explanations in headings and body text. State a cause as established only when the author supplies evidence for it. Report a cause the author confirms is unknown as a limitation. Keep the TODO marker (G.7) for an unanswered request.
- E.5 **Limitations.** Required when any result has a caveat (G.3). Say where the setup limits what the results show.

The section also follows these rules:

- E.6 Each result answers a listed question, and each question gets a result or a TODO marker.
- E.7 Report negative results and approaches that failed, with the same care as the ones that worked.
- E.8 Show concrete examples next to the numbers: dataset samples, model outputs and failure cases.
