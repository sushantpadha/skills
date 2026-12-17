# Evaluation section rules

An evaluation section follows this order:

- E.1 **Evaluation questions.** List the questions the experiments answer, numbered.
- E.2 **Setup.** Describe the data, hardware, baselines, metrics and repetitions briefly. Include what a reader needs to trust and reproduce the numbers. Define each metric here (G.17).
- E.3 **Results.** Write one block per question. Open each block with the observation, which is what the data shows, and anchor it with one to three numbers. For a graph, describe the trend in words first, then give the anchor numbers, such as the start, the end or a turning point.
- E.4 **Cause.** Write a cause only when the author gave one, together with the author's evidence for it. When none was given, write the observation and put a TODO marker (G.7) where the cause would go: `[TODO: cause of result N]`.
- E.5 **Limitations.** Required when any result has a caveat (G.3). Say where the setup limits what the results show.

The section also follows these rules:

- E.6 Each result answers a listed question, and each question gets a result or a TODO marker.
- E.7 Report negative results and approaches that failed, with the same care as the ones that worked.
- E.8 Show concrete examples next to the numbers: dataset samples, model outputs and failure cases.
