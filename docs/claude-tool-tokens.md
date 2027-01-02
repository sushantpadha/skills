# Claude Code tool token usage

Bash, Read, and search produced 94% of the sampled tool text. The sample informed the [shell rules at the time](https://github.com/sushantpadha/skills/blob/df0aca468db8e2281668b28a3c28fb660d5fc142/agent-docs/AGENTS.md#shell-io).

| Rank in issue #3 | Source | Results | Estimated tokens | Reduction modeled | Estimated savings |
| --- | --- | ---: | ---: | --- | ---: |
| 1 | Bash output | 619 | 322,709 | 4,000 characters per result | 110,382 |
| 2 | Read | 99 | 130,221 | 100 lines per read without a limit | 53,592 |
| 3 | Grep and shell search | 48 | 21,387 | 40 lines per result | 6,055 |
| 4 | Subagent results | 28 | 6,906 | Existing 300-word report limit | 0 |

Other tools produced 22,550 estimated tokens. Artifact accounted for 10,038 and Edit for 8,083.

I sampled the 20 most recently modified top-level Claude Code transcripts with tool calls. They covered four projects and were last modified on Dec 17, 2026 UTC. I counted the text in the first result per call ID and in matched subagent completion notices. Search includes native Grep and Bash commands starting with `rg`, `grep`, `egrep`, or `fgrep`, with or without RTK. Compound commands that start with another command count as Bash.

I estimated one token per four characters of returned text. The model caps successful results at the sizes above, with 100 lines as a proxy for a targeted read. It estimates 170,000 fewer tokens before follow-up calls. The sample excludes tool arguments, images, worker context, and billed usage.
