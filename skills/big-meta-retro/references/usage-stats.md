# Usage stats

Follow this file only when I asked for the usage chart in the Claude Code review.

1. **Chart.** Run `python3 <this skill's dir>/scripts/usage_stats.py <window start as YYYY-MM-DD> "<report directory>"`. Set `CLAUDE_CONFIG_DIR` to the resolved Claude Code config directory. It writes `usage.csv` and `usage.png`, and prints totals per model and the top tools. It counts each API message's tokens once. Input tokens include cache writes. Cache reads have their own column.

2. **Report section.** Add a Usage section to the report with these items:
   - `usage.png`, embedded
   - totals per model, the busiest day and the top tools
   - each model's share of output tokens, compared with the Delegation rules in `$claude_dir/CLAUDE.md`
   - session count, average session length, tool error rate, the top friction categories and the outcome counts, from the `/insights` files

   Take every number from `usage.csv`, `session-meta` or `facets`.
