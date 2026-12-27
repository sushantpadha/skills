#!/usr/bin/env python3
"""Extract sources to text with page or section marks, once.

Usage: extract.py ROOT WORKSPACE

ROOT is the folder that source paths are relative to. WORKSPACE/include.txt lists what to
index, one glob per line relative to ROOT. A line starting with "!" excludes. Without the
file, we index every PDF and HTML file under ROOT. Files in WORKSPACE/inbox always count.

PDF and HTML text goes to WORKSPACE/.cache/text/<path>.txt. Pages are marked "[p. 9]" and
HTML sections "[s. Heading]". Slide decks repeat a page while it builds up, so we keep the
last page of each build-up: "[p. 9, builds from 5]". Notes and code are read in place, by line.
A second run extracts only new and changed files. Needs poppler-utils.
"""
import hashlib
import json
import re
import statistics
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

PAGES = ThreadPoolExecutor()
LONG = 40_000  # words; above this we call a file a reference
VERSION = 2  # bump when the output format changes, to force re-extraction


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace").stdout


def words(page):
    # Drop slide counters such as "3/56", which differ on every page.
    return Counter(w for w in page.split() if not re.fullmatch(r"\d+(/\d*)?", w))


def last_of_builds(pages):
    """Return (first, last) 1-based page ranges, one per build-up."""
    counts, out, first = [words(p) for p in pages], [], 1
    for i, c in enumerate(counts):
        follows = i + 1 < len(counts) and c and sum((c - counts[i + 1]).values()) <= 1
        if not follows:
            out.append((first, i + 1))
            first = i + 2
    return out


def drawn_shapes(pdf, page):
    svg = run("pdftocairo", "-svg", "-f", str(page), "-l", str(page), str(pdf), "-")
    body = re.sub(r"<defs>.*?</defs>", "", svg, flags=re.S)
    # Pasted images can sit inside <defs>, so count them in the whole page.
    return len(re.findall(r"<path", body)) + 20 * len(re.findall(r"<image", svg))


def figure_pages(pdf, kept):
    """Flag pages that draw clearly more shapes than the deck's usual page."""
    shapes = list(PAGES.map(lambda p: drawn_shapes(pdf, p), kept))
    usual = statistics.median(shapes) if len(shapes) > 3 else 0
    return [p for p, n in zip(kept, shapes) if n >= usual + 5]


def extract_pdf(pdf):
    info = run("pdfinfo", str(pdf))
    size = re.search(r"Page size: +([\d.]+) x ([\d.]+)", info)
    slides = size and float(size[1]) > float(size[2])
    # -layout keeps slide tables readable, but it interleaves the columns of a paper.
    pages = run("pdftotext", *(["-layout"] if slides else []), str(pdf), "-").split("\f")[:-1]
    entry = {"kind": "pdf", "pages": len(pages)}
    # Scanned books and broken files have next to no text.
    if sum(len(p.split()) for p in pages) < 5 * max(len(pages), 1):
        return entry, None
    builds = last_of_builds(pages) if slides else [(n, n) for n in range(1, len(pages) + 1)]
    if slides:
        figures = figure_pages(pdf, [last for _, last in builds])
    else:
        # Papers and manuals caption their figures. Rendering each page to look takes minutes.
        figures = [n for n, p in enumerate(pages, 1) if re.search(r"^\s*(Figure|Fig\.) ?\d+[\d.-]*[:.] ", p, flags=re.M)]
    chunks = []
    for first, last in builds:
        mark = f"p. {last}" + (f", builds from {first}" if first < last else "")
        mark += ", figure" if last in figures else ""
        text = re.sub(r" {3,}", "   ", pages[last - 1])
        chunks.append(f"[{mark}]\n" + re.sub(r"\n\s*\n+", "\n", text).strip("\n"))
    return entry | {"kept": len(builds), "figures": figures}, "\n\n".join(chunks) + "\n"


class Page(HTMLParser):
    """Collect the readable text of a page, split at its headings."""

    SKIP = {"script", "style", "nav", "footer", "noscript", "svg", "template", "head"}
    BLOCK = {"p", "div", "li", "tr", "pre", "br", "table", "ul", "ol", "dt", "dd", "section", "article"}

    def __init__(self):
        super().__init__()
        self.skip, self.heading, self.out, self.sections = 0, None, [], []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif re.fullmatch("h[1-4]", tag):
            self.heading = []
        elif tag in self.BLOCK:
            self.out.append("\n")
        elif tag in ("td", "th"):
            self.out.append(" | ")
        elif tag == "img" and not self.skip:
            alt = dict(attrs).get("alt")
            self.out.append(f" [image: {alt}] " if alt else "")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif re.fullmatch("h[1-4]", tag) and self.heading is not None:
            title = " ".join("".join(self.heading).split()).rstrip("#\u00b6 ")
            if title:
                self.sections.append(title)
                self.out.append(f"\n\n[s. {title}]\n")
            self.heading = None

    def handle_data(self, data):
        if not self.skip:
            (self.out if self.heading is None else self.heading).append(data)


def extract_html(path):
    page = Page()
    page.feed(path.read_text(errors="replace"))
    lines = [" ".join(line.split()) for line in "".join(page.out).splitlines()]
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"
    return {"kind": "html", "sections": page.sections}, text


def extract(path, rel, out):
    kind = path.suffix.lower()
    if kind == ".pdf":
        entry, text = extract_pdf(path)
    elif kind in (".html", ".htm"):
        entry, text = extract_html(path)
    else:
        text = path.read_text(errors="replace")
        return {"kind": "file", "lines": len(text.splitlines()), "words": len(text.split()), "text": None}
    if text is None:
        return entry | {"text": None, "words": 0}
    target = out / "text" / (rel + ".txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    return entry | {"text": f"text/{rel}.txt", "words": len(text.split())}


def sources(root, workspace):
    include = workspace / "include.txt"
    lines = include.read_text().splitlines() if include.exists() else ["**/*.pdf", "**/*.html"]
    lines = [x.strip() for x in lines if x.strip() and not x.startswith("#")]
    found = set()
    for pattern in (x for x in lines if not x.startswith("!")):
        hits = {p for p in root.glob(pattern) if p.is_file()}
        if not hits:
            print(f"warning   {pattern} matches nothing")
        found |= hits
    for pattern in (x[1:] for x in lines if x.startswith("!")):
        found -= set(root.glob(pattern))
    # Dot folders are how the owner hides material from us.
    found = {p for p in found if workspace not in p.parents
             and not any(part.startswith(".") for part in p.relative_to(root).parts)}
    inbox = workspace / "inbox"
    return sorted(found | {p for p in inbox.rglob("*") if p.is_file()
                           and not any(part.startswith(".") for part in p.relative_to(inbox).parts)})


def describe(e):
    if e["kind"] == "pdf" and e["text"] is None:
        return f"{e['pages']} pages, no text layer"
    size = {"pdf": lambda: f"{e['pages']} pages, {e['kept']} kept", "html": lambda: f"{len(e['sections'])} sections",
            "file": lambda: f"{e['lines']} lines, read in place"}[e["kind"]]()
    size += f", {e['words']} words"
    if e["kind"] == "pdf" and e["words"] < 20 * e.get("kept", e["pages"]):
        size += ", mostly images, so read it as a scan"
    if e.get("figures") and e["words"] <= LONG:
        size += f", figures {e['figures']}"
    return size + (", REFERENCE" if e["words"] > LONG else "")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    root, workspace = (Path(a).resolve() for a in sys.argv[1:])
    if root not in workspace.parents:
        sys.exit("WORKSPACE must be inside ROOT")
    out = workspace / ".cache"
    out.mkdir(parents=True, exist_ok=True)
    (out / ".gitignore").write_text("*\n")
    manifest_path = out / "manifest.json"
    old = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    before, now, states, todo = old.get("files", {}), {}, {}, []
    for path in sources(root, workspace):
        rel = str(path.relative_to(root))
        digest = f"{VERSION}:" + hashlib.sha256(path.read_bytes()).hexdigest()
        prev = before.get(rel)
        if prev and prev["hash"] == digest and (prev["text"] is None or (out / prev["text"]).exists()):
            now[rel], states[rel] = prev, "unchanged"
            continue
        todo.append((path, rel, digest))
        states[rel] = "changed" if prev else "new"
    with ThreadPoolExecutor(8) as pool:
        results = pool.map(lambda t: {"hash": t[2]} | extract(t[0], t[1], out), todo)
        now.update({rel: r for (_, rel, _), r in zip(todo, results)})
    for rel in before.keys() - now.keys():
        states[rel] = "removed"
    manifest_path.write_text(json.dumps({"root": str(root), "files": now}, indent=1))
    for rel, state in sorted(states.items()):
        print(f"{state:9} {rel}" + (f": {describe(now[rel])}" if rel in now else ""))
    print(f"text in {out / 'text'}")


if __name__ == "__main__":
    main()
