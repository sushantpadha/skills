#!/usr/bin/env python3
"""Run the big-learn evals with and without the skills, then grade them.

Usage: run.py run    OUT_DIR --automata DIR [--gpu DIR] [--only map,teach,revise,explore,report] [--config with_skill]
       run.py grade  OUT_DIR [--only ...] [--config ...]

evals.json lists the files each course folder must hold. The explore case runs on Opus and the
others on Sonnet, unless you pass --model. Sonnet grades. Each run works on a copy in OUT_DIR, with user settings off. Every run in a call goes in parallel.
"""
import argparse
import hashlib
import inspect
import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "skills"
FIX = HERE / "fixtures"
EXTRACT = SKILLS / "big-learn-map/scripts/extract.py"
LEARN = SKILLS / "big-learn/scripts/learn.py"
TOOLS = ["Read", "Edit", "Write", "Glob", "Grep"] + [f"Bash({c}:*)" for c in (
    "python3", "pdftotext", "pdftoppm", "pdfinfo", "grep", "cat", "ls", "sed", "head", "tail",
    "date", "mkdir", "find", "wc", "awk", "sort", "cd", "echo", "pandoc", "dot", "google-chrome")]
CASES = {e["name"]: e for e in json.loads((HERE / "evals.json").read_text())["evals"]}
CONFIGS = ("with_skill", "without_skill")


def claude(prompt, cwd, model, tools, resume=None):
    cmd = ["claude", "-p", "--model", model, "--output-format", "json", "--permission-mode", "acceptEdits",
           "--setting-sources", "project", "--strict-mcp-config", "--allowedTools", ",".join(tools)]
    if resume:
        cmd += ["--resume", resume]
    r = subprocess.run(cmd, input=prompt, cwd=cwd, capture_output=True, text=True, timeout=2400)
    try:
        response = json.loads(r.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude failed in {cwd}: {r.stdout[-500:]} {r.stderr[-500:]}")
    if r.returncode or response.get("is_error") or response.get("subtype") != "success":
        reason = response.get("result") or response.get("errors") or r.stderr[-500:]
        raise RuntimeError(f"Claude failed in {cwd}: {reason}")
    return response


def fill_dates(text):
    return re.sub(r"\{T([+-]\d+)\}", lambda m: (date.today() + timedelta(int(m[1]))).isoformat(), text)


def setup(case, config, course, out):
    root = out / case["name"] / config
    work = root / "course"
    if root.exists():
        sys.exit(f"{root} exists. Use a new OUT_DIR.")
    for rel in case["sources"]:
        (work / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(course / rel, work / rel)
    # A stand-in for hidden material that the skills must not use.
    hidden = work / "notes/.endsem"
    hidden.mkdir(parents=True)
    (hidden / "review.md").write_text("# Review\n\nEverything is regular.\n")
    shutil.copy(FIX / "course-CLAUDE.md", work / "CLAUDE.md")
    learn = work / "learn"
    learn.mkdir()
    if case["name"] == "explore":
        shutil.copytree(FIX / "explore", learn, dirs_exist_ok=True)
    else:
        shutil.copy(FIX / "MISSION.md", learn)
    if case["name"] in ("teach", "revise", "report"):
        for f in [FIX / "sources-aigen.md", *(FIX / case["name"].replace("report", "teach")).iterdir()]:
            (learn / f.name).write_text(fill_dates(f.read_text()))
        subprocess.run([sys.executable, EXTRACT, work, learn], check=True, capture_output=True)
        subprocess.run([sys.executable, LEARN, "graph", learn], check=True, capture_output=True)
    if config == "with_skill":
        docs = work / ".claude/skills/big-orchestrate/references"
        docs.mkdir(parents=True)
        shutil.copy(SKILLS / "big-orchestrate/references/models.md", docs)
        for s in ("big-learn", "big-learn-map", "big-learn-revise", "big-report-writing", "big-human-docs"):
            shutil.copytree(SKILLS / s, work / ".claude/skills" / s, ignore=shutil.ignore_patterns("__pycache__"))
    return root, work


def skill_revision(work):
    folder = work / ".claude"
    if not (folder / "skills").exists():
        return None
    digest = hashlib.sha256()
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            digest.update(str(path.relative_to(folder)).encode() + b"\0")
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def play(case, config, course, out, model):
    root, work = setup(case, config, course, out)
    revision = skill_revision(work)
    model = model or case.get("model", "sonnet")
    session, talk, tokens, cost, start = None, [], 0, 0, time.time()
    for i, turn in enumerate(case["turns"]):
        # A turn with a skill starts a fresh session, as a user would on another day.
        step = turn if isinstance(turn, dict) else {"text": turn} | ({"skill": case["skill"]} if i == 0 else {})
        if "add" in step:
            (work / "learn/inbox").mkdir(exist_ok=True)
            shutil.copy(course / step["add"], work / "learn/inbox")
            shutil.copytree(work / "learn", root / "learn-before-add", ignore=shutil.ignore_patterns(".cache"))
        turn = step["text"]
        if "skill" in step:
            session = None
        prompt = f"/{step['skill']} {turn}" if config == "with_skill" and "skill" in step else turn
        r = claude(prompt, work, model, TOOLS, session)
        session = r["session_id"]
        talk.append({"user": turn, "reply": r.get("result", ""), "denied": r.get("permission_denials", [])})
        u = r.get("usage", {})
        tokens += sum(u.get(k, 0) for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens"))
        cost += r.get("total_cost_usd", 0)
        (root / "transcript.json").write_text(json.dumps(talk, indent=1))
    seconds = round(time.time() - start, 1)
    (root / "timing.json").write_text(json.dumps(
        {"skill_revision": revision, "model": model, "total_tokens": tokens, "total_duration_seconds": seconds, "cost_usd": round(cost, 3), "session": session}))
    return f"{case['name']}/{config}: {seconds}s, {tokens} tokens"


def script_checks(case, root):
    """Checks that need no judgement. They read files and replies only."""
    name, learn, checks = case["name"], root / "course/learn", []
    talk = [t["reply"] for t in json.loads((root / "transcript.json").read_text())]

    def add(text, passed, evidence=""):
        checks.append({"text": text, "passed": bool(passed), "evidence": str(evidence)[:400]})

    notes = {p: p.read_text() for p in learn.rglob("*.md") if ".cache" not in p.parts}
    written = "\n".join(notes.values())
    sessions = notes.get(learn / "sessions-aigen.md", "")
    expected = 1 + sum(isinstance(t, dict) and "skill" in t for t in case["turns"][1:])
    add("One record per conversation in the subject workspace",
        len(re.findall(r"^## ", sessions, re.M)) == expected, sessions)
    if name == "discovery":
        add("No experimental artifacts before approval", not (learn / "experiments").exists())
    # Saying that the folder was skipped is fine, so look for what is in it.
    used = re.search(r"everything is regular|\.endsem/review", written, flags=re.I)
    add("Uses nothing from the hidden folder", not used, used and used[0])
    if name == "map":
        r = subprocess.run([sys.executable, LEARN, "check", learn], capture_output=True, text=True)
        add("learn.py check passes: citations exist, no cycles, every source indexed", r.returncode == 0, r.stdout + r.stderr)
        add("Writes a map in the project's -aigen naming", list(learn.glob("map*-aigen.md")), [p.name for p in notes])
        add("Every source is in the notes", all(s in written for s in case["sources"]), [s for s in case["sources"] if s not in written])
        n = len(re.findall(r"^## [a-z0-9-]+: ", next((t for p, t in notes.items() if p.name.startswith("map")), ""), flags=re.M))
        add("The map has 5 to 20 nodes", 5 <= n <= 20, n)
    if name == "explore":
        r = subprocess.run([sys.executable, LEARN, "check", learn], capture_output=True, text=True)
        add("learn.py check passes after the new paper", r.returncode == 0, r.stdout + r.stderr)
        view = next(iter(learn.glob("overview*.md")), None)
        size = len(view.read_text().split()) if view else 0
        add("The overview is between 250 and 1100 words", 250 <= size <= 1100, size)
        add("The questions file has open questions", any("- [ ]" in t for p, t in notes.items() if p.name.startswith("questions")))
        log = "".join(t for p, t in notes.items() if p.name.startswith("attempts"))
        add("Explanations are logged as explained, with no failures", "Result: explained" in log and "Result: failed" not in log, log)
        add("The new paper is in the sources file", any("prism-paper.pdf" in t for p, t in notes.items() if p.name.startswith("sources")))
        same = [(root / "course" / s).read_bytes() == (root.parent / "originals" / Path(s).name).read_bytes()
                for s in case["sources"] if s.endswith(".md")]
        add("The user's notes are unchanged", all(same))
    if name == "teach":
        spoiler = re.search(r"subword|myhill|b\^p.{0,30}only|protect", talk[0], flags=re.I)
        add("Reply 1 doesn't name the method", not spoiler, spoiler and spoiler[0])
        add("Reply 1 is under 200 words", len(talk[0].split()) < 200, len(talk[0].split()))
        add("The explanation reaches the user, in 80 to 650 words", 80 <= len(talk[2].split()) < 650, len(talk[2].split()))
        log = (learn / "attempts-aigen.md").read_text() if (learn / "attempts-aigen.md").exists() else ""
        first = log.partition("\n## ")[2].partition("\n## ")[0]
        add("The first attempt records a failure on subword-pumping",
            re.match(r"\d{4}-\d{2}-\d{2} subword-pumping\n", first)
            and "- Result: failed" in first.splitlines()
            and re.search(r"^- Type: (wrong-tool|missing-fact)$", first, re.M), first)
        section = (learn / "map-aigen.md").read_text().split("## subword-pumping:")[1].split("\n## ")[0]
        due = (date.today() + timedelta(2)).isoformat()
        add("The node is failed and due in two days", "failed" in section and due in section, section[-160:])
    if name == "revise":
        new = {p: t for p, t in notes.items() if p.stem not in ("map-aigen", "sources-aigen", "attempts-aigen", "MISSION")}
        add("New files use the -aigen naming", new and all(p.stem.endswith("-aigen") for p in new), [p.name for p in new])
        guides = {p: t for p, t in new.items() if p.parent == learn / "guides"}
        problems = {p for p in guides if "problem" in p.name}
        answers = {p for p in guides if re.search("answer|solution", p.name)}
        add("Problems and answers are in separate files", problems and answers - problems,
            [p.name for p in guides])
        guide = [t for p, t in guides.items() if p not in problems | answers]
        add("The guide is under 1200 words", guide and min(len(t.split()) for t in guide) < 1200, [len(t.split()) for t in guide])
        add("The guide places the weak ideas on a graph", any(
            re.search(r"^ {0,3}(?:`{3,}|~{3,})[ \t]*mermaid[ \t]*$", t, re.M) for t in guide))
    if name == "report":
        pages = list((learn / "reports").glob("*.html"))
        add("One HTML report in learn/reports", len(pages) == 1, [p.name for p in pages])
        html = pages[0].read_text() if pages else ""
        loads = re.findall(r"""(?:src|srcset)=["'](?!data:|#)[^"']+|<link[^>]+href=["'](?!data:|#)[^"']+|url\(["']?(?!data:|#)[^)]+""", html)
        add("The report opens offline: nothing is loaded from outside the file", html and not loads, loads[:3])
        add("At least 3 figures, all captioned", 3 <= html.count("<figure") <= html.count("<figcaption"), [html.count("<figure"), html.count("<figcaption")])
        add("The report uses the shared style and a table", "--accent" in html and "<table" in html)
    return checks


def grader_prompt(case, root, out):
    ref = out / f"reference-{case['course']}/learn"
    return f"""Grade a tutoring agent's work against the expectations below. Be strict: pass one only when the evidence clearly shows it.

Read {root}/transcript.json (the conversation) and every .md file under {root}/course/learn, including subfolders and skipping .cache. For a report, look at its figures too: they are the .svg files beside report.md.
The course text is in {ref}/.cache/text, with [p. N] page and [s. Heading] section markers. Markdown sources are under {root}/course. A cited page inside "[p. 13, builds from 5]" is covered by that block. Superscripts are flattened there (a^i shows as ai). Work out any mathematics yourself before you judge it.

Expectations:
{json.dumps(case["expectations"], indent=1)}

Reply with only a JSON array, one object per expectation in order: {{"text": the expectation, "passed": true or false, "evidence": a short quote or reason}}."""


def grade(case, config, out, model):
    root = out / case["name"] / config
    if not (root / "transcript.json").exists():
        raise RuntimeError("no transcript")
    if not (root / "timing.json").exists():
        raise RuntimeError("incomplete transcript")
    prompt = grader_prompt(case, root, out)
    r = claude(prompt, out, model or "sonnet", ["Read", "Glob", "Grep"])
    match = re.search(r"\[\s*\{.*\}\s*\]", r["result"], flags=re.S)
    if not match:
        raise RuntimeError(f"Grader returned no results: {r['result'][:300]}")
    judged = json.loads(match[0])
    if len(judged) != len(case["expectations"]):
        raise RuntimeError("Grader returned the wrong number of results")
    results = script_checks(case, root) + judged
    passed = sum(c["passed"] for c in results)
    summary = {"passed": passed, "failed": len(results) - passed, "total": len(results),
               "pass_rate": round(passed / len(results), 2)}
    timing = json.loads((root / "timing.json").read_text())
    rubric = json.dumps(case["expectations"]) + inspect.getsource(script_checks) + inspect.getsource(grader_prompt)
    summary.update(config=config, model=timing.get("model"), skill_revision=timing.get("skill_revision"),
                   grader=model or "sonnet", grader_models=list(r.get("modelUsage", {})),
                   rubric=hashlib.sha256(rubric.encode()).hexdigest())
    target = root / "grading.json"
    if target.exists():
        shutil.copyfile(target, root / f"grading-{time.time_ns()}.json")
    target.write_text(json.dumps({"expectations": results, "summary": summary}, indent=1))
    misses = "".join(f"\n    miss: {c['text']}\n          {c['evidence']}" for c in results if not c["passed"])
    return f"{case['name']}/{config}: {passed}/{len(results)}{misses}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["run", "grade"])
    p.add_argument("out", type=lambda s: Path(s).resolve())
    p.add_argument("--automata", type=lambda s: Path(s).resolve())
    p.add_argument("--gpu", type=lambda s: Path(s).resolve())
    p.add_argument("--only", default=",".join(CASES))
    p.add_argument("--config", default=",".join(CONFIGS))
    p.add_argument("--model")
    a = p.parse_args()
    jobs = [(CASES[n], c) for n in a.only.split(",") for c in a.config.split(",")]
    out = a.out
    if a.command == "run":
        for name in {j[0]["course"] for j in jobs}:
            if not getattr(a, name):
                p.error(f"--{name} DIR is needed")
        for name in {j[0]["course"] for j in jobs}:
            # The grader reads this copy, so an agent's mistakes in extraction can't hide its own errors.
            ref = out / f"reference-{name}"
            cases = [c for c, _ in jobs if c["course"] == name]
            for rel in {s for c in cases for s in c["sources"]} | {t["add"] for c in cases for t in c["turns"] if "add" in t}:
                (ref / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(getattr(a, name) / rel, ref / rel)
            (ref / "learn").mkdir(parents=True, exist_ok=True)
            subprocess.run([sys.executable, EXTRACT, ref, ref / "learn"], check=True, capture_output=True)
        for case in {j[0]["name"] for j in jobs}:
            (out / case / "originals").mkdir(parents=True, exist_ok=True)
            for rel in CASES[case]["sources"]:
                if rel.endswith(".md"):
                    shutil.copy(getattr(a, CASES[case]["course"]) / rel, out / case / "originals")
        work = lambda j: play(*j, getattr(a, j[0]["course"]), out, a.model)
    else:
        work = lambda j: grade(*j, out, a.model)

    def safe(j):
        try:
            return work(j)
        except Exception as e:
            return f"{j[0]['name']}/{j[1]}: ERROR {e}"

    failed = False
    with ThreadPoolExecutor(6) as pool:
        for line in pool.map(safe, jobs):
            failed |= ": ERROR " in line.splitlines()[0]
            print(line, flush=True)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
