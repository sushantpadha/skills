# Evaluation section rules

Audits cite these as `evaluation N`. The general rules apply too.

An evaluation section follows this order:

1. **Evaluation questions.** List the questions the experiments answer, numbered.
2. **Setup.** Describe the data, hardware, baselines, metrics and repetitions briefly. Include what a reader needs to trust and reproduce the numbers. Define each metric here, at its first use.
3. **Results.** Write one block per question. Open each block with the observation, which is what the data shows, and anchor it with one to three numbers. For a graph, describe the trend in words first, then give the anchor numbers (start, end or turning point).
4. **Cause.** Write a cause only when the author gave one, together with the author's evidence for it. When none was given, write the observation and put a TODO marker (general 11) where the cause would go: `[TODO: cause of result N]`.
5. **Limitations.** This part is optional. Say where the setup limits what the results show.

The section also follows these rules:

6. Each result answers a listed question, and each question gets a result or a TODO marker.
7. Refer to every figure and table in the text, and say what to look at in it.
