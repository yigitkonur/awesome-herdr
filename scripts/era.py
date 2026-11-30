#!/usr/bin/env python3
"""Classify awesome-herdr catalog and candidate repos into Herdr v2 vs Herdr v1 eras.

Definitions:
  Herdr v2: herdr-core (`hc`, launched 2026-10-16), the Herdr app (`herdr-app`, layouts/mods),
            and the official mobile apps.
  Herdr v1: Herdr TUI (`herdr` 0.9.x, last release v0.9.5 on 2026-10-14), `herdr-plugin.toml`
            plugins, and its socket API.

Deterministic rule (default cutoff 2026-10-16T00:00:00Z):
  1. Repo missing/404/private -> era = "missing"
  2. Repo pushedAt < cutoff   -> era = "v1", reason = "age"
     (If v2 signals are still matched, flag as anomaly in the report; verdict stays v1.)
  3. Otherwise score topics, tree entries, README, and subpath README/SKILL.md:
     - both v2 & v1 signals -> "both"    (reason = "content")
     - only v2 signals      -> "v2"      (reason = "content")
     - only v1 signals      -> "v1"      (reason = "content")
     - neither              -> "unclear" (reason = "none")

Usage:
  python3 scripts/era.py [--cutoff ISO] [--only owner/repo ...] [--reuse] [--check-placement]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CUTOFF = "2026-10-16T00:00:00Z"
WINDOW_START = "2026-10-16T00:00:00Z"
WINDOW_END = "2026-10-30T23:59:59Z"
MAX_TEXT = 200_000
OFFICIAL_SUB = "Official Herdr projects and skill"

ROW = re.compile(r"^\| \[\*\*(.+?)\*\*\]\((\S+?)\) \|(?: ([\d,]+|—) \|)? (.*) \|$")

TOPICS_NEW = {"herdr-core", "hc", "herdr-layout", "herdr-mod", "herdr-app"}
TOPICS_OLD = {"herdr-plugin"}

SIGNALS_NEW_TEXT: dict[str, re.Pattern[str]] = {
    "hc_cmd": re.compile(
        r"(?:`hc(?:\s+[^`]*)?`|\bhc\s+(?:run|send|wait|read|ls|get|keys|attach|templates|"
        r"label|machine|exec|file|events|interrupt|kill|rm|put|keep|schema|update|server|--skill)\b)"
    ),
    "hc_env": re.compile(r"\b(?:HC_TERMINAL_ID|HC_SESSION|HC_SOCKET)\b|<hc\s+from="),
    "herdr_core": re.compile(r"\bherdr-core\b|~/\.config/herdr-core|\.config/herdr-core|\bOSC\s*7501\b", re.IGNORECASE),
    "herdr_app": re.compile(r"\bherdr-app\b|~/\.config/herdr-app|\.config/herdr-app|\bHERDR_APP_HOME\b"),
}

SIGNALS_OLD_TEXT: dict[str, re.Pattern[str]] = {
    "herdr_plugin_toml": re.compile(r"\bherdr-plugin\.toml\b"),
    "herdr_sock_cfg": re.compile(r"(?:~/\.config|\.config)/herdr/(?:herdr\.sock|config\.toml)\b"),
    "herdr_tui_env": re.compile(
        r"\b(?:HERDR_SOCKET_PATH|HERDR_PANE_ID|HERDR_WORKSPACE_ID|HERDR_TAB_ID|"
        r"HERDR_SESSION|HERDR_BIN_PATH|HERDR_ENV|HERDR_PLUGIN_[A-Z_]+|HERDR_ACTIVE_[A-Z_]+)\b"
    ),
    "herdr_tui_cmd": re.compile(r"\bherdr\s+(?:api|pane|workspace|tab|plugin|session)\b"),
    "herdr_tui_text": re.compile(r"\bHerdr\s+TUI\b"),
}

APP_LAYOUT_RE = re.compile(r"^layouts/[^/]+\.json$")
APP_MOD_RE = re.compile(r"^(?:mods/[^/]+|mod\.json|RECIPE\.md|keys\.json)$")


def parse_github_url(url: str) -> tuple[str | None, str]:
    """Return (lowercase 'owner/repo', subpath_or_empty) for a GitHub URL."""
    m = re.match(r"https://github\.com/([^/\s)]+)/([^/\s)#?]+)(?:/(?:tree|blob)/[^/\s)]+/([^\s)#?]+))?", url)
    if not m:
        return None, ""
    owner, name = m.group(1), m.group(2).removesuffix(".git")
    subpath = (m.group(3) or "").strip("/")
    return f"{owner}/{name}".lower(), subpath


def _run_graphql(query: str, retries: int = 4) -> dict:
    """Execute a GraphQL query via `gh api graphql` with exponential backoff."""
    delay = 5
    for attempt in range(retries):
        res = subprocess.run(
            ["gh", "api", "graphql", "-f", f"query={query}"],
            capture_output=True,
            text=True,
            timeout=120,
        )
        raw = res.stdout.strip()
        try:
            body = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            body = {}

        err_msg = (res.stderr or "") + " " + json.dumps(body.get("errors", []))
        rate_limited = any(
            tok in err_msg.lower()
            for tok in ("rate limit", "secondary rate", "abuse", "403", "502", "503", "504", "timeout")
        )
        if body.get("data") is not None and not rate_limited:
            return body["data"]
        if attempt == retries - 1:
            if body.get("data") is not None:
                return body["data"]
            raise RuntimeError(f"GraphQL failed after {retries} attempts: {err_msg[:400]}")
        time.sleep(delay)
        delay *= 2
    return {}


def _entries(tree_obj: dict | None) -> list[str]:
    if not tree_obj or "entries" not in tree_obj or tree_obj["entries"] is None:
        return []
    return [e["name"] for e in tree_obj["entries"] if e and "name" in e]


def fetch(repos: set[str] | list[str], subpaths: set[tuple[str, str]] | list[tuple[str, str]] | None = None) -> dict[str, dict | None]:
    """Fetch repository metadata, topics, tree entries, and READMEs in GraphQL batches of 30."""
    unique_repos = sorted({r.lower() for r in repos if "/" in r})
    out: dict[str, dict | None] = {}

    for i in range(0, len(unique_repos), 30):
        chunk = unique_repos[i:i + 30]
        parts = []
        for j, k in enumerate(chunk):
            owner, name = k.split("/", 1)
            parts.append(
                f'r{j}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{'
                "nameWithOwner pushedAt createdAt isArchived stargazerCount "
                "repositoryTopics(first:20){nodes{topic{name}}} "
                'rootTree:object(expression:"HEAD:"){... on Tree{entries{name type}}} '
                'modsTree:object(expression:"HEAD:mods"){... on Tree{entries{name type}}} '
                'layoutsTree:object(expression:"HEAD:layouts"){... on Tree{entries{name type}}} '
                'r1:object(expression:"HEAD:README.md"){... on Blob{text}} '
                'r2:object(expression:"HEAD:readme.md"){... on Blob{text}} '
                'r3:object(expression:"HEAD:README"){... on Blob{text}}'
                "}"
            )
        data = _run_graphql("query{" + "".join(parts) + "}")
        for j, k in enumerate(chunk):
            node = data.get(f"r{j}")
            if node is None:
                out[k] = None
                continue
            topics = [
                t["topic"]["name"].lower()
                for t in (node.get("repositoryTopics") or {}).get("nodes") or []
                if t and t.get("topic")
            ]
            tree = _entries(node.get("rootTree"))
            tree += [f"mods/{n}" for n in _entries(node.get("modsTree"))]
            tree += [f"layouts/{n}" for n in _entries(node.get("layoutsTree"))]
            readme = ""
            for rk in ("r1", "r2", "r3"):
                blob = node.get(rk)
                if blob and blob.get("text"):
                    readme = blob["text"][:MAX_TEXT]
                    break
            out[k] = {
                "repo": k,
                "pushedAt": node.get("pushedAt") or "",
                "createdAt": node.get("createdAt") or "",
                "isArchived": bool(node.get("isArchived")),
                "stars": node.get("stargazerCount") or 0,
                "topics": topics,
                "tree": tree,
                "readme": readme,
                "subpaths": {},
            }

    valid_subs = sorted({(r.lower(), sp.strip("/")) for r, sp in (subpaths or []) if sp.strip("/") and out.get(r.lower())})
    for i in range(0, len(valid_subs), 25):
        chunk = valid_subs[i:i + 25]
        parts = []
        for j, (k, sp) in enumerate(chunk):
            owner, name = k.split("/", 1)
            parts.append(
                f's{j}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{'
                f't:object(expression:{json.dumps("HEAD:" + sp)}){{... on Tree{{entries{{name type}}}}}} '
                f'r1:object(expression:{json.dumps("HEAD:" + sp + "/README.md")}){{... on Blob{{text}}}} '
                f'r2:object(expression:{json.dumps("HEAD:" + sp + "/readme.md")}){{... on Blob{{text}}}} '
                f'k1:object(expression:{json.dumps("HEAD:" + sp + "/SKILL.md")}){{... on Blob{{text}}}} '
                f'k2:object(expression:{json.dumps("HEAD:" + sp + "/skill.md")}){{... on Blob{{text}}}}'
                "}"
            )
        data = _run_graphql("query{" + "".join(parts) + "}")
        for j, (k, sp) in enumerate(chunk):
            node = data.get(f"s{j}")
            if not node or not out.get(k):
                continue
            texts = []
            for fk in ("r1", "r2", "k1", "k2"):
                blob = node.get(fk)
                if blob and blob.get("text"):
                    texts.append(blob["text"][:MAX_TEXT])
            out[k]["subpaths"][sp] = {
                "tree": _entries(node.get("t")),
                "text": "\n".join(texts)[:MAX_TEXT],
            }

    return out


def _score_signals(meta: dict, subpath: str = "") -> tuple[list[str], list[str]]:
    new_ev: list[str] = []
    old_ev: list[str] = []

    topics = set(meta.get("topics") or [])
    for t in sorted(topics & TOPICS_NEW):
        new_ev.append(f"topic:{t}")
    for t in sorted(topics & TOPICS_OLD):
        old_ev.append(f"topic:{t}")

    sub_info = (meta.get("subpaths") or {}).get(subpath.strip("/")) if subpath else None
    tree_items = list(meta.get("tree") or [])
    if sub_info:
        tree_items += sub_info.get("tree") or []

    if any(APP_LAYOUT_RE.match(e) for e in tree_items):
        new_ev.append("tree:layouts/*.json")
    if any(APP_MOD_RE.match(e) for e in tree_items):
        new_ev.append("tree:app_mod_files")
    if any(e == "herdr-plugin.toml" for e in tree_items):
        old_ev.append("tree:herdr-plugin.toml")

    text = meta.get("readme") or ""
    if sub_info and sub_info.get("text"):
        text = sub_info["text"] + "\n" + text
        text = text[:MAX_TEXT]

    for name, pat in SIGNALS_NEW_TEXT.items():
        if pat.search(text):
            new_ev.append(f"text:{name}")
    for name, pat in SIGNALS_OLD_TEXT.items():
        if pat.search(text):
            old_ev.append(f"text:{name}")

    return new_ev, old_ev


def classify(meta: dict | None, cutoff: str = CUTOFF, subpath: str = "") -> tuple[str, str, list[str], bool]:
    """Return (era, reason, evidence, anomaly).

    era is one of: 'v2', 'both', 'v1', 'unclear', 'missing'.
    """
    if meta is None:
        return "missing", "missing", [], False

    pushed_at = meta.get("pushedAt") or ""
    new_ev, old_ev = _score_signals(meta, subpath=subpath)
    evidence = [f"+{e}" for e in new_ev] + [f"-{e}" for e in old_ev]

    if pushed_at and pushed_at < cutoff:
        return "v1", "age", evidence, bool(new_ev)

    if new_ev and old_ev:
        return "both", "content", evidence, False
    if new_ev:
        return "v2", "content", evidence, False
    if old_ev:
        return "v1", "content", evidence, False
    return "unclear", "none", evidence, False


def in_window(pushed_at: str) -> bool:
    return bool(pushed_at and WINDOW_START <= pushed_at <= WINDOW_END)


def parse_catalog_rows(only: set[str] | None = None) -> list[dict]:
    cat_dir = ROOT / "catalog"
    files = sorted(cat_dir.glob("[0-9][0-9]-*.md")) + sorted((cat_dir / "v1").glob("[0-9][0-9]-*.md"))
    rows = []
    for path in files:
        rel_file = str(path.relative_to(cat_dir))
        sub = ""
        for line in path.read_text().split("\n"):
            if line.startswith("### "):
                sub = line[4:].strip()
            elif m := ROW.match(line):
                url = m.group(2)
                repo_key, subpath = parse_github_url(url)
                if only and (not repo_key or repo_key not in only):
                    continue
                rows.append({
                    "label": m.group(1),
                    "url": url,
                    "repo": repo_key or url.lower(),
                    "repo_key": repo_key,
                    "path": subpath,
                    "domain_file": rel_file,
                    "subcategory": sub,
                })
    return rows


def load_existing_tsv(tsv_path: Path) -> dict[tuple[str, str], dict]:
    if not tsv_path.exists():
        return {}
    era_map = {"new": "v2", "legacy": "v1"}
    existing: dict[tuple[str, str], dict] = {}
    for line in tsv_path.read_text().split("\n")[1:]:
        if not line.strip():
            continue
        cols = line.split("\t")
        if len(cols) >= 9:
            era_val = era_map.get(cols[4], cols[4])
            ev = [x for x in cols[8].split(",") if x]
            existing[(cols[0].lower(), cols[1])] = {
                "repo": cols[0].lower(),
                "path": cols[1],
                "era": era_val,
                "reason": cols[5],
                "pushed_at": cols[6],
                "window": cols[7] == "true",
                "evidence": ev,
                "anomaly": cols[5] == "age" and any(x.startswith("+") for x in ev),
            }
    return existing


def find_placement_drift(results: list[dict]) -> tuple[list[dict], list[dict]]:
    """Return (v1_in_v2, v2_in_v1) placement drift lists."""
    v1_in_v2 = [
        r for r in results
        if not r["domain_file"].startswith("v1/")
        and r["era"] == "v1"
        and r["subcategory"] != OFFICIAL_SUB
    ]
    v2_in_v1 = [
        r for r in results
        if r["domain_file"].startswith("v1/")
        and r["era"] in ("v2", "both")
    ]
    return v1_in_v2, v2_in_v1


def write_outputs(results: list[dict], cutoff: str, tsv_path: Path, report_path: Path) -> tuple[list[dict], list[dict]]:
    tsv_lines = ["repo\tpath\tdomain_file\tsubcategory\tera\treason\tpushed_at\twindow\tevidence"]
    for r in results:
        ev = ",".join(r["evidence"])
        tsv_lines.append(
            f"{r['repo']}\t{r['path']}\t{r['domain_file']}\t{r['subcategory']}\t"
            f"{r['era']}\t{r['reason']}\t{r['pushed_at']}\t{str(r['window']).lower()}\t{ev}"
        )
    tsv_path.write_text("\n".join(tsv_lines) + "\n")

    era_counts = Counter(r["era"] for r in results)
    reason_counts = Counter((r["era"], r["reason"]) for r in results)
    win_counts = Counter(r["era"] for r in results if r["window"])
    anomalies = [r for r in results if r["anomaly"]]
    v1_in_v2, v2_in_v1 = find_placement_drift(results)

    by_file: dict[str, Counter] = defaultdict(Counter)
    for r in results:
        by_file[r["domain_file"]][r["era"]] += 1

    eras_order = ["v2", "both", "v1", "unclear", "missing"]
    rep = [
        "# Era Classification Report (Herdr v2 vs Herdr v1)",
        "",
        f"- Cutoff: `{cutoff}`",
        f"- Total catalog rows: **{len(results)}**",
        f"- Window (`2026-10-16` to `2026-10-30`): **{sum(win_counts.values())}** rows "
        f"({', '.join(f'{k}: {win_counts[k]}' for k in eras_order if win_counts[k])})",
        f"- Anomalies (`age`-v1 with v2 signals): **{len(anomalies)}**",
        f"- Placement drift: **{len(v1_in_v2)}** v1 rows in v2 files, **{len(v2_in_v1)}** v2/both rows in v1 files",
        "",
        "## Overall counts",
        "",
        "| Era | Count | Share |",
        "|---|--:|--:|",
    ]
    total = max(len(results), 1)
    for e in eras_order:
        rep.append(f"| {e} | {era_counts[e]} | {era_counts[e] * 100 / total:.1f}% |")

    rep += [
        "",
        "## Reason breakdown",
        "",
        "| Era | Reason | Count |",
        "|---|---|--:|",
    ]
    for (e, rsn), cnt in sorted(reason_counts.items()):
        rep.append(f"| {e} | {rsn} | {cnt} |")

    rep += [
        "",
        "## Per file",
        "",
        "| File | Total | v2 | both | v1 | unclear | missing |",
        "|---|--:|--:|--:|--:|--:|--:|",
    ]
    for dom in sorted(by_file):
        c = by_file[dom]
        dt = sum(c.values())
        rep.append(
            f"| {dom} | {dt} | {c['v2']} | {c['both']} | {c['v1']} | {c['unclear']} | {c['missing']} |"
        )

    rep += [
        "",
        f"## Placement drift ({len(v1_in_v2) + len(v2_in_v1)})",
        "",
        f"- `v1` rows in main v2 files (excluding `{OFFICIAL_SUB}`): **{len(v1_in_v2)}**",
        f"- `v2`/`both` rows in `catalog/v1/`: **{len(v2_in_v1)}**",
        "",
    ]
    for r in (v1_in_v2 + v2_in_v1)[:50]:
        rep.append(f"- `{r['repo']}` ({r['era']}, {r['domain_file']} / {r['subcategory']})")

    if anomalies:
        rep += ["", "## Anomalies (pushedAt < cutoff but matched v2 signals)", ""]
        for r in anomalies:
            rep.append(f"- `{r['repo']}` ({r['pushed_at']}, {r['domain_file']}): {', '.join(r['evidence'])}")

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(rep) + "\n")
    return v1_in_v2, v2_in_v1


def main() -> None:
    ap = argparse.ArgumentParser(description="Classify catalog repos into Herdr v2 vs Herdr v1 eras.")
    ap.add_argument("--cutoff", default=CUTOFF, help="ISO-8601 UTC cutoff timestamp")
    ap.add_argument("--only", nargs="*", help="Only reclassify specific owner/repo entries and merge into scripts/eras.tsv")
    ap.add_argument("--reuse", action="store_true", help="Reuse existing scripts/eras.tsv entries and fetch only new rows")
    ap.add_argument("--check-placement", action="store_true", help="Exit 1 if any placement drift exists")
    args = ap.parse_args()

    tsv_path = ROOT / "scripts" / "eras.tsv"
    report_path = ROOT / ".tmp" / "eras-report.md"
    only_set = {r.lower() for r in args.only} if args.only else None
    all_rows = parse_catalog_rows(only=None)
    existing = load_existing_tsv(tsv_path) if (args.reuse or only_set) else {}

    if args.reuse:
        to_fetch = [r for r in all_rows if (r["repo"], r["path"]) not in existing]
    elif only_set:
        to_fetch = [r for r in all_rows if r["repo_key"] in only_set]
    else:
        to_fetch = all_rows

    meta_map: dict[str, dict | None] = {}
    if to_fetch:
        repos = {r["repo_key"] for r in to_fetch if r["repo_key"]}
        subpaths = {(r["repo_key"], r["path"]) for r in to_fetch if r["repo_key"] and r["path"]}
        print(f"Fetching metadata for {len(repos)} repos ({len(subpaths)} subpaths)...")
        meta_map = fetch(repos, subpaths=subpaths)

    fetched_results: dict[tuple[str, str], dict] = {}
    for r in to_fetch:
        meta = meta_map.get(r["repo_key"]) if r["repo_key"] else None
        era, reason, evidence, anomaly = classify(meta, cutoff=args.cutoff, subpath=r["path"])
        pushed_at = (meta or {}).get("pushedAt") or ""
        fetched_results[(r["repo"], r["path"])] = {
            "repo": r["repo"],
            "path": r["path"],
            "era": era,
            "reason": reason,
            "pushed_at": pushed_at,
            "window": in_window(pushed_at),
            "evidence": evidence,
            "anomaly": anomaly,
        }

    final_rows = []
    for r in all_rows:
        k = (r["repo"], r["path"])
        info = fetched_results.get(k) or existing.get(k)
        if info is None:
            info = {
                "repo": r["repo"], "path": r["path"], "era": "unclear", "reason": "none",
                "pushed_at": "", "window": False, "evidence": [], "anomaly": False,
            }
        final_rows.append({
            **info,
            "domain_file": r["domain_file"],
            "subcategory": r["subcategory"],
        })

    v1_in_v2, v2_in_v1 = write_outputs(final_rows, args.cutoff, tsv_path, report_path)
    counts = Counter(r["era"] for r in final_rows)
    print(f"Wrote {len(final_rows)} rows to {tsv_path.relative_to(ROOT)} and {report_path.relative_to(ROOT)}")
    print("Counts:", dict(counts))
    if args.check_placement and (v1_in_v2 or v2_in_v1):
        print(f"Placement drift: {len(v1_in_v2)} v1 in v2, {len(v2_in_v1)} v2/both in v1")
        sys.exit(1)


if __name__ == "__main__":
    main()
