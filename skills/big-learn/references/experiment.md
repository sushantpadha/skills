# Experiment

Ask what the learner predicts and why. Agree on a comparison, a measurement and what would distinguish the hypotheses. State the files, compute, data and cost involved. Before asking for approval, update the session with their prediction and mark the experiment pending. Ask only for approval of that experiment and wait. A prediction or a request to learn about a topic grants no approval. Before approval, keep to discussion only. Ask again if scope or cost changes.

After approval, prefer the cheapest capable available subagent across providers for implementation. Check available models and prices where possible. Give it the approved scope, a small reproducible interface, a correctness check and a stopping condition. Request readable code with minimal dependencies, fixed inputs or seeds and a command to reproduce the result. Keep work under `learn/experiments/<slug>/`. If delegation is unavailable, implement within the approved scope yourself.

Review the code and controls before running it. Keep the prediction visible. Show the measurement before interpreting it. Ask "What else could explain this?" Record the prediction, observation and revised claim with the artifact path in the session. Credit the learner's reasoning separately from the agent's implementation. A follow-up experiment needs its own approval.
