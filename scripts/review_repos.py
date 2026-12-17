#!/usr/bin/env python3
"""Pick a migrated repo, see an auto summary of its changes, then stage and commit.

  review_repos.py            interactive menu
  review_repos.py --all      print every summary and exit
  review_repos.py --refresh  re-query GitHub visibility (cached otherwise)

Repos come from ~/.agents/migration/manifest.tsv. Names listed in
~/.agents/migration/ignore.txt (one path per line) are skipped. Never pushes.
"""
import json, os, re, subprocess, sys
from pathlib import Path

HOME = Path.home()
MIG = HOME / ".agents" / "migration"
CLAUDE = Path(os.environ.get("CLAUDE_CONFIG_DIR", HOME / ".claude"))
OWNER = "sushantpadha"
BASE = ["AGENTS.md", "CLAUDE.md", ".gitignore", ".agents"]
EXTRA = {"skills": ["agent-docs", "scripts", "README.md", "install.sh"]}
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*\S{6,})", re.I)
TTY = sys.stdout.isatty()
C = {"OK": "32", "REVIEW": "33", "BLOCK": "31", "dim": "2", "b": "1"}


def col(k, s):
    return f"\033[{C[k]}m{s}\033[0m" if TTY else s


def git(repo, *a, check=False):
    r = subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 or not check else ""


def ok(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True).returncode == 0


def load_repos():
    skip = set()
    f = MIG / "ignore.txt"
    if f.exists():
        skip = {l.strip() for l in f.read_text().splitlines() if l.strip()}
    out = []
    for ln in (MIG / "manifest.tsv").read_text().splitlines()[1:]:
        path, g, remote, _, _, _, enc = ln.split("\t")
        if g != "yes" or path in skip or Path(path).name in skip:
            continue
        out.append(dict(path=Path(path), enc=enc))
    return out


def visibility(refresh):
    f = MIG / "vis.json"
    cache = {} if refresh or not f.exists() else json.loads(f.read_text())
    return cache, f


def repo_vis(repo, cache):
    k = str(repo)
    if k not in cache:
        origin = git(repo, "remote", "get-url", "origin")
        match = re.fullmatch(r"(?:https?://|ssh://git@|git@)github\.com[:/]([^/]+/[^/]+)/?", origin)
        if not match:
            return ("UNKNOWN" if origin else "NONE"), "-"
        target = match[1].removesuffix(".git")
        try:
            result = subprocess.run(
                ["gh", "repo", "view", target, "--json", "visibility,owner", "-q", '.visibility+" "+.owner.login'],
                capture_output=True, text=True, timeout=20,
            )
        except subprocess.TimeoutExpired:
            return "UNKNOWN", "-"
        if result.returncode != 0 or not result.stdout.strip():
            return "UNKNOWN", "-"
        cache[k] = result.stdout.strip()
    v, owner = cache[k].split(" ", 1)
    return v, owner


def mig_set(repo):
    return BASE + EXTRA.get(repo.name, [])


def in_set(path, mset):
    return any(path == m or path.startswith(m.rstrip("/") + "/") for m in mset)


def summarize(r, cache):
    repo, enc = r["path"], r["enc"]
    mset = mig_set(repo)
    block, review, info = [], [], []
    vis, owner = repo_vis(repo, cache)

    raw = subprocess.run(["git", "-C", str(repo), "status", "--porcelain"], capture_output=True, text=True).stdout
    lines = [l for l in raw.splitlines() if l]
    paths = [l[3:].split(" -> ")[-1].strip('"') for l in lines]
    mine = [p for p in paths if in_set(p, mset)]
    other = [p for p in paths if not in_set(p, mset) and not p.startswith(".trash")]
    r.update(vis=vis, owner=owner, lines=lines, mine=mine, other=other)
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD")
    ab = git(repo, "rev-list", "--left-right", "--count", "@{u}...HEAD")
    r["branch"], r["ab"] = branch, ab

    # instruction files
    cm = repo / "CLAUDE.md"
    if (repo / "AGENTS.md").exists():
        if not cm.is_symlink() or os.readlink(cm) != "AGENTS.md":
            review.append("CLAUDE.md should be a relative symlink to AGENTS.md")
        if ok(repo, "check-ignore", "-q", "AGENTS.md"):
            info.append("AGENTS.md is gitignored (local-only)")

    # memory
    mem = repo / ".agents" / "memory"
    shared, local = [], []
    if mem.is_dir():
        shared = sorted(f.name for f in mem.glob("*.md") if f.name != "MEMORY.md")
        local = sorted(f.name for f in (mem / "local").glob("*.md")) if (mem / "local").is_dir() else []
        if local and not ok(repo, "check-ignore", "-q", ".agents/memory/local/x.md"):
            block.append(".agents/memory/local is NOT gitignored")
        tracked_local = git(repo, "ls-files", ".agents/memory/local")
        if tracked_local:
            block.append("local memory is tracked/staged: " + tracked_local.splitlines()[0])
        idx = mem / "MEMORY.md"
        if idx.exists():
            dead = [m for m in re.findall(r"\]\(([^)]+\.md)\)", idx.read_text()) if not (mem / m).exists()]
            if dead:
                review.append("MEMORY.md links to missing: " + ", ".join(dead))
        if enc:
            link = CLAUDE / "projects" / enc / "memory"
            if not (link.is_symlink() and link.resolve() == mem.resolve()):
                review.append(f"Claude memory path is not a symlink to .agents/memory ({link})")
        publishable = [name for name in shared if not ok(
            repo, "check-ignore", "-q", "--", str((mem / name).relative_to(repo))
        )]
        if publishable and vis == "PUBLIC":
            review.append(f"public repo would publish {len(publishable)} memory file(s): " + ", ".join(s[:-3] for s in publishable))
    r.update(shared=shared, local=local)

    # secrets in what would be committed
    scan = [repo / "AGENTS.md", repo / "CLAUDE.md"] + [mem / s for s in shared]
    for f in scan:
        if f.exists() and not ok(repo, "check-ignore", "-q", str(f.relative_to(repo))):
            m = SECRET.search(f.read_text())
            if m:
                block.append(f"possible secret in {f.relative_to(repo)}: {m.group(0)[:24]}...")

    # stale references
    n = sum(1 for f in [repo / "AGENTS.md"] + [mem / s for s in shared] if f.exists() and "CLAUDE.md" in f.read_text())
    if n:
        info.append(f"{n} file(s) still mention CLAUDE.md")

    # scope
    if vis == "UNKNOWN":
        review.append("could not verify origin visibility")
    elif owner != OWNER and vis != "NONE":
        review.append(f"origin belongs to {owner}")
    if other:
        review.append(f"{len(other)} change(s) outside the migration: " + ", ".join(other[:4]) + (" ..." if len(other) > 3 else ""))
    staged_other = [l for l in lines if l[0] not in " ?" and not in_set(l[3:].split(" -> ")[-1], mset)]
    if staged_other:
        review.append("already-staged unrelated changes would join the commit")
    if (repo / ".git" / "hooks" / "pre-commit").exists():
        info.append("pre-commit hook will run")

    r["verdict"] = "BLOCK" if block else "REVIEW" if review else "OK"
    r["block"], r["review"], r["info"] = block, review, info
    if not mine:
        r["verdict"] = "DONE"


def show(r):
    v = r["verdict"]
    if v == "DONE":
        return print(col("dim", f"\n{r['path']}  [DONE] nothing to commit"))
    print(col("b", f"\n{r['path']}") + f"  [{col(v if v in C else 'dim', v)}]  {r['vis']}  {r['branch']}" + (f"  behind/ahead {r['ab'].replace(chr(9), '/')}" if r["ab"] else ""))
    print(f"  {len(r['mine'])} migration path(s) changed, memory: {len(r['shared'])} shared, {len(r['local'])} local")
    for k, t in (("block", "BLOCK"), ("review", "REVIEW"), ("info", "note")):
        for m in r[k]:
            print(f"  {col(t if t in C else 'dim', t.lower() + ':')} {m}")
    if v == "OK":
        print("  " + col("OK", "nothing unusual; safe to skim and commit"))


def refresh_all(repos, cache, f):
    for r in repos:
        summarize(r, cache)
    f.write_text(json.dumps(cache))


def stage(r):
    paths = [m for m in mig_set(r["path"]) if (r["path"] / m).exists() or git(r["path"], "ls-files", m)]
    subprocess.run(["git", "-C", str(r["path"]), "add", "-A", "--", *paths])
    print(git(r["path"], "status", "-s"))


def act(r):
    repo = r["path"]
    show(r)
    while True:
        k = input("\n[d]iff  [m]emory  [g]it status  [s]tage migration files  [c]ommit  [b]ack > ").strip().lower()
        if k == "d":
            subprocess.run(["git", "-C", str(repo), "diff", "HEAD", "-M", "--", *[m for m in mig_set(repo) if (repo / m).exists() or git(repo, "ls-files", m)]])
        elif k == "m":
            mem = repo / ".agents" / "memory"
            for sub, label in ((mem, "shared"), (mem / "local", "local")):
                for f in sorted(sub.glob("*.md")) if sub.is_dir() else []:
                    d = next((l[13:] for l in f.read_text().splitlines() if l.startswith("description:")), "")
                    print(f"  {label:6} {f.name}  {d[:90]}")
        elif k == "g":
            print(git(repo, "status", "-s"))
        elif k == "s":
            stage(r)
        elif k == "c":
            stage(r)
            if r["verdict"] == "BLOCK":
                print(col("BLOCK", "blocked: fix the BLOCK items first"))
                continue
            msg = input("message [chore: move agent instructions to AGENTS.md and memory to .agents/memory] > ").strip() or \
                "chore: move agent instructions to AGENTS.md and memory to .agents/memory"
            if input(f"commit in {repo.name}? [y/N] ").lower() == "y":
                subprocess.run(["git", "-C", str(repo), "commit", "-m", msg])
                print(git(repo, "log", "-1", "--oneline"))
                return True
        elif k in ("b", "q", ""):
            return False


def main():
    cache, f = visibility("--refresh" in sys.argv)
    repos = load_repos()
    refresh_all(repos, cache, f)
    if "--all" in sys.argv:
        for r in repos:
            show(r)
        return
    while True:
        order = {"BLOCK": 0, "REVIEW": 1, "OK": 2, "DONE": 3}
        repos.sort(key=lambda r: (order[r["verdict"]], str(r["path"])))
        print("\nRepos (check REVIEW and BLOCK first; OK ones are safe to skim):")
        for i, r in enumerate(repos, 1):
            v = r["verdict"]
            print(f" {i:2}) {col(v if v in C else 'dim', f'{v:6}')} {r['vis']:7} {len(r['mine']):2} files  {r['path']}")
        c = input("\nnumber to open, [a]ll summaries, [r]escan, [q]uit > ").strip().lower()
        if c == "q":
            return
        if c == "a":
            for r in repos:
                show(r)
        elif c == "r":
            refresh_all(repos, cache, f)
        elif c.isdigit() and 1 <= int(c) <= len(repos):
            if act(repos[int(c) - 1]):
                refresh_all(repos, cache, f)


if __name__ == "__main__":
    main()
