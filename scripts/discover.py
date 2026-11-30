#!/usr/bin/env python3
"""List Herdr projects that are not in the catalog yet.

Sources, in order of signal:
  plugins  herdr.dev TUI marketplace index (GitHub topic:herdr-plugin, manifest-validated)
  gallery  herdr.dev/gallery layouts and mods for the Herdr app
  topics   GitHub search on topic:herdr, herdr-layout, herdr-mod, herdr-app, herdr-core, hc (needs `gh`)
  code     GitHub code search for hc/herdr-core/herdr-app/OSC 7501 signals (needs `gh`)

Skips repos already in catalog/*.md or listed in scripts/skipped.txt.
Classifies candidates with scripts/era.py and writes .tmp/candidates.json (gitignored).
Usage: python3 scripts/discover.py [--no-github] [--no-code] [--since YYYY-MM-DD] [--era all|new]
"""
import argparse
import html
import json
import re
import subprocess
import time
import urllib.request
from collections import Counter
from pathlib import Path

import era

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = "https://assets.herdr.dev/plugins/index.json"
GALLERY = "https://herdr.dev/gallery/"
TOPICS = ["herdr", "herdr-layout", "herdr-mod", "herdr-app", "herdr-core", "hc"]
CODE_QUERIES = [
    "HC_TERMINAL_ID",
    '"hc send"',
    '"herdr-core"',
    '"herdr-app do"',
    '"OSC 7501"',
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "awesome-herdr-discover"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode()


def listed():
    text = "\n".join(f.read_text() for f in (ROOT / "catalog").glob("*.md")).lower()
    skipped = (ROOT / "scripts" / "skipped.txt").read_text().lower().split("\n")
    return set(re.findall(r"github\.com/([^/)\s]+/[^/)#\s]+)", text)) | {
        line.split()[0] for line in skipped if line.strip() and not line.startswith("#")
    }


def from_plugins():
    for p in json.loads(get(PLUGINS))["plugins"]:
        m = (p.get("manifests") or [{}])[0]
        yield {
            "repo": p["fullName"], "source": "plugins", "product": "herdr-tui",
            "stars": p.get("stars", 0), "updated": p.get("pushedAt", ""),
            "name": m.get("name", p["name"]),
            "blurb": p.get("description") or m.get("description") or "",
        }


def from_gallery():
    page = get(GALLERY)
    for card in re.findall(r'<div class="card"[^>]*>', page):
        a = dict(re.findall(r'data-([a-z]+)="([^"]*)"', card))
        m = re.match(r"https://github\.com/([^/]+/[^/]+)", a.get("gh", ""))
        if not m:
            continue
        yield {
            "repo": m.group(1), "source": "gallery", "product": "herdr-app",
            "kind": a.get("type", "").rstrip("s"), "path": a.get("gh"),
            "stars": int(a.get("stars") or 0), "updated": a.get("updated", ""),
            "name": html.unescape(a.get("name", "")), "blurb": html.unescape(a.get("blurb", "")),
        }


def from_topics():
    for topic in TOPICS:
        out = subprocess.run(
            ["gh", "search", "repos", f"--topic={topic}", "--limit", "1000",
             "--json", "fullName,stargazersCount,pushedAt,description"],
            capture_output=True, text=True, timeout=300, check=True,
        ).stdout
        for r in json.loads(out):
            yield {
                "repo": r["fullName"], "source": f"topic:{topic}", "product": "unclear",
                "stars": r["stargazersCount"], "updated": r["pushedAt"],
                "name": r["fullName"].split("/")[1], "blurb": r.get("description") or "",
            }


def from_code():
    for idx, q in enumerate(CODE_QUERIES):
        if idx > 0:
            time.sleep(7)
        res = subprocess.run(
            ["gh", "search", "code", q, "--limit", "100", "--json", "repository"],
            capture_output=True, text=True, timeout=120,
        )
        if res.returncode != 0:
            print(f"code search {q} failed: {res.stderr.strip()[:200]}")
            continue
        seen = set()
        for item in json.loads(res.stdout or "[]"):
            repo_obj = item.get("repository") or {}
            full = repo_obj.get("nameWithOwner") or ""
            if not full or full.lower() in seen:
                continue
            seen.add(full.lower())
            yield {
                "repo": full, "source": f"code:{q}", "product": "herdr-core",
                "stars": 0, "updated": "",
                "name": full.split("/")[1], "blurb": "",
            }


def main():
    ap = argparse.ArgumentParser(description="Discover new Herdr ecosystem repositories.")
    ap.add_argument("--no-github", action="store_true", help="Skip GitHub topic and code searches")
    ap.add_argument("--no-code", action="store_true", help="Skip GitHub code search")
    ap.add_argument("--since", default="", help="Only keep repos pushed on/after YYYY-MM-DD")
    ap.add_argument("--era", choices=("all", "new"), default="all", help="Filter by era (new drops legacy/missing)")
    args = ap.parse_args()

    have = listed()
    sources = [from_plugins, from_gallery]
    if not args.no_github:
        sources.append(from_topics)
        if not args.no_code:
            sources.append(from_code)

    found = {}
    for source in sources:
        n = 0
        for c in source():
            key = c["repo"].lower()
            if key in have or (c["updated"] and args.since and c["updated"] < args.since):
                continue
            n += 1
            if key in found:  # keep the first, richer source; remember the others
                found[key].setdefault("also", []).append(c["source"])
            else:
                found[key] = c
        print(f"{source.__name__[5:]}: {n} not in the catalog")

    if found:
        print(f"Classifying {len(found)} candidates with era.py...")
        meta_map = era.fetch(list(found.keys()))
        kept = {}
        for key, c in found.items():
            meta = meta_map.get(key)
            if meta:
                c["stars"] = meta.get("stars", c["stars"])
                if not c["updated"]:
                    c["updated"] = meta.get("pushedAt") or ""
            if args.since and c["updated"] and c["updated"] < args.since:
                continue
            e, reason, evidence, _ = era.classify(meta)
            c["era"] = e
            c["era_reason"] = reason
            c["evidence"] = evidence
            if args.era == "new" and e in ("legacy", "missing"):
                continue
            kept[key] = c
        found = kept

    era_counts = Counter(c.get("era", "unclear") for c in found.values())
    print("Eras:", dict(era_counts))

    rows = sorted(found.values(), key=lambda c: (-c["stars"], c["repo"].lower()))
    (ROOT / ".tmp").mkdir(exist_ok=True)
    (ROOT / ".tmp" / "candidates.json").write_text(json.dumps(rows, indent=1))
    print(f"{len(rows)} unique candidates -> .tmp/candidates.json")


if __name__ == "__main__":
    main()
