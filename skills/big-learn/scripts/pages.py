#!/usr/bin/env python3
"""Find pages by what they show, for scans and other PDFs that grep can't read.

Usage: pages.py index WORKSPACE [PDF ...]   PDF as listed in .cache/manifest.json
       pages.py find  WORKSPACE QUERY [-n 5]

"index" renders the pages and embeds them as images with Omafind. By default it takes every
PDF with little or no text. Expect about a second a page on the CPU. An interrupted run
continues where it stopped. The index is private to the workspace, in .cache/. Needs
poppler-utils and omafind with its vision model.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

STEP = 20  # pages per pdftoppm call


def omafind(cache, *args):
    home = cache / "omafind"
    home.mkdir(exist_ok=True)
    (home / "config.toml").write_text(
        f"roots = [{json.dumps(str(cache / 'pages'))}]\nexclude = []\ninclude_hidden = true\n"
        'respect_gitignore = false\n[indexing]\non_battery = "full"\nthumbnails = false\n[search]\nimage_margin = -1.0\n')
    # Omafind reads these, so the user's own index and service are left alone.
    env = os.environ | {"OMAFIND_CONFIG": str(home / "config.toml"), "OMAFIND_DB": str(home / "index.sqlite"),
                        "OMAFIND_SOCKET": str(home / "socket")}
    return subprocess.run(["omafind", *args], env=env, capture_output=True, text=True)


def folder(entry):
    return entry["hash"].split(":")[-1][:12]


def index(cache, root, files, names):
    pages = cache / "pages"
    pages.mkdir(exist_ok=True)
    for name in names:
        if files.get(name, {}).get("kind") != "pdf":
            sys.exit(f"{name} is not a PDF in the manifest. Run extract.py first.")
    names = names or [n for n, e in files.items()
                      if e.get("kind") == "pdf" and e["words"] < 20 * e.get("kept", e["pages"])]
    current = {folder(e) for e in files.values()}
    for old in pages.iterdir():
        if old.name not in current:
            shutil.rmtree(old)
    jobs = []
    for name in names:
        out, total = pages / folder(files[name]), files[name]["pages"]
        out.mkdir(exist_ok=True)
        done = {int(p.stem.split("-")[1]) for p in out.glob("*.jpg")}
        jobs += [(name, first, out) for first in range(1, total + 1, STEP)
                 if not done >= set(range(first, min(first + STEP, total + 1)))]

    def render(job):
        name, first, out = job
        subprocess.run(["pdftoppm", "-jpeg", "-scale-to", "1000", "-f", str(first), "-l", str(first + STEP - 1),
                        str(root / name), str(out / "p")], check=True, capture_output=True)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(render, jobs))
    count = len(list(pages.glob("*/*.jpg")))
    if not count:
        sys.exit("nothing to index: every PDF has text. Name one to index it anyway.")
    r = omafind(cache, "index")
    if r.returncode:
        sys.exit(f"omafind failed: {r.stderr[-500:]}")
    print(f"{count} pages indexed")


def find(cache, files, query, limit):
    if not (cache / "omafind/index.sqlite").exists():
        sys.exit("no page index yet. Run pages.py index WORKSPACE.")
    # Omafind's own order and cut-off suit photos and drop good pages, so we rank by similarity.
    r = omafind(cache, "search", "--no-daemon", "--deep", "--json", "-n", "100000", f"kind:image {query}")
    if r.returncode:
        sys.exit(f"omafind failed: {r.stderr[-500:]}")
    names = {folder(e): n for n, e in files.items()}
    hits = [(h.get("sim", 0), Path(h["path"])) for line in r.stdout.splitlines()
            for group in json.loads(line).get("groups", []) for h in group["hits"]]
    for sim, path in sorted(hits, reverse=True)[:limit]:
        if name := names.get(path.parent.name):
            print(f"{name} p. {int(re.search(r'([0-9]+)$', path.stem)[1])}  ({sim:.2f})  {path}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["index", "find"])
    p.add_argument("workspace", type=Path)
    p.add_argument("words", nargs="*")
    p.add_argument("-n", type=int, default=5)
    args = p.parse_args()
    if not shutil.which("omafind"):
        sys.exit("omafind isn't installed. Look at the pages directly.")
    cache = args.workspace.resolve() / ".cache"
    if not (cache / "manifest.json").exists():
        sys.exit("no .cache/manifest.json. Run extract.py first.")
    manifest = json.loads((cache / "manifest.json").read_text())
    if args.command == "find":
        find(cache, manifest["files"], " ".join(args.words) or p.error("find needs a query"), args.n)
    else:
        index(cache, Path(manifest["root"]), manifest["files"], args.words)


if __name__ == "__main__":
    main()
