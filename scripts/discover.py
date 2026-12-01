#!/usr/bin/env python3
"""List Herdr projects that are not in the catalog yet.

Sources, in order of signal:
  plugins  herdr.dev TUI marketplace index (GitHub topic:herdr-plugin, manifest-validated)
  gallery  assets.herdr.dev live hourly JSON feeds (layouts/index.json & mods/index.json)
  topics   GitHub search on topic:herdr, herdr-layout, herdr-mod, herdr-app, herdr-core, hc (sharded)
  code     GitHub code search for hc/herdr-core/herdr-app signals (needs `gh`)

Skips repos already in catalog/**/*.md or listed in scripts/skipped.txt (including renamed aliases).
Classifies candidates with scripts/era.py and writes .tmp/candidates.json (gitignored).
Usage: python3 scripts/discover.py [--no-github] [--no-code] [--since YYYY-MM-DD] [--era all|v2]
"""
import argparse
import json
import re
import subprocess
import time
import urllib.request
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

import era

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = "https://assets.herdr.dev/plugins/index.json"
GALLERY_FEEDS = {
    "layout": "https://assets.herdr.dev/layouts/index.json",
    "mod": "https://assets.herdr.dev/mods/index.json",
}
TOPICS = ["herdr", "herdr-layout", "herdr-mod", "herdr-app", "herdr-core", "hc"]
CODE_QUERIES = [
    "HC_TERMINAL_ID",
    '"hc send"',
    '"herdr-core"',
    '"herdr-app do"',
    '"OSC 7501"',
    '"OSC 7577"',
    '"link_handlers" herdr-app',
    '"handleLink" herdr',
    '"AGENTS.local.md" herdr-app',
    '"hc connect"',
    '"herdr-core/templates"',
]


def get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "awesome-herdr-discover"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode()


def listed() -> set[str]:
    text = "\n".join(f.read_text() for f in (ROOT / "catalog").rglob("*.md"))
    keys = set()
    for url in re.findall(r"https://github\.com/[^\s)>\]\"]+", text):
        rk, _ = era.parse_github_url(url)
        if rk:
            keys.add(rk)
    skipped = (ROOT / "scripts" / "skipped.txt").read_text().lower().splitlines()
    keys |= {line.split()[0] for line in skipped if line.strip() and not line.startswith("#")}
    return keys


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
    for kind, feed_url in GALLERY_FEEDS.items():
        data = json.loads(get(feed_url))
        items = data.get(f"{kind}s") or []
        for e in items:
            full = e.get("fullName")
            if not full or full.lower() == "herdrdev/herdr-layout-examples":
                continue
            branch = e.get("defaultBranch") or "main"
            subpath = (e.get("path") or "").strip("/")
            gh_path = f"https://github.com/{full}/tree/{branch}/{subpath}" if subpath else f"https://github.com/{full}"
            yield {
                "repo": full, "source": f"gallery:{kind}", "product": "herdr-app",
                "kind": kind, "path": gh_path, "subpath": subpath,
                "stars": int(e.get("stars") or 0), "updated": e.get("pushedAt") or "",
                "name": e.get("name") or full.split("/")[1],
                "blurb": e.get("blurb") or "",
            }


def _gh_search_repos(args: list[str], retries: int = 3) -> list[dict]:
    delay = 5
    for attempt in range(retries):
        res = subprocess.run(
            ["gh", "search", "repos", *args, "--limit", "1000",
             "--json", "fullName,stargazersCount,pushedAt,description"],
            capture_output=True, text=True, timeout=300,
        )
        if res.returncode == 0:
            return json.loads(res.stdout or "[]")
        if attempt < retries - 1:
            time.sleep(delay)
            delay *= 2
    print(f"topic search failed ({args}): {res.stderr.strip()[:200]}")
    return []


def _sharded_topic_search(topic: str, since: str) -> list[dict]:
    """Fetch repos for topic; shard by updated date window if capped near 1,000 results."""
    base_args = [f"--topic={topic}"]
    if since:
        base_args.append(f"--updated=>={since}")
    rows = _gh_search_repos(base_args)
    if len(rows) < 950:
        return rows

    start_d = date.fromisoformat(since[:10]) if since else date(2026, 10, 16)
    end_d = date.today() + timedelta(days=1)
    by_repo = {r["fullName"].lower(): r for r in rows}
    cur = start_d
    while cur <= end_d:
        nxt = min(cur + timedelta(days=6), end_d)
        chunk = _gh_search_repos([f"--topic={topic}", f"--updated={cur.isoformat()}..{nxt.isoformat()}"])
        for r in chunk:
            by_repo[r["fullName"].lower()] = r
        time.sleep(2.5)
        cur = nxt + timedelta(days=1)
    return list(by_repo.values())


def from_topics(since: str = ""):
    for topic in TOPICS:
        for r in _sharded_topic_search(topic, since=since):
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
    ap.add_argument("--era", choices=("all", "v2"), default="v2", help="Filter by era (v2 drops v1/missing)")
    args = ap.parse_args()

    have = listed()
    sources = [from_plugins, from_gallery]
    if not args.no_github:
        sources.append(lambda: from_topics(since=args.since))
        if not args.no_code:
            sources.append(from_code)

    found = {}
    for source in sources:
        n = 0
        src_name = getattr(source, "__name__", "") or "topics"
        if src_name.startswith("from_"):
            src_name = src_name[5:]
        for c in source():
            key = c["repo"].lower()
            if key in have or (c["updated"] and args.since and c["updated"] < args.since):
                continue
            if key in found:
                found[key].setdefault("also", []).append(c["source"])
                if c.get("subpath"):
                    found[key].setdefault("items", []).append({"name": c["name"], "path": c["path"], "blurb": c["blurb"]})
            else:
                n += 1
                if c.get("subpath"):
                    c["items"] = [{"name": c["name"], "path": c["path"], "blurb": c["blurb"]}]
                found[key] = c
        print(f"{src_name}: {n} new unique not in catalog")

    if found:
        subpaths = {(k, c["subpath"]) for k, c in found.items() if c.get("subpath")}
        print(f"Classifying {len(found)} candidates ({len(subpaths)} subpaths) with era.py...")
        meta_map = era.fetch(list(found.keys()), subpaths=subpaths)
        kept = {}
        for key, c in found.items():
            meta = meta_map.get(key)
            if meta:
                canonical = (meta.get("nameWithOwner") or "").lower()
                if canonical and canonical in have:
                    continue
                c["stars"] = meta.get("stars", c["stars"])
                if not c["updated"]:
                    c["updated"] = meta.get("pushedAt") or ""
                if meta.get("isArchived"):
                    continue
            if args.since and c["updated"] and c["updated"] < args.since:
                continue
            e, reason, evidence, _ = era.classify(meta, subpath=c.get("subpath", ""))
            c["era"] = e
            c["era_reason"] = reason
            c["evidence"] = evidence
            if args.era == "v2" and e in ("v1", "missing"):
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
