#!/usr/bin/env python3
"""Daily Claude Code usage from transcripts in the Claude config directory.

Usage: usage_stats.py SINCE_YYYY-MM-DD OUT_DIR
Writes OUT_DIR/usage.csv and OUT_DIR/usage.png, prints a summary.
"""
import csv, json, os, sys
from collections import Counter, defaultdict
from pathlib import Path

since, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

rows = defaultdict(Counter)  # (day, model) -> counts
prompts = Counter()          # day -> prompts typed by the user
tools = Counter()
seen = set()                 # one API message is split over several lines with the same usage

claude_dir = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser()
for f in (claude_dir / "projects").rglob("*.jsonl"):
    for line in f.open(errors="ignore"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        day = (r.get("timestamp") or "")[:10]
        if day < since:
            continue
        msg = r.get("message") or {}
        content = msg.get("content")
        if r.get("type") == "user" and not r.get("isMeta") and not r.get("isSidechain"):
            blocks = content if isinstance(content, list) else []
            if not any(b.get("type") == "tool_result" for b in blocks if isinstance(b, dict)):
                prompts[day] += 1
        elif r.get("type") == "assistant":
            model = msg.get("model", "?")
            if model == "<synthetic>":
                continue
            c = rows[(day, model)]
            for b in content or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    c["tool_calls"] += 1
                    tools[b.get("name")] += 1
            mid = msg.get("id")
            if mid and mid not in seen:
                seen.add(mid)
                u = msg.get("usage") or {}
                c["input"] += u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
                c["cache_read"] += u.get("cache_read_input_tokens", 0)
                c["output"] += u.get("output_tokens", 0)

days = sorted({d for d, _ in rows} | set(prompts))
models = sorted({m for _, m in rows})
fields = ["tool_calls", "input", "cache_read", "output"]

with open(out / "usage.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["day", "model", "prompts"] + fields)
    for d in days:
        w.writerow([d, "all", prompts[d]] + [""] * len(fields))
        for m in models:
            if (d, m) in rows:
                w.writerow([d, m, ""] + [rows[(d, m)][k] for k in fields])

total = {m: sum((rows[(d, m)] for d in days), Counter()) for m in models}
print(f"{len(days)} days, {sum(prompts.values())} prompts")
for m in models:
    print(m, dict(total[m]))
print("top tools:", tools.most_common(10))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, axes = plt.subplots(4, 1, figsize=(11, 12), sharex=True)
axes[0].bar(days, [prompts[d] for d in days], color="gray")
axes[0].set_title("Prompts per day")
for ax, key, title in zip(axes[1:], ["tool_calls", "input", "output"],
                          ["Tool calls", "Input tokens (incl. cache writes)", "Output tokens"]):
    bottom = [0] * len(days)
    for m in models:
        vals = [rows[(d, m)][key] for d in days]
        ax.bar(days, vals, bottom=bottom, label=m)
        bottom = [a + b for a, b in zip(bottom, vals)]
    ax.set_title(f"{title} per day, by model")
axes[1].legend(fontsize=8)
plt.xticks(rotation=60, fontsize=7)
fig.tight_layout()
fig.savefig(out / "usage.png", dpi=120)
print("wrote", out / "usage.csv", out / "usage.png")
