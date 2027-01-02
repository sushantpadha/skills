#!/usr/bin/env python3
"""Track review batches and save short reflections under XDG_STATE_HOME."""

import argparse
import os
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def sessions():
    home = Path.home()
    codex = Path(os.getenv("CODEX_HOME") or home / ".codex")
    claude = Path(os.getenv("CLAUDE_CONFIG_DIR") or home / ".claude")
    for root in (codex / "sessions", codex / "archived_sessions", claude / "projects"):
        if not root.is_dir():
            print(f"Unavailable: {root}", file=sys.stderr)
            continue
        for path in root.rglob("*.jsonl"):
            if "subagents" not in path.parts:
                yield path, ""


def sources(paths, include_sessions):
    if include_sessions:
        yield from sessions()
    for path in paths:
        if not path.exists():
            print(f"Unavailable: {path}", file=sys.stderr)
            continue
        if path.is_file():
            yield path, ""
        elif (path / ".git").exists():
            log = subprocess.check_output(
                ["git", "-C", str(path), "log", "--all", "--format=%H"], text=True
            )
            for commit in log.splitlines():
                yield path, commit
            for name in ("sessions.md", "attempts.md", "sessions-aigen.md", "attempts-aigen.md"):
                if (file := path / "learn" / name).is_file():
                    yield file, ""
        else:
            raise SystemExit(f"Pass a Git root or individual file: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", default="personal", help="Separate review history")
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("scan", help="Index local sessions and optional repos or files")
    scan.add_argument("paths", nargs="*", type=Path)
    pending = commands.add_parser("pending", help="List the next 30 items")
    pending.add_argument("--after", type=int, default=0)
    show = commands.add_parser("show", help="Look up evidence IDs")
    show.add_argument("ids", nargs="+", type=int)
    note = commands.add_parser("note", help="Read a batch observation from stdin")
    note.add_argument("ids", nargs="+", type=int)
    history = commands.add_parser("history", help="Show notes and the last report path")
    history.add_argument("--all", action="store_true")
    commands.add_parser("report", help="Save up to 500 words from stdin")
    args = parser.parse_args()

    if not args.scope.replace("-", "").isalnum():
        parser.error("Use letters, digits or hyphens for the scope.")
    os.umask(0o077)
    state = Path(os.getenv("XDG_STATE_HOME") or Path.home() / ".local/state") / "big-reflect" / args.scope
    state.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(state / "index.sqlite")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS roots(path TEXT PRIMARY KEY);
        CREATE TABLE IF NOT EXISTS items(
            id INTEGER PRIMARY KEY, path TEXT, revision TEXT, stamp TEXT,
            reviewed TEXT, UNIQUE(path, revision));
        CREATE TABLE IF NOT EXISTS notes(
            ids TEXT, observation TEXT, report TEXT);
    """)
    with db:
        if args.command == "scan":
            for path in args.paths:
                db.execute("INSERT OR IGNORE INTO roots VALUES(?)", (str(path.expanduser().resolve(strict=True)),))
            paths = [Path(row[0]) for row in db.execute("SELECT path FROM roots")]
            for path, revision in sources(paths, args.scope == "personal"):
                stamp = revision or str(path.stat().st_mtime_ns)
                db.execute("""INSERT INTO items(path, revision, stamp) VALUES(?,?,?)
                    ON CONFLICT(path, revision) DO UPDATE SET stamp=excluded.stamp""",
                           (str(path), revision, stamp))
        if args.command in ("scan", "pending"):
            pending = "FROM items WHERE reviewed IS NOT stamp"
            print(db.execute("SELECT count(*) " + pending).fetchone()[0], "pending")
            query = "SELECT id,path,revision,reviewed " + pending + " AND id>? ORDER BY id LIMIT 30"
            for row in db.execute(query, (getattr(args, "after", 0),)):
                print(*row[:3], "updated" if row[3] else "")
        elif args.command == "show":
            for item in args.ids:
                row = db.execute("SELECT path,revision FROM items WHERE id=?", (item,)).fetchone()
                if not row:
                    raise SystemExit(f"Unknown item: {item}")
                print(item, *row)
        elif args.command == "history":
            print("Last report:", max(state.glob("[0-9]*.md"), default="none"))
            query = "SELECT ids,observation,coalesce(report,'') FROM notes"
            for row in db.execute(query if args.all else query + " WHERE report IS NULL"):
                print(*row)
        else:
            text = sys.stdin.read().strip()
            if not text:
                raise SystemExit("Supply text on stdin.")
            if args.command == "note":
                for item in args.ids:
                    result = db.execute("""UPDATE items SET reviewed=stamp
                        WHERE id=? AND reviewed IS NOT stamp""", (item,))
                    if not result.rowcount:
                        raise SystemExit(f"Unknown or already reviewed: {item}")
                db.execute("INSERT INTO notes VALUES(?,?,NULL)", (" ".join(map(str, args.ids)), text))
            else:
                if len(text.split()) > 500:
                    raise SystemExit("Report exceeds 500 words.")
                path = state / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ.md")
                with path.open("x") as report:
                    report.write(text + "\n")
                db.execute("UPDATE notes SET report=? WHERE report IS NULL", (path.name,))
                print(path)


if __name__ == "__main__":
    main()
