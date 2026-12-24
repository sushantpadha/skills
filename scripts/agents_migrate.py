#!/usr/bin/env python3
"""Move Claude-only memory and CLAUDE.md files to the agent-neutral layout.

  agents_migrate.py scan            write the manifest, change nothing
  agents_migrate.py apply [--go]    dry run by default; --go makes the changes

Layout after apply, per project:
  AGENTS.md              the real instructions
  CLAUDE.md              relative symlink to AGENTS.md
  .agents/memory/        the memory files
  <claude dir>/projects/<encoded path>/memory -> <project>/.agents/memory
"""
import os, re, sys, shutil, subprocess, time
from pathlib import Path

HOME = Path.home()
CLAUDE = Path(os.environ.get("CLAUDE_CONFIG_DIR", HOME / ".claude"))
MIG = HOME / ".agents" / "migration"
SKIP = {"node_modules", ".git", ".trash", ".venv", ".cache", ".vscode", ".npm", ".nvm", "venv", "__pycache__", ".agents", ".claude"}


def enc(name):
    return re.sub(r"[^A-Za-z0-9]", "-", name)


def decode(s):
    """Map an encoded project dir name back to a real path, or None."""
    def walk(d, rest):
        try:
            entries = [e for e in os.scandir(d) if e.is_dir(follow_symlinks=False)]
        except OSError:
            return None
        for e in entries:
            n = enc(e.name)
            if rest == n:
                return Path(e.path)
            if rest.startswith(n + "-"):
                r = walk(e.path, rest[len(n) + 1:])
                if r:
                    return r
        return None
    if s == "-":
        return Path("/")
    return walk("/", s[1:]) if s.startswith("-") else None


def moves():
    """Old encoded name -> new path, for projects that were renamed or moved."""
    f = MIG / "moves.tsv"
    if not f.exists():
        return {}
    return dict(l.split("\t") for l in f.read_text().splitlines() if l.strip())


def git_info(p):
    if not (p / ".git").exists():
        return "no", ""
    out = subprocess.run(["git", "-C", str(p), "remote", "-v"], capture_output=True, text=True).stdout
    return "yes", ("github" if "github.com" in out else ("other" if out.strip() else "none"))


def mem_count(m):
    return len([f for f in m.iterdir() if f.is_file()]) if m.is_dir() else 0


def find_instruction_dirs():
    roots = [HOME]
    root_list = MIG / "roots.txt"
    if root_list.exists():
        roots.extend(Path(line.strip()).expanduser() for line in root_list.read_text().splitlines() if line.strip())
    seen = set()
    for root in roots:
        if not root.exists():
            continue
        root = root.resolve()
        base = len(root.parts)
        limit = 2 if root == HOME.resolve() else 6
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d not in SKIP]
            if len(Path(dp).parts) - base >= limit:
                dns[:] = []
            if "CLAUDE.md" in fns or "AGENTS.md" in fns:
                seen.add(str(Path(dp)))
    return seen


def scan():
    MIG.mkdir(parents=True, exist_ok=True)
    rows = {}
    mv = moves()
    for d in sorted((CLAUDE / "projects").iterdir()):
        if d.is_dir() and not d.name.startswith("-tmp-"):
            p = decode(d.name) or (Path(mv[d.name]) if d.name in mv else None)
            rows[d.name] = dict(enc=d.name, path=p, mem=mem_count(d / "memory"))
    known = {str(r["path"]) for r in rows.values() if r["path"]}
    for p in find_instruction_dirs():
        if p not in known:
            rows["path:" + p] = dict(enc="", path=Path(p), mem=0)
    out = ["path\tgit\tremote\tCLAUDE.md\tAGENTS.md\tmemory\tenc"]
    orphans = []
    for r in sorted(rows.values(), key=lambda r: str(r["path"])):
        p = r["path"]
        if p is None:
            orphans.append(r)
            continue
        g, rem = git_info(p)
        cm = "yes" if (p / "CLAUDE.md").exists() else "-"
        am = "yes" if (p / "AGENTS.md").exists() else "-"
        if cm == am == "-" and not r["mem"]:
            continue
        out.append(f"{p}\t{g}\t{rem}\t{cm}\t{am}\t{r['mem']}\t{r['enc']}")
    (MIG / "manifest.tsv").write_text("\n".join(out) + "\n")
    (MIG / "orphans.txt").write_text("".join(f"{r['mem']}\t{r['enc']}\n" for r in orphans))
    print("\n".join(out))
    print(f"\norphans ({len(orphans)}):")
    for r in orphans:
        print(f"  mem={r['mem']}  {r['enc']}")


def log(line):
    MIG.mkdir(parents=True, exist_ok=True)
    with open(MIG / "log.md", "a") as f:
        f.write(line + "\n")


def apply(go):
    stamp = time.strftime("%Y%m%d%H%M%S")
    lines = (MIG / "manifest.tsv").read_text().splitlines()[1:]
    changed = []
    for ln in lines:
        path, git, remote, cm, am, mem, e = ln.split("\t")
        p = Path(path)
        did = []
        claude_doc = p / "CLAUDE.md"
        if claude_doc.is_symlink() and os.readlink(claude_doc) == "AGENTS.md":
            pass
        elif claude_doc.is_file() and am == "yes" and claude_doc.read_text().strip() == "@AGENTS.md":
            did.append("CLAUDE.md import replaced with a symlink to AGENTS.md")
            if go:
                trash = MIG / "trash" / stamp / path.strip("/")
                trash.mkdir(parents=True, exist_ok=True)
                shutil.move(claude_doc, trash / claude_doc.name)
                claude_doc.symlink_to("AGENTS.md")
        elif claude_doc.is_file() and claude_doc.read_text().startswith("@AGENTS.md\n"):
            pass  # imports AGENTS.md and adds Claude-only rules
        elif cm == "yes" and am == "yes":
            did.append("NEEDS-MERGE: has both CLAUDE.md and AGENTS.md")
        elif claude_doc.is_file() and claude_doc.read_text().strip() != "@AGENTS.md":
            did.append("CLAUDE.md -> AGENTS.md, relative symlink added")
            if go:
                bk = MIG / "backup" / stamp / path.strip("/").replace("/", "-")
                bk.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p / "CLAUDE.md", bk / "CLAUDE.md")
                tracked = git == "yes" and subprocess.run(
                    ["git", "-C", path, "ls-files", "--error-unmatch", "CLAUDE.md"], capture_output=True).returncode == 0
                if tracked:
                    subprocess.run(["git", "-C", path, "mv", "CLAUDE.md", "AGENTS.md"], check=True)
                else:
                    (p / "CLAUDE.md").rename(p / "AGENTS.md")
                claude_doc.symlink_to("AGENTS.md")
        if e:
            src = CLAUDE / "projects" / e / "memory"
            dst = p / ".agents" / "memory"
            if not src.is_symlink() and int(mem) and src.is_dir():
                if dst.exists():
                    did.append("NEEDS-MERGE: .agents/memory already exists")
                else:
                    did.append(f"memory ({mem} files) -> .agents/memory, symlink left")
                    if go:
                        shutil.copytree(src, MIG / "backup" / stamp / (e + "-memory"))
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        shutil.move(str(src), str(dst))
                        os.symlink(dst, src)
                        (dst / "local").mkdir(exist_ok=True)
                        if git == "yes":
                            gi = p / ".gitignore"
                            old = gi.read_text() if gi.exists() else ""
                            if ".agents/memory/local/" not in old:
                                gi.write_text(old + ("" if old.endswith("\n") or not old else "\n") + ".agents/memory/local/\n")
        if did:
            tag = "commit" if git == "yes" else "not-git"
            changed.append((tag, path, did))
    log(f"\n## {'APPLIED' if go else 'DRY RUN'} {stamp}")
    for tag, path, did in changed:
        print(f"[{tag}] {path}")
        log(f"- [{tag}] {path}")
        for d in did:
            print(f"    {d}")
            log(f"    - {d}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "scan":
        scan()
    elif cmd == "apply":
        apply("--go" in sys.argv)
    else:
        sys.exit(__doc__)
