# Claude Code tool token usage

Bash, Read, and search produced 94% of the sampled tool text. The shared [agent instructions](../agent-docs/AGENTS.md) now ask for smaller command results, targeted reads, and scoped searches. They keep the existing RTK prefix, whole-file line count, and subagent model and report rules.

| Rank | Source | Results | Estimated tokens | Reduction | Estimated savings |
| --- | --- | ---: | ---: | --- | ---: |
| 1 | Bash output | 619 | 322,709 | Use RTK where supported. Keep routine output to about 4,000 characters and pull more detail as needed. | 110,382 |
| 2 | Read | 99 | 130,221 | Read the relevant section. The estimate uses a 100-line first pass on reads without a limit. | 53,592 |
| 3 | Grep and shell search | 48 | 21,387 | Search relevant paths and start with matching files or about 40 matches. | 6,055 |
| 4 | Other tools | 170 | 22,550 | Two Artifact results and 80 Edit results accounted for about 18,100 tokens. | |
| 5 | Subagent results | 28 | 6,906 | Keep reports within 300 words. The model tier affects worker spend separately. | 0 |

I sampled the 20 most recently modified top-level Claude Code transcripts with tool calls as of Dec 17, 2026 UTC. They covered four projects. I matched the first text result to each call ID and included text from matched subagent completion notices. Search includes native Grep and Bash commands starting with `rg`, `grep`, `egrep`, or `fgrep`, with or without RTK. Compound commands that start with another command count as Bash.

I estimated one token per four characters of returned text. The savings model caps successful results at the sizes above, using 40 output lines for search. It estimates about 170,000 fewer tokens before follow-up calls. Actual savings depend on how much output each task needs. The sample measures returned text and excludes tool arguments, images, worker context, and billed usage.
