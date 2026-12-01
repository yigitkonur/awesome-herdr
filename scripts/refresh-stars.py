#!/usr/bin/env python3
"""Refresh GitHub stars for every catalog row, update renamed repo URLs, drop archived
or deleted repos, and re-sort each table by stars (the official subcategory keeps its order).

Removed repos are appended to scripts/skipped.txt (lowercased) so discover.py does not bring
them back. Run scripts/era.py --reuse and scripts/sync-counts.py afterwards. Needs `gh` (GraphQL).
Usage: python3 scripts/refresh-stars.py [--dry-run]
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROW = re.compile(r"^\| \[\*\*(.+?)\*\*\]\((\S+?)\) \|(?: ([\d,]+|—) \|)? (.*) \|$")
HEADER = ["| Project | Stars | What it does |", "|---|--:|---|"]
KEEP_ORDER = {"Official Herdr projects and skill", "Official Herdr v1 projects and skill"}


def key(url):
    m = re.match(r"https://github\.com/([^/\s)]+)/([^/\s)#?]+)", url)
    return f"{m.group(1)}/{m.group(2)}".lower().removesuffix(".git") if m else None


def fetch(keys):
    out = {}
    keys = sorted(keys)
    for i in range(0, len(keys), 60):
        chunk = keys[i:i + 60]
        q = "query{" + "".join(
            f'r{j}:repository(owner:{json.dumps(k.split("/")[0])},name:{json.dumps(k.split("/")[1])})'
            "{nameWithOwner stargazerCount isArchived}" for j, k in enumerate(chunk)
        ) + "}"
        body = {}
        delay = 5
        for attempt in range(4):
            res = subprocess.run(["gh", "api", "graphql", "-f", f"query={q}"], capture_output=True, text=True, timeout=120)
            try:
                body = json.loads(res.stdout or "{}")
            except json.JSONDecodeError:
                body = {}
            err_str = (res.stderr or "") + " " + json.dumps(body.get("errors", []))
            transient = any(t in err_str.lower() for t in ("rate limit", "secondary rate", "403", "502", "503", "504", "timeout"))
            if "data" in body and body["data"] is not None and not transient:
                break
            if attempt == 3:
                sys.exit(f"GraphQL failed: {err_str[:400]}")
            time.sleep(delay)
            delay *= 2

        not_found = {
            e["path"][0]
            for e in (body.get("errors") or [])
            if e.get("type") == "NOT_FOUND" and e.get("path")
        }
        other_err = {
            e["path"][0]
            for e in (body.get("errors") or [])
            if e.get("type") != "NOT_FOUND" and e.get("path")
        }
        for j, k in enumerate(chunk):
            alias = f"r{j}"
            val = body["data"].get(alias)
            if val is None and alias in other_err and alias not in not_found:
                sys.exit(f"Transient GraphQL error on {k}; aborting without deleting live repos.")
            out[k] = val
    return out


files = sorted((ROOT / "catalog").glob("[0-9][0-9]-*.md")) + sorted((ROOT / "catalog" / "v1").glob("[0-9][0-9]-*.md"))
texts = {f: f.read_text().split("\n") for f in files}
meta = fetch({k for lines in texts.values() for l in lines if (m := ROW.match(l)) and (k := key(m.group(2)))})

removed = []
renamed = []
for f, lines in texts.items():
    out, sub, table = [], None, []

    def flush():
        if table and sub not in KEEP_ORDER:
            table.sort(key=lambda r: -r[0])
        out.extend(r[1] for r in table)
        table.clear()

    for l in lines:
        m = ROW.match(l)
        if not m:
            flush()
            if l.startswith("### "):
                sub = l[4:]
            if l == "| Project | What it does |":
                l = HEADER[0]
            elif l == "|---|---|" and out and out[-1] == HEADER[0]:
                l = HEADER[1]
            out.append(l)
            continue
        label, url, _, desc = m.groups()
        k = key(url)
        info = meta.get(k) if k else {"stargazerCount": None, "isArchived": False, "nameWithOwner": None}
        if k and (info is None or info["isArchived"]):
            removed.append((k, "repository is archived" if info else "repository returns 404"))
            continue
        canonical = info.get("nameWithOwner")
        if k and canonical and canonical.lower() != k:
            old_prefix = f"https://github.com/{k}"
            idx_url = url.lower().find(old_prefix)
            if idx_url == 0:
                url = f"https://github.com/{canonical}" + url[len(old_prefix):]
            if label.lower().startswith(k):
                label = canonical + label[len(k):]
            renamed.append((k, canonical))
        stars = info["stargazerCount"]
        sort_val = -1 if stars is None else stars
        table.append((sort_val, f"| [**{label}**]({url}) | {'—' if stars is None else f'{stars:,}'} | {desc} |"))
    flush()
    texts[f] = out

print(f"{len(meta)} repos checked, {len(removed)} removed, {len(renamed)} renamed")
for k, why in removed:
    print(f"  {why}: {k}")
for old, new in renamed:
    print(f"  renamed: {old} -> {new}")
if "--dry-run" in sys.argv:
    sys.exit(0)
for f, lines in texts.items():
    f.write_text("\n".join(lines))
if removed:
    sk = ROOT / "scripts" / "skipped.txt"
    have = {l.split()[0].lower() for l in sk.read_text().split("\n") if l.strip() and not l.startswith("#")}
    add = [f"{k}  # {why}" for k, why in dict(removed).items() if k.lower() not in have]
    if add:
        sk.write_text(sk.read_text().rstrip("\n") + "\n" + "\n".join(add) + "\n")
