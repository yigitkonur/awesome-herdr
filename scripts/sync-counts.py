#!/usr/bin/env python3
"""Rebuild the catalog counts and the README from catalog/*.md and catalog/v1/*.md.

catalog/NN-*.md hold the Herdr v2 tables; catalog/v1/NN-*.md hold the frozen Herdr v1 (TUI)
tables. Edit those files, never the README tables. This script recounts every table, rewrites
each catalog file's index and counts, regenerates the README between "## Contents" and
"## Resources" plus the collapsed Herdr v1 block at the bottom, and checks file sizes (< 500 KB)
and duplicate repo links.

Usage: python3 scripts/sync-counts.py [--check]
--check exits 1 if anything is stale, duplicated, or over 500 KB, without writing.
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOP = 10
MAX_BYTES = 500 * 1024
ROW = re.compile(r"^\| \[\*\*.+?\*\*\]\((\S+?)\) \| .* \|$")
V1_START = "<!-- herdr-v1:start -->"
V1_END = "<!-- herdr-v1:end -->"
slug = lambda t: re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")
plural = lambda n: f"{n} project" if n == 1 else f"{n} projects"


def parse(path):
    dom, sub = None, None
    for line in path.read_text().split("\n"):
        if m := re.match(r"^## (\d+)\. (.+)$", line):
            dom = {"n": int(m.group(1)), "title": m.group(2), "blurb": "", "note": None, "subs": [], "file": path.name}
            sub = None
        elif line.startswith("### ") and dom:
            sub = {"title": line[4:], "blurb": "", "note": None, "rows": []}
            dom["subs"].append(sub)
        elif dom and (m := re.match(r"^\*\d+ projects?\. (.*)\*$", line)):
            (sub or dom)["blurb"] = m.group(1).rstrip(".")
        elif dom and line.startswith("> "):
            (sub or dom)["note"] = line[2:]
        elif dom and sub and ROW.match(line):
            sub["rows"].append(line)
    return dom


def block(d, rows_for, more=None):
    total = sum(len(s["rows"]) for s in d["subs"])
    out = [f"## {d['n']}. {d['title']}", "", f"*{plural(total)}. {d['blurb']}.*", ""]
    if more:
        out = out[:2] + [more, ""]
    if d["note"]:
        out += [f"> {d['note']}", ""]
    for s in d["subs"]:
        n = len(s["rows"])
        out += [f"### {s['title']}", "", f"*{plural(n)}. {s['blurb']}.*", ""]
        if s["note"]:
            out += [f"> {s['note']}", ""]
        out += ["| Project | Stars | What it does |", "|---|--:|---|"] + rows_for(s) + [""]
        if n > len(rows_for(s)):
            out += [f"**[All {n} projects →](catalog/{d['file']}#{slug(s['title'])})**", ""]
    return out, total


def render_v2_file(d):
    body, _ = block(d, lambda s: s["rows"])
    index = [f"- [{s['title']} ({len(s['rows'])})](#{slug(s['title'])})" for s in d["subs"]]
    footer = [
        "---",
        "",
        "Looking for Herdr v1 (TUI) plugins? They are kept separately in [catalog/v1/](v1/) and listed at the bottom of the [README](../README.md#herdr-v1-tui-plugins).",
    ]
    return "\n".join(
        [
            f"# Awesome Herdr: {d['title']}",
            "",
            f"The full list for domain {d['n']} of [Awesome Herdr](../README.md#{slug(str(d['n']) + '. ' + d['title'])}), ordered by GitHub stars.",
            "",
        ]
        + index
        + ["", "---", ""]
        + body
        + footer
    ).rstrip("\n") + "\n"


def render_v1_file(d):
    body, _ = block(d, lambda s: s["rows"])
    index = [f"- [{s['title']} ({len(s['rows'])})](#{slug(s['title'])})" for s in d["subs"]]
    intro = (
        f"Herdr v1 (TUI) projects for domain {d['n']}, ordered by GitHub stars. "
        "They target the older `herdr` terminal app and its plugin and socket API, "
        "and do not work with herdr-core (`hc`) or the Herdr app. This list is frozen. "
        "[Back to the README](../../README.md#herdr-v1-tui-plugins)."
    )
    return "\n".join(
        [f"# Awesome Herdr v1 (TUI): {d['title']}", "", intro, ""]
        + index
        + ["", "---", ""]
        + body
    ).rstrip("\n") + "\n"


def render_v1_readme_block(v1_domains):
    v1_total = sum(len(s["rows"]) for d in v1_domains for s in d["subs"])
    v1_subs = sum(len(d["subs"]) for d in v1_domains)
    lines = [
        V1_START,
        "",
        "---",
        "",
        "## Herdr v1 (TUI) plugins",
        "",
        f"*{plural(v1_total)} in {v1_subs} subcategories for Herdr TUI (`herdr` 0.9.x). They do not work with herdr-core (`hc`) or the Herdr app, and the list is frozen.*",
        "",
        "<details>",
        "<summary>Show the Herdr v1 (TUI) catalog</summary>",
        "",
    ]
    for d in v1_domains:
        dt = sum(len(s["rows"]) for s in d["subs"])
        lines.append(f"**[{d['n']}. {d['title']} ({dt})](catalog/v1/{d['file']})**")
        lines.append("")
        for s in d["subs"]:
            lines.append(f"- [{s['title']} ({len(s['rows'])})](catalog/v1/{d['file']}#{slug(s['title'])})")
        lines.append("")
    lines.extend(["</details>", "", V1_END])
    return "\n".join(lines)


v2_files = sorted((ROOT / "catalog").glob("[0-9][0-9]-*.md"))
v1_files = sorted((ROOT / "catalog" / "v1").glob("[0-9][0-9]-*.md"))
v2_domains = [parse(f) for f in v2_files]
v1_domains = [parse(f) for f in v1_files]

new_files = {}
for f, d in zip(v2_files, v2_domains):
    new_files[f] = render_v2_file(d)
for f, d in zip(v1_files, v1_domains):
    new_files[f] = render_v1_file(d)

readme = (ROOT / "README.md").read_text()
head, foot = readme[: readme.index("## Contents")], readme[readme.index("## Resources"):]
toc, body = ["## Contents", ""], []
stars_of = lambda r: int(m.group(1).replace(",", "")) if (m := re.search(r"\) \| ([\d,]+) \| ", r)) else 0

for d in v2_domains:
    total = sum(len(s["rows"]) for s in d["subs"])
    cat = f"catalog/{d['file']}"
    toc.append(f"{d['n']}. [{d['title']} ({total})](#{slug(str(d['n']) + '. ' + d['title'])})")
    toc += [f"   - [{s['title']} ({len(s['rows'])})]({cat}#{slug(s['title'])})" for s in d["subs"]]
    top = sorted((r for s in d["subs"] for r in s["rows"]), key=lambda r: -stars_of(r))[:TOP]
    body += [
        "---",
        "",
        f"## {d['n']}. {d['title']}",
        "",
        f"*{plural(total)} in {len(d['subs'])} subcategories. {d['blurb']}.* The {TOP} most-starred are below; browse every subcategory in [{cat}]({cat}).",
        "",
    ]
    if d["note"]:
        body += [f"> {d['note']}", ""]
    body += ["| Project | Stars | What it does |", "|---|--:|---|"] + top + ["", f"**[All {total} projects in {len(d['subs'])} subcategories →]({cat})**", ""]

v1_total = sum(len(s["rows"]) for d in v1_domains for s in d["subs"])
n_idx = len(v2_domains) + 1
if v1_domains:
    toc.append(f"{n_idx}. [Herdr v1 (TUI) plugins ({v1_total})](#herdr-v1-tui-plugins)")
    n_idx += 1
toc += [f"{n_idx}. [Resources](#resources)", f"{n_idx + 1}. [Reference](#reference)", ""]

if V1_START in foot and V1_END in foot:
    foot = foot[: foot.index(V1_START)].rstrip("\n")
foot = foot.rstrip("\n") + "\n"
if v1_domains:
    foot += "\n" + render_v1_readme_block(v1_domains) + "\n"

new_readme = head + "\n".join(toc + body + ["---", "", ""]) + foot

all_domains = v2_domains + v1_domains
links = [ROW.match(r).group(1).lower().rstrip("/") for d in all_domains for s in d["subs"] for r in s["rows"]]
dups = [u for u, c in Counter(links).items() if c > 1]
for u in dups:
    print(f"duplicate: {u}")

oversized = [str(f.relative_to(ROOT)) for f, t in new_files.items() if len(t.encode()) > MAX_BYTES]
for o in oversized:
    print(f"oversized (>500 KB): {o}")

stale = [str(f.relative_to(ROOT)) for f, t in new_files.items() if f.read_text() != t] + (["README.md"] if readme != new_readme else [])
v2_total = sum(len(s["rows"]) for d in v2_domains for s in d["subs"])
print(f"v2: {v2_total} projects in {sum(len(d['subs']) for d in v2_domains)} subcategories across {len(v2_domains)} files; v1: {v1_total} projects across {len(v1_domains)} files; README {len(new_readme.encode()) // 1024} KB")

if "--check" in sys.argv:
    print("stale: " + ", ".join(stale) if stale else "counts ok")
    sys.exit(1 if stale or dups or oversized else 0)

for f, t in new_files.items():
    f.write_text(t)
(ROOT / "README.md").write_text(new_readme)
