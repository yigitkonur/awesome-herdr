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
  3. Otherwise score topics, tree entries, description, README, subpath files, and secondary docs:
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
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CUTOFF = "2026-10-16T00:00:00Z"
WINDOW_START = "2026-10-16T00:00:00Z"
WINDOW_END = "2026-10-30T23:59:59Z"
MAX_TEXT = 200_000

ROW = re.compile(r"^\| \[\*\*(.+?)\*\*\]\((\S+?)\) \|(?: ([\d,]+|—) \|)? (.*) \|$")

TOPICS_NEW = {"herdr-core", "hc", "herdr-layout", "herdr-mod", "herdr-app"}
TOPICS_OLD = {"herdr-plugin"}

# Sentences containing negative compatibility disclaimers are dropped cleanly in linear time.
DISCLAIMER_KW_RE = re.compile(
    r"not\s+(?:for|compatible|supported|yet)|does\s+not\s+support|doesn['’]t\s+support|"
    r"do\s+not\s+work\s+with|without\s+herdr-core|not\s+herdr-core|separate\s+runtime|no\s+herdr-core|"
    r"requires?\s+herdr-tui\b|不支持",
    re.IGNORECASE,
)
HERDR_WORD_RE = re.compile(r"\bherdr\b", re.IGNORECASE)
HC_COOCCUR_RE = re.compile(r"\b(?:herdr-core|\bhc\b)\b", re.IGNORECASE)
OSC7577_RE = re.compile(r"\bOSC\s*7577\b", re.IGNORECASE)
APP_COOCCUR_RE = re.compile(r'"link_handlers"\s*:\s*\[|\bhandleLink\b', re.IGNORECASE)

SIGNALS_NEW_TEXT: dict[str, re.Pattern[str]] = {
    "hc_cmd": re.compile(
        r"(?:`hc(?:\s+[^`\n]{0,120})?`|\bhc\s+(?:run|send|wait|read|ls|get|keys|attach|templates|"
        r"label|machine|exec|file|events|interrupt|kill|rm|put|keep|schema|update|server|connect|--skill)\b)"
    ),
    "hc_env": re.compile(
        r"\b(?:HC_TERMINAL_ID|HC_TERMINAL_SOCKET|HC_SESSION|HC_SOCKET)\b|<hc\s+from=",
        re.IGNORECASE,
    ),
    "herdr_core": re.compile(
        r"\bherdr-core\b|~/\.config/herdr-core|\.config/herdr-core|\bherdr-core\s+connect\b",
        re.IGNORECASE,
    ),
    "herdr_app": re.compile(
        r"\bherdr-app\b|~/\.config/herdr-app|\.config/herdr-app|\bHERDR_APP_HOME\b|"
        r"\bherdr-mod\b|\bRECIPE\.md\b|\bherdr\.d\.ts\b|\bgpui-kit\b|\bgpui-base\b",
        re.IGNORECASE,
    ),
}

SIGNALS_OLD_TEXT: dict[str, re.Pattern[str]] = {
    "herdr_plugin_toml": re.compile(r"\bherdr-plugin\.toml\b"),
    "herdr_sock_cfg": re.compile(
        r"(?:~/\.config|\$XDG_CONFIG_HOME|\$HOME/\.config|\.config)/herdr/(?:herdr\.sock|config\.toml|sessions)\b|\bherdr\.sock\b"
    ),
    "herdr_tui_env": re.compile(
        r"\bHERDR_(?:SOCKET_PATH|PANE_ID|WORKSPACE_ID|TAB_ID|SESSION|BIN_PATH|BIN|ENV|AGENT|"
        r"HOST|URL|SOCK|STARTUP_CWD|CONFIG_PATH|PROTOCOL|PLUGIN_[A-Z_]+|ACTIVE_[A-Z_]+)\b"
    ),
    "herdr_tui_cmd": re.compile(
        r"(?:`herdr(?:\s+[^`\n]{0,120})?`|"
        r"\bherdr\s+(?:api|status|server|machine|integration|worktree|terminal|list|agent|start|exec|"
        r"install|link|update|read|send-keys|wait|prompt|focus|remote-api-bridge)\b|"
        r"\bherdr\s+(?:pane|workspace|tab|plugin|session)\s+(?:ls|list|new|open|close|kill|send|read|focus|rename|split|select|move|report-agent|install|link|info|get|set|--)\b|"
        r"\bherdr\s+--(?:remote|session|version|default-config)\b|"
        r"\bherdr\s+0\.[789]\b|\bherdr\.dev/tui\b|\bprotocol\s+(?:1[4-9]|2[0-2])\b)"
    ),
    "herdr_tui_text": re.compile(r"\bHerdr\s+TUI\b"),
}

APP_LAYOUT_RE = re.compile(r"^layouts/[^/]+\.json$")
APP_MOD_RE = re.compile(r"^(?:mods/[^/]+|mod\.json|RECIPE\.md|keys\.json|link\.js)$")
SECONDARY_PROBES = [
    "package.json",
    "Cargo.toml",
    "INSTALL.md",
    "appcast.xml",
    "appcast-v2.xml",
    "SKILL.md",
    "plugin/herdr-plugin.toml",
    "skill/SKILL.md",
    "docs/herdr.md",
    "docs/plugins.md",
    "docs/architecture.md",
    "docs/herdr-backend.md",
    "docs/hc-backend.md",
    "Sources/BackendTerminal/HerdrCoreInventory.swift",
    "crates/server/src/herdr/hc.rs",
    "internal/cli/herdrapp.go",
    "crates/herdr-mcp/src/herdr_core.rs",
    "crates/herdr-protocol/README.md",
    "packages/bub-herdr/README.md",
    "packages/cli/src/addons.ts",
    "skills/beachside-cli/SKILL.md",
    "src/hosts/herdr.rs",
    "src/backend/hc-actions.ts",
    "internal/mux/mux.go",
    "server.py",
    "integrations/herdr/install.sh",
    "windows/extensions/herdr_windows.ts",
    "methodology/agent-workflow/skills/agent-workflow/references/herdr-hc.md",
]
SECONDARY_DIRS = ["docs", "skills", "plugins", "packages"]


def parse_github_url(url: str) -> tuple[str | None, str]:
    """Return (lowercase 'owner/repo', subpath_or_empty) for a GitHub URL."""
    m = re.match(r"https://github\.com/([^/\s)]+)/([^/\s)#?]+)(?:/(?:tree|blob)/[^/\s)]+/([^\s)#?]+))?", url)
    if not m:
        return None, ""
    owner, name = m.group(1), m.group(2).removesuffix(".git")
    subpath = (m.group(3) or "").strip("/")
    return f"{owner}/{name}".lower(), subpath


def _run_graphql(query: str, retries: int = 5) -> dict:
    """Execute a GraphQL query via `gh api graphql` with exponential backoff."""
    delay = 5
    for attempt in range(retries):
        try:
            res = subprocess.run(
                ["gh", "api", "graphql", "-f", f"query={query}"],
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                timeout=60,
            )
        except subprocess.TimeoutExpired:
            print(f"  [retry {attempt + 1}/{retries}] graphql timeout, sleeping {delay}s", file=sys.stderr, flush=True)
            if attempt == retries - 1:
                raise RuntimeError(f"GraphQL timed out after {retries} attempts")
            time.sleep(delay)
            delay = min(60, delay * 2)
            continue

        raw = res.stdout.strip()
        try:
            body = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            body = {}

        stderr_l = (res.stderr or "").lower()
        err_types = {e.get("type", "") for e in (body.get("errors") or []) if isinstance(e, dict)}
        rate_limited = bool(err_types & {"RATE_LIMITED", "FORBIDDEN"}) or any(
            tok in stderr_l
            for tok in ("rate limit", "secondary rate", "abuse", "http 403", "http 502", "http 503", "http 504", "timed out")
        )
        if body.get("data") is not None and not rate_limited and res.returncode == 0:
            return body["data"]
        if body.get("data") is not None and not rate_limited and err_types <= {"NOT_FOUND"}:
            return body["data"]
        if attempt == retries - 1:
            if body.get("data") is not None:
                return body["data"]
            raise RuntimeError(f"GraphQL failed after {retries} attempts: {res.stderr[:400]}")
        print(
            f"  [retry {attempt + 1}/{retries}] rc={res.returncode} err={res.stderr.strip()[:120]} types={sorted(err_types)}, sleeping {delay}s",
            file=sys.stderr,
            flush=True,
        )
        time.sleep(delay)
        delay = min(60, delay * 2)
    return {}


def _entries(tree_obj: dict | None) -> list[str]:
    if not tree_obj or "entries" not in tree_obj or tree_obj["entries"] is None:
        return []
    return [e["name"] for e in tree_obj["entries"] if e and "name" in e]


def _fetch_secondary(repos: list[str], out: dict[str, dict | None]) -> None:
    """Probe docs/, skills/, plugins/, packages/, and root manifests for unclear GitHub repos."""
    for i in range(0, len(repos), 15):
        chunk = repos[i:i + 15]
        parts = []
        for j, k in enumerate(chunk):
            owner, name = k.split("/", 1)
            flds = []
            for p_idx, fp in enumerate(SECONDARY_PROBES):
                flds.append(f'f{p_idx}:object(expression:{json.dumps("HEAD:" + fp)}){{... on Blob{{text}}}}')
            for d_idx, dp in enumerate(SECONDARY_DIRS):
                flds.append(
                    f'd{d_idx}:object(expression:{json.dumps("HEAD:" + dp)}){{... on Tree{{entries{{name type}}}}}}'
                )
            parts.append(f'u{j}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{{ " ".join(flds) }}}')
        data = _run_graphql("query{" + "".join(parts) + "}")
        for j, k in enumerate(chunk):
            node = data.get(f"u{j}")
            meta = out.get(k)
            if not node or not meta:
                continue
            extra_texts = []
            extra_tree = []
            for p_idx, fp in enumerate(SECONDARY_PROBES):
                blob = node.get(f"f{p_idx}")
                if blob and blob.get("text"):
                    extra_tree.append(fp)
                    extra_texts.append(blob["text"][:20_000])
            for d_idx, dp in enumerate(SECONDARY_DIRS):
                tree_obj = node.get(f"d{d_idx}")
                for e in (tree_obj or {}).get("entries") or []:
                    if e and e.get("name"):
                        extra_tree.append(f"{dp}/{e['name']}")
            meta["tree"] = list(dict.fromkeys(meta["tree"] + extra_tree))
            if extra_texts:
                meta["readme"] = (meta["readme"] + "\n" + "\n".join(extra_texts))[:MAX_TEXT]


def fetch_external(urls: list[str]) -> dict[str, dict | None]:
    """Best-effort Forgejo/Gitea HTTP metadata + raw file fetch for non-GitHub git URLs."""
    out: dict[str, dict | None] = {}
    for url in urls:
        key = url.lower()
        m = re.match(r"^(https?://[^/]+)/([^/\s]+)/([^/\s#?]+)", url)
        if not m:
            out[key] = None
            continue
        base, owner, name = m.group(1), m.group(2), m.group(3).removesuffix(".git")
        try:
            req = urllib.request.Request(f"{base}/api/v1/repos/{owner}/{name}", headers={"User-Agent": "awesome-herdr-era"})
            with urllib.request.urlopen(req, timeout=20) as r:
                info = json.loads(r.read().decode())
            branch = info.get("default_branch") or "main"
            texts = [info.get("description") or ""]
            tree = []
            for path in ("README.md", "herdr-plugin.toml"):
                try:
                    raw_req = urllib.request.Request(f"{base}/{owner}/{name}/raw/branch/{branch}/{path}", headers={"User-Agent": "awesome-herdr-era"})
                    with urllib.request.urlopen(raw_req, timeout=20) as rr:
                        texts.append(rr.read().decode(errors="replace")[:50_000])
                        tree.append(path)
                except urllib.error.HTTPError:
                    pass
            out[key] = {
                "repo": key,
                "nameWithOwner": f"{owner}/{name}",
                "pushedAt": info.get("updated_at") or "",
                "createdAt": info.get("created_at") or "",
                "isArchived": bool(info.get("archived")),
                "stars": info.get("stars_count") or 0,
                "topics": [],
                "tree": tree,
                "readme": "\n".join(texts)[:MAX_TEXT],
                "subpaths": {},
            }
        except Exception:
            out[key] = None
    return out


def _fetch_alt_readmes(alts: list[tuple[str, str]], out: dict[str, dict | None]) -> None:
    """Fetch fallback README filenames only when HEAD:README.md was missing and rootTree lists one."""
    for i in range(0, len(alts), 30):
        chunk = alts[i:i + 30]
        parts = []
        for j, (k, fname) in enumerate(chunk):
            owner, name = k.split("/", 1)
            parts.append(
                f'a{j}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{'
                f'b:object(expression:{json.dumps("HEAD:" + fname)}){{... on Blob{{text}}}}'
                "}"
            )
        data = _run_graphql("query{" + "".join(parts) + "}")
        for j, (k, _) in enumerate(chunk):
            node = data.get(f"a{j}")
            txt = ((node or {}).get("b") or {}).get("text")
            if txt and out.get(k):
                out[k]["readme"] = (out[k]["readme"] + "\n" + txt)[:MAX_TEXT]


def fetch(
    repos: set[str] | list[str],
    subpaths: set[tuple[str, str]] | list[tuple[str, str]] | None = None,
    deep_unclear: bool = True,
) -> dict[str, dict | None]:
    """Fetch repository metadata, topics, tree entries, and READMEs in GraphQL batches of 30."""
    unique_repos = sorted({r.lower() for r in repos if "/" in r})
    out: dict[str, dict | None] = {}
    alt_candidates: list[tuple[str, str]] = []
    alt_lock = threading.Lock()
    alt_names = ("readme.md", "README", "Readme.md", "README.rst")

    def _fetch_chunk(chunk: list[str]) -> dict[str, dict | None]:
        parts = []
        for j, k in enumerate(chunk):
            owner, name = k.split("/", 1)
            parts.append(
                f'r{j}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{'
                "nameWithOwner description pushedAt createdAt isArchived stargazerCount "
                "repositoryTopics(first:20){nodes{topic{name}}} "
                'rootTree:object(expression:"HEAD:"){... on Tree{entries{name type}}} '
                'modsTree:object(expression:"HEAD:mods"){... on Tree{entries{name type}}} '
                'layoutsTree:object(expression:"HEAD:layouts"){... on Tree{entries{name type}}} '
                'r1:object(expression:"HEAD:README.md"){... on Blob{text}}'
                "}"
            )
        data = _run_graphql("query{" + "".join(parts) + "}")
        chunk_out: dict[str, dict | None] = {}
        local_alts: list[tuple[str, str]] = []
        for j, k in enumerate(chunk):
            node = data.get(f"r{j}")
            if node is None:
                chunk_out[k] = None
                continue
            topics = [
                t["topic"]["name"].lower()
                for t in (node.get("repositoryTopics") or {}).get("nodes") or []
                if t and t.get("topic")
            ]
            root_entries = _entries(node.get("rootTree"))
            tree = list(root_entries)
            tree += [f"mods/{n}" for n in _entries(node.get("modsTree"))]
            tree += [f"layouts/{n}" for n in _entries(node.get("layoutsTree"))]
            blob = node.get("r1")
            readme = blob["text"][:MAX_TEXT] if (blob and blob.get("text")) else ""
            if not readme:
                for cand in alt_names:
                    if cand in root_entries:
                        local_alts.append((k, cand))
                        break
            desc = (node.get("description") or "").strip()
            combined = (desc + "\n" + readme)[:MAX_TEXT] if desc else readme
            chunk_out[k] = {
                "repo": k,
                "nameWithOwner": node.get("nameWithOwner") or k,
                "pushedAt": node.get("pushedAt") or "",
                "createdAt": node.get("createdAt") or "",
                "isArchived": bool(node.get("isArchived")),
                "stars": node.get("stargazerCount") or 0,
                "topics": topics,
                "tree": tree,
                "readme": combined,
                "subpaths": {},
            }
        if local_alts:
            with alt_lock:
                alt_candidates.extend(local_alts)
        return chunk_out

    chunks = [unique_repos[i:i + 30] for i in range(0, len(unique_repos), 30)]
    if len(chunks) <= 1:
        for ch in chunks:
            out.update(_fetch_chunk(ch))
    else:
        with ThreadPoolExecutor(max_workers=3) as pool:
            futs = [pool.submit(_fetch_chunk, ch) for ch in chunks]
            done = 0
            for fut in as_completed(futs):
                out.update(fut.result())
                done += 1
                if done % 20 == 0 or done == len(chunks):
                    print(f"  progress: {done}/{len(chunks)} chunks", file=sys.stderr, flush=True)

    if alt_candidates:
        print(f"  fetching {len(alt_candidates)} alternate READMEs...", file=sys.stderr, flush=True)
        _fetch_alt_readmes(alt_candidates, out)

    valid_subs = sorted({(r.lower(), sp.strip("/")) for r, sp in (subpaths or []) if sp.strip("/") and out.get(r.lower())})
    if valid_subs:
        print(f"  fetching {len(valid_subs)} subpaths...", file=sys.stderr, flush=True)
    for i in range(0, len(valid_subs), 20):
        chunk = valid_subs[i:i + 20]
        parts = []
        for j, (k, sp) in enumerate(chunk):
            owner, name = k.split("/", 1)
            parts.append(
                f's{j}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{'
                f't:object(expression:{json.dumps("HEAD:" + sp)}){{... on Tree{{entries{{name type}}}} ... on Blob{{text}}}} '
                f'r1:object(expression:{json.dumps("HEAD:" + sp + "/README.md")}){{... on Blob{{text}}}} '
                f'r2:object(expression:{json.dumps("HEAD:" + sp + "/readme.md")}){{... on Blob{{text}}}} '
                f'k1:object(expression:{json.dumps("HEAD:" + sp + "/SKILL.md")}){{... on Blob{{text}}}} '
                f'k2:object(expression:{json.dumps("HEAD:" + sp + "/skill.md")}){{... on Blob{{text}}}} '
                f'm1:object(expression:{json.dumps("HEAD:" + sp + "/RECIPE.md")}){{... on Blob{{text}}}} '
                f'm2:object(expression:{json.dumps("HEAD:" + sp + "/mod.json")}){{... on Blob{{text}}}} '
                f'p1:object(expression:{json.dumps("HEAD:" + sp + "/herdr-plugin.toml")}){{... on Blob{{text}}}}'
                "}"
            )
        data = _run_graphql("query{" + "".join(parts) + "}")
        for j, (k, sp) in enumerate(chunk):
            node = data.get(f"s{j}")
            if not node or not out.get(k):
                continue
            texts = []
            t_obj = node.get("t") or {}
            if t_obj.get("text"):
                texts.append(t_obj["text"][:MAX_TEXT])
            for fk in ("r1", "r2", "k1", "k2", "m1", "m2", "p1"):
                blob = node.get(fk)
                if blob and blob.get("text"):
                    texts.append(blob["text"][:MAX_TEXT])
            out[k]["subpaths"][sp] = {
                "tree": _entries(t_obj),
                "text": "\n".join(texts)[:MAX_TEXT],
            }

    if deep_unclear:
        still_unclear = []
        sub_keys = {r.lower() for r, _ in valid_subs}
        code_roots = {"Sources", "crates", "internal", "INSTALL.md"}
        for k, meta in out.items():
            if not meta or k in sub_keys:
                continue
            era_val, rsn, _, _ = classify(meta)
            has_code_root = bool(set(meta.get("tree") or []) & code_roots)
            if era_val == "unclear" or (era_val == "v1" and rsn == "content" and has_code_root):
                still_unclear.append(k)
        if still_unclear:
            print(f"  probing secondary docs/manifests for {len(still_unclear)} repos...", file=sys.stderr, flush=True)
            _fetch_secondary(still_unclear, out)

    return out


def _score_signals(meta: dict, subpath: str = "") -> tuple[list[str], list[str]]:
    new_ev: list[str] = []
    old_ev: list[str] = []

    topics = set(meta.get("topics") or [])
    for t in sorted(topics & TOPICS_NEW):
        new_ev.append(f"topic:{t}")

    sub_info = (meta.get("subpaths") or {}).get(subpath.strip("/")) if subpath else None
    tree_items = list(meta.get("tree") or [])
    if sub_info:
        tree_items += sub_info.get("tree") or []

    if any(APP_LAYOUT_RE.match(e) for e in tree_items):
        new_ev.append("tree:layouts/*.json")
    if any(APP_MOD_RE.match(e) for e in tree_items):
        new_ev.append("tree:app_mod_files")
    if any(e == "herdr-plugin.toml" or e.endswith("/herdr-plugin.toml") for e in tree_items):
        old_ev.append("tree:herdr-plugin.toml")

    raw_text = meta.get("readme") or ""
    if sub_info and sub_info.get("text"):
        raw_text = sub_info["text"] + "\n" + raw_text
    if DISCLAIMER_KW_RE.search(raw_text[:MAX_TEXT]):
        text = "\n".join(
            s for s in re.split(r"(?<=[.!?])\s+|\n+", raw_text[:MAX_TEXT])
            if not DISCLAIMER_KW_RE.search(s)
        )
    else:
        text = raw_text[:MAX_TEXT]

    for name, pat in SIGNALS_NEW_TEXT.items():
        if pat.search(text):
            new_ev.append(f"text:{name}")
    if "text:hc_env" not in new_ev and HC_COOCCUR_RE.search(text) and OSC7577_RE.search(text):
        new_ev.append("text:hc_env")
    if "text:herdr_app" not in new_ev and HERDR_WORD_RE.search(text) and APP_COOCCUR_RE.search(text):
        new_ev.append("text:herdr_app")
    for name, pat in SIGNALS_OLD_TEXT.items():
        if pat.search(text):
            old_ev.append(f"text:{name}")

    # Ignore legacy topic:herdr-plugin if v2 signals exist with no concrete v1 tree/text evidence
    if (topics & TOPICS_OLD) and (old_ev or not new_ev):
        for t in sorted(topics & TOPICS_OLD):
            old_ev.append(f"topic:{t}")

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
        f"- `v1` rows in main v2 files: **{len(v1_in_v2)}**",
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
    if args.reuse and args.cutoff != CUTOFF:
        existing = {}

    if args.reuse and only_set:
        to_fetch = [r for r in all_rows if r["repo_key"] in only_set or (r["repo"], r["path"]) not in existing]
    elif args.reuse:
        to_fetch = [r for r in all_rows if (r["repo"], r["path"]) not in existing]
    elif only_set:
        to_fetch = [r for r in all_rows if r["repo_key"] in only_set]
    else:
        to_fetch = all_rows

    meta_map: dict[str, dict | None] = {}
    if to_fetch:
        repos = {r["repo_key"] for r in to_fetch if r["repo_key"]}
        subpaths = {(r["repo_key"], r["path"]) for r in to_fetch if r["repo_key"] and r["path"]}
        ext_urls = sorted({r["url"] for r in to_fetch if not r["repo_key"]})
        print(f"Fetching metadata for {len(repos)} GitHub repos ({len(subpaths)} subpaths, {len(ext_urls)} external)...")
        if repos:
            meta_map = fetch(repos, subpaths=subpaths)
        if ext_urls:
            meta_map.update(fetch_external(ext_urls))

    fetched_results: dict[tuple[str, str], dict] = {}
    for r in to_fetch:
        lookup = r["repo_key"] or r["url"].lower()
        meta = meta_map.get(lookup)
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
