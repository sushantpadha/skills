#!/usr/bin/env python3
"""Keep a learning workspace consistent. The formats are in references/workspace.md.

  learn.py session WS --summary TEXT [--next TEXT] [--id ID]   start or update one session
  learn.py progress WS              show recent sessions and evidence by idea
  learn.py check WS                 report broken nodes, prerequisites and citations
  learn.py graph WS                 redraw the Mermaid graph from the node sections
                                    (--svg FILE also draws it for a report with Graphviz,
                                    and --node a,b,c draws only those nodes)
  learn.py next WS                  pick what to do now: reviews, failed nodes, new nodes, open questions
  learn.py gaps WS                  count failures by node, question style and failure type
  learn.py log WS --node ID --question Q --source S --style ... --result ... [--type ... --why ...]
                                    record an attempt, set the node's status and due date
  learn.py log WS --node ID --question Q --source S --result explained
                                    record an explanation the user hasn't been tested on

next and log take --date YYYY-MM-DD (default today).
"""
import argparse
import json
import re
import subprocess
import sys
import textwrap
from uuid import uuid4
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

INTERVALS = [2, 7, 21, 60]  # days until the next review after 1, 2, 3, 4+ wins
STATUSES = ["untested", "seen", "failed", "passed", "mastered"]
STYLES = ["recall", "construct", "prove", "disprove", "apply", "compare",
          "explain", "predict", "design", "critique", "derive", "implement"]
RESULTS = ["unaided", "hinted", "failed", "told", "explained"]
TYPES = ["missing-fact", "wrong-idea", "wrong-tool", "slip"]
COLORS = {"seen": "#bcd6f2", "failed": "#f4a6a6", "passed": "#f6dd8f", "mastered": "#a5d6a7"}


def find(ws, name):
    """Accept a project's -aigen suffix, and create new files to match the map's."""
    for candidate in (ws / f"{name}-aigen.md", ws / f"{name}.md"):
        if candidate.exists():
            return candidate
    return ws / (f"{name}-aigen.md" if any(ws.glob("*-aigen.md")) else f"{name}.md")


def load(ws):
    path = find(ws, "map")
    if not path.exists():
        sys.exit(f"no map in {ws}")
    nodes = {}
    for block in re.split(r"^## ", path.read_text(), flags=re.M)[1:]:
        m = re.match(r"([a-z0-9-]+): (.+)", block)
        if not m:
            sys.exit(f"bad node heading: ## {block.splitlines()[0]}")
        if m[1] in nodes:
            sys.exit(f"two nodes named {m[1]}")
        fields = dict(re.findall(r"^- ([A-Z][a-z ]+): *(.*)$", block, flags=re.M))
        status = fields.get("Status", "untested")
        due = re.search(r"due (\d{4}-\d\d-\d\d)", status)
        wins = re.search(r"wins (\d+)", status)
        tried = re.search(r"tried (\d{4}-\d\d-\d\d)", status)
        links = lambda key: re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", re.sub(r"\([^)]*\)", "", fields.get(key, "")))
        tests = fields.get("Tests", "").replace(",", " ").split()
        if unknown := set(tests) - set(STYLES):
            sys.exit(f"{m[1]}: unknown Tests {sorted(unknown)}")
        nodes[m[1]] = {
            "tests": tests,
            "title": m[2].strip(), "fields": fields,
            "needs": [n for n in links("Needs") if n != "none"],
            "same": [n for n in links("Same idea as") if n != "none"],
            "status": status.split(",")[0].strip(),
            "wins": int(wins[1]) if wins else 0,
            "due": due[1] if due else "", "tried": tried[1] if tried else "",
        }
    return path, nodes


def cycle(nodes):
    state = {}

    def visit(n, trail):
        if state.get(n) == "done" or n not in nodes:
            return None
        if n in trail:
            return trail[trail.index(n):] + [n]
        for need in nodes[n]["needs"]:
            if found := visit(need, trail + [n]):
                return found
        state[n] = "done"

    return next((c for n in nodes if (c := visit(n, []))), None)


def citations(text, known):
    """Yield (file, locator) for 'a.pdf p. 5-13, 20', 'b.html "Heading"' and 'c.cpp:10-40'."""
    # Match known names first, longest first, since a file name can hold spaces.
    names = "|".join(re.escape(k) for k in sorted(known, key=len, reverse=True))
    other = r"[\w./-]+\.(?:pdf|html|md|cpp|cuh|cu|cc|c|hpp|h|py|txt|tex)\b"
    pattern = f"(?P<name>{names + '|' if names else ''}{other})"
    pattern += r"""(?P<at> p\. ?\d+(?:-\d+)?(?:, ?\d+(?:-\d+)?)*|:\d+(?:-\d+)?| "[^"]+")?"""
    for m in re.finditer(pattern, text):
        yield m["name"], (m["at"] or "").strip()


def bad_citation(name, at, files):
    if name not in files:
        return f"{name} is not an indexed source"
    e, numbers = files[name], [int(n) for n in re.findall(r"\d+", at)]
    kind = e.get("kind", "pdf")
    if at.startswith('"'):
        if kind == "html" and at.strip('"').lower() not in [h.lower() for h in e["sections"]]:
            return f"{name} has no section {at}"
    elif at and (limit := e.get("pages" if kind == "pdf" else "lines")):
        if min(numbers) < 1 or max(numbers) > limit:
            return f"{name} ends at {limit}, cited {at}"
    return None


def check(ws, _):
    _, nodes = load(ws)
    problems = []
    manifest = ws / ".cache" / "manifest.json"
    files = json.loads(manifest.read_text())["files"] if manifest.exists() else {}
    if not files:
        problems.append("no .cache/manifest.json, so citations are unchecked")

    def check_cited(where, text):
        if files:
            for name, at in citations(text, files):
                # A bare file name in a sentence is a mention, not a citation.
                if at and (bad := bad_citation(name, at, files)):
                    problems.append(f"{where}: {bad}")

    for n, d in nodes.items():
        for key in ("Core", "Sources"):
            if not d["fields"].get(key):
                problems.append(f"{n}: no {key}")
        sources = d["fields"].get("Sources", "")
        if sources and not any(at for _, at in citations(sources, files)):
            problems.append(f"{n}: Sources gives no page, section or line")
        check_cited(n, " ".join(d["fields"].values()))
        if d["status"] not in STATUSES:
            problems.append(f"{n}: unknown status '{d['status']}'")
        for other in d["needs"] + d["same"]:
            if other not in nodes:
                problems.append(f"{n}: links to missing node {other}")
    if found := cycle(nodes):
        problems.append("prerequisites form a cycle: " + " -> ".join(found))
    index = find(ws, "sources")
    if index.exists():
        text = index.read_text()
        for name, e in files.items():
            if name not in text:
                problems.append(f"{index.name}: {name} is missing")
        for block in re.split(r"^## ", text, flags=re.M)[1:]:
            name = next((f for f in files if block.startswith(f)), None)
            for ref in re.findall(r"^- p\. ?([\d, -]*\d)", block, flags=re.M) if name else []:
                check_cited(index.name, f"{name} p. {ref}")
    else:
        problems.append("no sources file")
    print("\n".join(problems) or f"ok: {len(nodes)} nodes")
    return bool(problems)


def draw(path, nodes):
    lines = ["graph TD"]
    lines += [f'  {n}["{d["title"].replace(chr(34), chr(39))}"]' for n, d in nodes.items()]
    lines += [f"  {need} --> {n}" for n, d in nodes.items() for need in d["needs"]]
    pairs = {tuple(sorted((n, s))) for n, d in nodes.items() for s in d["same"]}
    lines += [f"  {a} -.- {b}" for a, b in sorted(pairs)]
    for status, color in COLORS.items():
        if members := [n for n, d in nodes.items() if d["status"] == status]:
            lines.append(f"  style {members[0]} fill:{color}" if len(members) == 1 else
                         f"  classDef {status} fill:{color}\n  class {','.join(members)} {status}")
    block = "```mermaid\n" + "\n".join(lines) + "\n```"
    text = path.read_text()
    if "```mermaid" in text:
        text = re.sub(r"```mermaid\n.*?```", lambda _: block, text, count=1, flags=re.S)
    else:
        head, sep, rest = text.partition("\n## ")
        text = head.rstrip() + "\n\n" + block + "\n" + sep + rest
    path.write_text(text)


def svg(nodes, out):
    """Draw the map with Graphviz: solid arrows for Needs, dashed lines for Same idea as."""
    text = lambda s: '"' + "\\n".join(textwrap.wrap(s.replace("\\", "/").replace('"', "'"), 24)) + '"'
    lines = ['digraph { bgcolor=transparent; ranksep=0.45; nodesep=0.3;',
             'node [shape=box, style=filled, fillcolor=white, penwidth=0.6, fontname=Helvetica, fontsize=11];',
             'edge [penwidth=0.6, arrowsize=0.6];']
    lines += [f'"{n}" [label={text(d["title"])}, fillcolor="{COLORS.get(d["status"], "white")}"];'
              for n, d in nodes.items()]
    lines += [f'"{need}" -> "{n}";' for n, d in nodes.items() for need in d["needs"] if need in nodes]
    pairs = {tuple(sorted((n, s))) for n, d in nodes.items() for s in d["same"] if s in nodes}
    lines += [f'"{a}" -> "{b}" [dir=none, style=dashed, constraint=false];' for a, b in sorted(pairs)]
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["dot", "-Tsvg", "-o", str(out)], input="\n".join(lines) + "}", text=True, check=True)


def graph(ws, args):
    path, nodes = load(ws)
    draw(path, nodes)
    print(f"redrew {path}")
    if args.svg:
        wanted = args.node.split(",") if args.node else list(nodes)
        if missing := [n for n in wanted if n not in nodes]:
            sys.exit(f"no node {', '.join(missing)}")
        svg({n: nodes[n] for n in nodes if n in wanted}, args.svg)
        print(f"wrote {args.svg}")


def unlocks(nodes, n):
    seen, todo = set(), [n]
    while todo:
        cur = todo.pop()
        new = [m for m, d in nodes.items() if cur in d["needs"] and m not in seen]
        seen.update(new)
        todo += new
    return len(seen - {n})


def session(ws, args):
    ws.mkdir(parents=True, exist_ok=True)
    path = find(ws, "sessions")
    if args.aigen and not path.exists():
        path = ws / "sessions-aigen.md"
    text = path.read_text() if path.exists() else "# Sessions\n"
    key = args.id or f"{args.date}-{uuid4().hex[:8]}"
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[0-9a-f]{8}", key):
        sys.exit("use the id printed by session")
    summary = " ".join(args.summary.split())
    if not summary:
        sys.exit("empty summary")
    entry = f"## {key}\n{summary}\n"
    if args.next:
        entry += "Next: " + " ".join(args.next.split()) + "\n"
    pattern = rf"^## {key}\n.*?(?=^## |\Z)"
    if args.id and not re.search(pattern, text, flags=re.M | re.S):
        sys.exit(f"unknown session {key}")
    text = re.sub(pattern, "", text, flags=re.M | re.S)
    path.write_text(text.rstrip() + "\n\n" + entry)
    print(key)


def attempts(ws):
    path = find(ws, "attempts")
    if path.exists():
        for b in re.split(r"^## ", path.read_text(), flags=re.M)[1:]:
            when, node = b.splitlines()[0].split()[:2]
            yield {"date": when, "node": node} | dict(re.findall(r"^- ([A-Z][a-z]+): (.*)$", b, flags=re.M))


def evidence(ws):
    wins = {}
    for row in attempts(ws):
        styles = wins.setdefault(row["node"], set())
        if row["Result"] == "unaided":
            styles.add(row.get("Style", "unknown"))
        elif row["Result"] != "explained":
            styles.clear()
    return wins


def missing(node, styles):
    needed = [t for t in node["tests"] if t not in styles]
    if not (styles | set(node["tests"])) - {"recall", "unknown"}:
        needed.append("non-recall")
    return needed


def progress(ws, args):
    path = find(ws, "sessions")
    if path.exists():
        for block in re.split(r"^## ", path.read_text(), flags=re.M)[1:][-3:]:
            print(block.strip())
    if not find(ws, "map").exists():
        print("No map. Record quick sessions with session.")
        return
    _, nodes = load(ws)
    wins = evidence(ws)
    for n, node in nodes.items():
        styles = wins.get(n, set())
        need = missing(node, styles)
        status = node["status"]
        if status == "mastered" and need:
            status = "recheck"
        print(f"{n}: {status} | unaided: {', '.join(sorted(styles)) or '-'}"
              f" | still need: {', '.join(need) or '-'} | due: {node['due'] or '-'}")


def next_(ws, args):
    _, nodes = load(ws)
    today = args.date
    known = {n for n, d in nodes.items() if d["status"] in ("seen", "passed", "mastered")}
    blocked = lambda n: [x for x in nodes[n]["needs"] if x not in known]
    due = sorted((d["due"], n) for n, d in nodes.items() if n in known and d["due"] and d["due"] <= today)
    # A node failed today goes last, so "next" moves on after a hard lesson.
    failed = sorted((nodes[n]["tried"] == today, len(blocked(n)), nodes[n]["tried"], n)
                    for n, d in nodes.items() if d["status"] == "failed")
    fresh = sorted((len(blocked(n)) > 0, -unlocks(nodes, n), i, n) for i, (n, d) in
                   enumerate(nodes.items()) if d["status"] == "untested")
    for when, n in due[:2]:
        print(f"review  {n}: due {when}")
    if len(due) > 2:
        print(f"        {len(due) - 2} more reviews due")
    ordered = ([("failed", f) for f in failed if not f[0]] + [("new", f) for f in fresh if not f[0]]
               + [("failed", f) for f in failed if f[0]] + [("new", f) for f in fresh if f[0]])
    for kind, f in ordered[:3]:
        n = f[-1]
        why = f"unlocks {unlocks(nodes, n)}"
        if blocked(n):
            why += f", not yet passed: {', '.join(blocked(n))}"
        if kind == "failed" and f[0]:
            why += ", already tried today"
        print(f"{kind:7} {n}: {why}")
    if not due and not ordered:
        upcoming = min((d["due"] for d in nodes.values() if d["due"]), default="none")
        print(f"nothing due, next review {upcoming}")
    asked = find(ws, "questions")
    if asked.exists():
        for q in re.findall(r"^- \[ \] (.+)$", asked.read_text(), flags=re.M)[:5]:
            print(f"open    {q}")
    print("counts  " + ", ".join(f"{s} {sum(d['status'] == s for d in nodes.values())}" for s in STATUSES))


def log(ws, args):
    path, nodes = load(ws)
    if args.node not in nodes:
        sys.exit(f"no node {args.node}. Nodes: {', '.join(nodes)}")
    if args.result not in ("unaided", "explained") and not (args.type and args.why):
        sys.exit("a hinted, failed or told attempt needs --type and --why")
    node, today = nodes[args.node], args.date
    if node["tried"] and today < node["tried"]:
        sys.exit(f"{args.node}: cannot log before the last attempt on {node['tried']}")
    if args.result == "unaided":
        if node["status"] in ("passed", "mastered"):
            # A second win on the same day doesn't show that it lasted.
            wins = node["wins"] + (node["tried"] < today)
        else:
            wins = 1
        styles = evidence(ws).get(args.node, set()) | {args.style}
        complete = wins > 1 and not missing(node, styles)
        status = "mastered" if complete else "passed"
        days = INTERVALS[min(wins, len(INTERVALS)) - 1] if complete else INTERVALS[0]
    elif args.result == "explained":
        # Hearing an idea again says nothing about a result they already have.
        if node["status"] not in ("untested", "seen"):
            write_attempt(ws, args)
            print(f"{args.node}: still {node['status']}, due {node['due']}")
            return
        wins, status, days = 0, "seen", INTERVALS[0]
    else:
        wins, status, days = 0, "failed", INTERVALS[0]
    due = (date.fromisoformat(today) + timedelta(days=days)).isoformat()
    line = f"- Status: {status}, wins {wins}, tried {today}, due {due}"
    text = path.read_text()
    start = re.search(rf"^## {re.escape(args.node)}: ", text, flags=re.M).start()
    end = text.find("\n## ", start)
    end = len(text) if end < 0 else end
    section = text[start:end]
    if re.search(r"^- Status:.*$", section, flags=re.M):
        section = re.sub(r"^- Status:.*$", line, section, count=1, flags=re.M)
    else:
        section = section.rstrip() + "\n" + line + "\n"
    path.write_text(text[:start] + section + text[end:])
    draw(path, load(ws)[1])
    write_attempt(ws, args)
    print(f"{args.node}: {status}, wins {wins}, due {due}")


def write_attempt(ws, args):
    attempts = find(ws, "attempts")
    clean = lambda s: " ".join(s.split())
    entry = (f"\n## {args.date} {args.node}\n- Question: {clean(args.question)}\n- Source: {clean(args.source)}\n"
             f"- Style: {args.style or 'explain'}\n- Result: {args.result}\n")
    if args.type:
        entry += f"- Type: {args.type}\n"
    if args.why:
        entry += f"- Why: {clean(args.why)}\n"
    if not attempts.exists():
        attempts.write_text("# Attempts\n")
    with attempts.open("a") as f:
        f.write(entry)


def gaps(ws, _):
    rows = list(attempts(ws))
    heard = [r for r in rows if r.get("Result") == "explained"]
    rows = [r for r in rows if r.get("Result") != "explained"]
    missed = [r for r in rows if r.get("Result") != "unaided"]
    print(f"{len(rows)} attempts, {len(missed)} not unaided, {len(heard)} explanations")
    for key in ("Style", "Type", "node"):
        tried, bad = Counter(r.get(key) for r in rows), Counter(r.get(key) for r in missed)
        print(f"\n{key.lower()}")
        for k, n in bad.most_common():
            print(f"  {k or 'unrecorded'}: {n}" + ("" if key == "Type" else f" of {tried[k]}"))
        if clean := [k for k in tried if k and not bad[k]]:
            print(f"  no misses: {', '.join(clean)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["session", "progress", "check", "graph", "next", "gaps", "log"])
    p.add_argument("workspace", type=Path)
    p.add_argument("--date", default=date.today().isoformat(), type=lambda s: date.fromisoformat(s).isoformat())
    p.add_argument("--svg", type=Path)
    p.add_argument("--node")
    p.add_argument("--question")
    p.add_argument("--source")
    p.add_argument("--style", choices=STYLES)
    p.add_argument("--result", choices=RESULTS)
    p.add_argument("--type", choices=TYPES)
    p.add_argument("--why")
    p.add_argument("--aigen", action="store_true")
    p.add_argument("--summary")
    p.add_argument("--next")
    p.add_argument("--id")
    args = p.parse_args()
    if args.command == "session" and not args.summary:
        p.error("session needs --summary")
    if args.command == "log":
        for need in ("node", "question", "source", "style", "result"):
            if not getattr(args, need) and not (need == "style" and args.result == "explained"):
                p.error(f"log needs --{need}")
    commands = {"progress": progress, "session": session, "check": check, "graph": graph, "next": next_, "gaps": gaps, "log": log}
    sys.exit(commands[args.command](args.workspace.resolve(), args))


if __name__ == "__main__":
    main()
