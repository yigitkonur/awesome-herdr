#!/usr/bin/env python3
"""Rebuild the catalog counts, catalog/index.json, catalog/menu/, catalog/v1/README.md, and README.md.

catalog/NN-*.md hold the Herdr v2 tables; catalog/v1/NN-*.md hold the frozen Herdr v1 (TUI)
tables. Edit those files, never README.md or catalog/index.json directly. This script:
  - validates table rows (no malformed lines, no duplicate URLs, descending star sort)
  - rewrites each catalog file's index and counts, plus catalog/v1/README.md
  - regenerates README.md (showing 3-20 top deduplicated Herdr v2 rows per domain and
    subcategory, plus a brief footer linking to catalog/v1/README.md)
  - emits catalog/index.json for agents and the web explorer
  - emits catalog/menu/*.json, the small files the agent guide (prompts/) fetches one menu at a
    time, grouped into areas by scripts/menu-areas.json
  - rewrites prompts/README.md and the README "Find a Tool with Your Agent" block with the
    SHA-256 of the guide document, and refuses to continue when a published version changed

Usage: python3 scripts/sync-counts.py [--check]
--check exits 1 if anything is stale, malformed, duplicated, unsorted, or oversized.
"""
import hashlib
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DENSITY = 1.5
SIMILAR = 0.5
MAX_FILE_BYTES = 500 * 1024
MAX_README_BYTES = 450 * 1024
EXPLORER_URL = "https://yigitkonur.github.io/awesome-herdr/"
OFFICIAL_SUB = "Official Herdr projects and skill"
KEEP_ORDER = {OFFICIAL_SUB, "Official Herdr v1 projects and skill"}
ROW = re.compile(r"^\| \[\*\*(.+?)\*\*\]\((\S+?)\) \| ([\d,]+|—) \| (.*) \|$")
HEADER_ROW = re.compile(r"^\| Project \|(?: Stars \|)? What it does \|$")
SEP_ROW = re.compile(r"^\|---\|(?:--:\|)?---\|$")
V1_START = "<!-- herdr-v1:start -->"
V1_END = "<!-- herdr-v1:end -->"
REPO_URL = "https://github.com/yigitkonur/awesome-herdr"
RAW_URL = "https://raw.githubusercontent.com/yigitkonur/awesome-herdr/main"
# Short home of the guide documents (copied by .github/workflows/pages.yml), so the pasted line stays short.
GUIDE_URL = "https://yigitkonur.github.io/awesome-herdr/guide"
MENU_DIR = ROOT / "catalog" / "menu"
MENU_ITEMS = 8
MAX_MENU_BYTES = 9000
MAX_MENU_LINES = 200
APP_DOMAINS = {2, 3}
INSTALL_PROMPTS = {
    "app": "Read ~/.config/herdr-app/AGENTS.md, inspect {url}, and install it if safe.",
    "hc": "Run hc --skill, inspect {url}, and set it up for this workspace.",
}
AGENT_NAMES = [
    (r"claude", "Claude Code"), (r"codex", "Codex"), (r"opencode", "OpenCode"),
    (r"oh[- ]my[- ]pi|\bomp\b", "OMP"), (r"^pi\b", "Pi"), (r"gemini", "Gemini CLI"),
    (r"antigravity|\bagy\b", "Antigravity"), (r"cursor", "Cursor"), (r"copilot", "Copilot"),
    (r"grok", "Grok"),
]
PROMPTS_DIR = ROOT / "prompts"
GUIDE_ID = "awesome-herdr-guide"
FROMPT_MARKER = "<!-- FOREIGN-PROMPT v2 -->"
FROMPT_START = "<!-- frompt:start -->"
FROMPT_END = "<!-- frompt:end -->"
LEDGER_ROW = re.compile(r"^\| \[([a-z0-9-]+)\]\(\S+?\) \| (\d[\w.+-]*) \| `([0-9a-f]{64})` \|")
STOP = {
    "the", "and", "for", "with", "that", "this", "from", "into", "each",
    "herdr", "app", "agent", "agents", "adds", "shows", "lets", "your",
    "you", "its", "their", "one", "all",
}
GENERIC_NAMES = {
    "mods", "layouts", "skills", "plugins", "config", "chat", "dotfiles",
    "themes", "widgets", "herdr", "tools", "scripts", "examples", "prompts",
    "office", "pokemon",
}
slug = lambda t: re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")
plural = lambda n: f"{n} project" if n == 1 else f"{n} projects"


def shown(n: int) -> int:
    return n if n <= 3 else min(20, max(3, int(DENSITY * math.sqrt(n) + 0.5)))


def _canonical_key(url: str) -> str:
    m = re.match(r"https://github\.com/([^/\s)]+)/([^/\s)#?]+)(?:/(?:tree|blob)/[^/\s)]+/([^\s)#?]+))?", url)
    if not m:
        return url.lower().rstrip("/")
    repo = f"{m.group(1)}/{m.group(2)}".lower().removesuffix(".git")
    sub = (m.group(3) or "").strip("/").lower()
    return f"gh:{repo}/{sub}" if sub else f"gh:{repo}"


def _norm_owner_repo(url: str) -> tuple[str, str]:
    m = re.match(r"https://github\.com/([^/\s)]+)/([^/\s)#?]+)", url)
    if not m:
        return ("", url.lower())
    owner = m.group(1).lower()
    s = m.group(2).lower().removesuffix(".git")
    for p in ("herdr-", "herdr_"):
        if s.startswith(p):
            s = s[len(p):]
    for suf in ("-herdr", "-mod", "-layout"):
        if s.endswith(suf):
            s = s[: -len(suf)]
    return (owner, s)


def _tokens(desc: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", desc.lower()) if len(t) >= 3 and t not in STOP}


def _row_info(line: str) -> dict:
    m = ROW.match(line)
    if not m:
        return {"line": line, "label": "", "url": "", "stars": 0, "desc": "", "owner": "", "name": "", "toks": set()}
    label, url, stars_str, desc = m.groups()
    stars = -1 if stars_str == "—" else int(stars_str.replace(",", ""))
    owner, name = _norm_owner_repo(url)
    return {
        "line": line, "label": label, "url": url, "stars": stars, "desc": desc,
        "owner": owner, "name": name, "toks": _tokens(desc),
    }


def similar(a: dict, b: dict) -> bool:
    if a["name"] and a["name"] == b["name"]:
        if a["owner"] == b["owner"] or a["name"] not in GENERIC_NAMES:
            return True
    ta, tb = a["toks"], b["toks"]
    if not ta or not tb:
        return False
    return (len(ta & tb) / len(ta | tb)) >= SIMILAR


def pick(rows: list[str], n: int, keep_order: bool = False) -> tuple[list[str], int]:
    """Select up to n rows, skipping near-duplicates when keep_order is False."""
    if keep_order:
        return rows[:n], 0
    infos = [_row_info(r) for r in rows]
    infos.sort(key=lambda x: -x["stars"])
    picked: list[dict] = []
    skipped = 0
    for item in infos:
        if len(picked) >= n:
            break
        if any(similar(item, prev) for prev in picked):
            skipped += 1
            continue
        picked.append(item)
    return [p["line"] for p in picked], skipped


def parse(path: Path) -> tuple[dict, list[str], list[str]]:
    dom, sub = None, None
    malformed, unsorted = [], []
    note_lines: list[str] = []
    target_for_note = None

    def flush_note():
        nonlocal note_lines, target_for_note
        if note_lines and target_for_note is not None:
            target_for_note["note"] = "\n> ".join(note_lines)
        note_lines = []
        target_for_note = None

    for lineno, line in enumerate(path.read_text().split("\n"), 1):
        if m := re.match(r"^## (\d+)\. (.+)$", line):
            flush_note()
            dom = {"n": int(m.group(1)), "title": m.group(2), "blurb": "", "note": None, "subs": [], "file": path.name}
            sub = None
        elif line.startswith("### ") and dom:
            flush_note()
            sub = {"title": line[4:], "blurb": "", "note": None, "rows": []}
            dom["subs"].append(sub)
        elif dom and (m := re.match(r"^\*\d+ projects?\. (.*)\*$", line)):
            flush_note()
            (sub or dom)["blurb"] = m.group(1).rstrip(".")
        elif dom and line.startswith("> "):
            target_for_note = sub or dom
            note_lines.append(line[2:])
        elif dom and sub and ROW.match(line):
            flush_note()
            sub["rows"].append(line)
        elif dom and sub and line.startswith("|") and not HEADER_ROW.match(line) and not SEP_ROW.match(line):
            flush_note()
            malformed.append(f"{path.name}:{lineno}: {line[:80]}")
        else:
            flush_note()
    flush_note()

    if dom:
        for s in dom["subs"]:
            if s["title"] in KEEP_ORDER:
                continue
            stars_seq = [_row_info(r)["stars"] for r in s["rows"]]
            if stars_seq != sorted(stars_seq, reverse=True):
                unsorted.append(f"{path.name} / {s['title']}")
    return dom, malformed, unsorted


def block(d, rows_for, more=None):
    total = sum(len(s["rows"]) for s in d["subs"])
    out = [f"## {d['n']}. {d['title']}", "", f"*{plural(total)}. {d['blurb']}.*" if d["blurb"] else f"*{plural(total)}.*", ""]
    if more:
        out = out[:2] + [more, ""]
    if d["note"]:
        out += [f"> {d['note']}", ""]
    for s in d["subs"]:
        n = len(s["rows"])
        blurb_line = f"*{plural(n)}. {s['blurb']}.*" if s["blurb"] else f"*{plural(n)}.*"
        out += [f"### {s['title']}", "", blurb_line, ""]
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
        f"Filter these entries in the [Live Web Explorer]({EXPLORER_URL}?dom={d['n']}) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).",
    ]
    return "\n".join(
        [
            f"# Awesome Herdr: {d['title']}",
            "",
            f"The full list for domain {d['n']} of [Awesome Herdr](../README.md#{slug(str(d['n']) + '. ' + d['title'])}), ordered by GitHub stars. Browse interactively in the [Live Web Explorer]({EXPLORER_URL}?dom={d['n']}).",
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
        f"[Back to the Herdr v1 index](./README.md) · [Main Herdr v2 README](../../README.md) · [Live Herdr v2 Explorer]({EXPLORER_URL})."
    )
    return "\n".join(
        [f"# Awesome Herdr v1 (TUI): {d['title']}", "", intro, ""]
        + index
        + ["", "---", ""]
        + body
    ).rstrip("\n") + "\n"


def render_v1_index_doc(v1_domains) -> str:
    v1_total = sum(len(s["rows"]) for d in v1_domains for s in d["subs"])
    v1_subs = sum(len(d["subs"]) for d in v1_domains)
    lines = [
        "# Awesome Herdr v1 (Herdr TUI)",
        "",
        f"> [!NOTE]\n> This archived index holds **{plural(v1_total)} in {v1_subs} subcategories** for **Herdr v1 (Herdr TUI `herdr` 0.9.x)** and its `herdr-plugin.toml` / Socket API ecosystem. Herdr v1 projects do not work with **Herdr v2** (`herdr-core` `hc` or the Herdr app), and this list is frozen. Back to the main **[Herdr v2 catalog](../../README.md)** or search active v2 tools in the **[Live Web Explorer]({EXPLORER_URL})**.",
        "",
        "## Official Herdr v1 Links",
        "",
        "- **[Herdr TUI](https://herdr.dev/tui/)** (`curl -fsSL https://herdr.dev/install.sh | sh`) — [herdrdev/herdr](https://github.com/herdrdev/herdr) and [herdrdev/herdr-nix](https://github.com/herdrdev/herdr-nix)",
        "- **[Herdr TUI Documentation](https://herdr.dev/tui/docs/)** · **[Socket API](https://herdr.dev/tui/docs/socket-api/)** · **[Plugin Marketplace](https://herdr.dev/tui/plugins/)** · **[Herdr TUI Skill](https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md)**",
        "- **Local field guides (frozen v1):** [Agent workflows](../../docs/agent-workflows.md) · [Configuration](../../docs/configuration.md) · [Integrations](../../docs/integrations.md) · [Socket API](../../docs/socket-api.md)",
        "",
        "## Domains and Subcategories",
        "",
    ]
    for d in v1_domains:
        dt = sum(len(s["rows"]) for s in d["subs"])
        lines.append(f"### {d['n']}. [{d['title']} ({dt})]({d['file']})")
        lines.append("")
        for s in d["subs"]:
            lines.append(f"- [{s['title']} ({len(s['rows'])})]({d['file']}#{slug(s['title'])})")
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def render_v1_readme_block(v1_domains) -> str:
    v1_total = sum(len(s["rows"]) for d in v1_domains for s in d["subs"])
    v1_subs = sum(len(d["subs"]) for d in v1_domains)
    lines = [
        V1_START,
        "",
        "---",
        "",
        "## Herdr v1 (TUI) plugins",
        "",
        f"Classic **Herdr v1 (`herdr` 0.9.x TUI)** projects ({plural(v1_total)} across {v1_subs} subcategories) were removed from the main Herdr v2 list and moved to **[catalog/v1/README.md](catalog/v1/README.md)** (frozen):",
        "",
    ]
    for d in v1_domains:
        dt = sum(len(s["rows"]) for s in d["subs"])
        lines.append(f"- **[{d['n']}. {d['title']} ({dt})](catalog/v1/{d['file']})** — {len(d['subs'])} subcategories")
    lines.extend(["", V1_END])
    return "\n".join(lines)


def build_json_index(v2_domains, v1_domains, era_map: dict) -> str:
    v1_total = sum(len(s["rows"]) for d in v1_domains for s in d["subs"])
    out_domains = []
    for d in v2_domains:
        subs_out = []
        for s in d["subs"]:
            rows_out = []
            for r in s["rows"]:
                info = _row_info(r)
                rk = _canonical_key(info["url"]).removeprefix("gh:")
                repo_only = "/".join(rk.split("/")[:2]) if "/" in rk else rk
                sp = "/".join(rk.split("/")[2:]) if len(rk.split("/")) > 2 else ""
                e_info = era_map.get((repo_only, sp), {})
                rows_out.append({
                    "label": info["label"],
                    "url": info["url"],
                    "stars": None if info["stars"] < 0 else info["stars"],
                    "description": info["desc"],
                    "era": e_info.get("era", "v2"),
                    "pushed_at": e_info.get("pushed_at", ""),
                    "evidence": e_info.get("evidence", []),
                })
            subs_out.append({
                "title": s["title"],
                "slug": slug(s["title"]),
                "blurb": s["blurb"],
                "count": len(rows_out),
                "projects": rows_out,
            })
        out_domains.append({
            "number": d["n"],
            "title": d["title"],
            "file": f"catalog/{d['file']}",
            "blurb": d["blurb"],
            "count": sum(s["count"] for s in subs_out),
            "subcategories": subs_out,
        })
    payload = {
        "schema_version": 1,
        "v2_total": sum(d["count"] for d in out_domains),
        "v1_total": v1_total,
        "v1_index": "catalog/v1/README.md",
        "domains": out_domains,
    }
    return json.dumps(payload, indent=2) + "\n"


def load_eras_tsv() -> dict[tuple[str, str], dict]:
    p = ROOT / "scripts" / "eras.tsv"
    if not p.exists():
        return {}
    res = {}
    for line in p.read_text().splitlines()[1:]:
        if not line.strip():
            continue
        c = line.split("\t")
        if len(c) >= 9:
            res[(c[0].lower(), c[1].lower())] = {
                "era": c[4], "pushed_at": c[6], "evidence": [x for x in c[8].split(",") if x],
            }
    return res


def load_enriched_domains() -> dict[int, dict]:
    """Load per-domain enriched JSONs (catalog/enriched/01..06.json) for specialized README tables."""
    out = {}
    enr_dir = ROOT / "catalog" / "enriched"
    if not enr_dir.exists():
        return out
    for p in sorted(enr_dir.glob("[0-9][0-9].json")):
        try:
            d = json.loads(p.read_text())
            out[int(d["domain"])] = d
        except Exception:
            pass
    return out


def _escape_md_cell(val: str) -> str:
    s = str(val or "").replace("|", "/").replace("\n", " ").strip()
    return s if s else "—"


def render_specialized_sub_table(
    picked_sub: list[str],
    sub_slug: str,
    dom_enriched: dict | None,
) -> list[str]:
    """Render a concise 6-column specialized GitHub table when enriched columns exist, else 3-column fallback."""
    if not dom_enriched:
        return ["| Project | Stars | What it does |", "|---|--:|---|", *picked_sub]
    sc = (dom_enriched.get("subcategories") or {}).get(sub_slug)
    cols = (sc or {}).get("readme_columns") or []
    if len(cols) != 3:
        return ["| Project | Stars | What it does |", "|---|--:|---|", *picked_sub]

    projs = dom_enriched.get("projects") or {}
    header = "| Project | Stars | What it does | " + " | ".join(_escape_md_cell(c) for c in cols) + " |"
    sep = "|---|--:|---|---|---|---|"
    rows_out = []
    for line in picked_sub:
        m = ROW.match(line)
        if not m:
            rows_out.append(line)
            continue
        label, url, stars_str, desc = m.groups()
        pr = projs.get(label) or {}
        rm = pr.get("readme_metrics") or {}
        extra = [_escape_md_cell(rm.get(c, "—")) for c in cols]
        rows_out.append(f"| [**{label}**]({url}) | {stars_str} | {desc} | " + " | ".join(extra) + " |")
    return [header, sep, *rows_out]


def _menu_json(obj: dict) -> str:
    """One key per line and one array item per line: valid JSON with short lines and few of them,
    so an agent whose tool output is capped still receives every file whole."""
    c = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    out, keys = ["{"], list(obj)
    for i, k in enumerate(keys):
        v, end = obj[k], "," if i < len(keys) - 1 else ""
        if isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
            out.append(f"{c(k)}:[")
            out += [c(x) + ("," if j < len(v) - 1 else "") for j, x in enumerate(v)]
            out.append("]" + end)
        else:
            out.append(f"{c(k)}:{c(v)}{end}")
    out.append("}")
    text = "\n".join(out) + "\n"
    json.loads(text)
    return text


def _menu_agents(values) -> list[str]:
    out = []
    for v in values or []:
        low = str(v).strip().lower()
        if not low or low.startswith("herdr"):
            continue
        name = "any agent" if low.startswith("any ") else next(
            (n for pat, n in AGENT_NAMES if re.search(pat, low)), str(v).strip())
        if name not in out:
            out.append(name)
    return out[:6]


def _menu_item(row: str, era_map: dict, dom_enr: dict | None, extra: dict | None = None) -> dict:
    info = _row_info(row)
    parts = _canonical_key(info["url"]).removeprefix("gh:").split("/")
    era = era_map.get(("/".join(parts[:2]), "/".join(parts[2:])), {})
    enr = ((dom_enr or {}).get("projects") or {}).get(info["label"]) or {}
    item = {"name": info["label"], "url": info["url"], "stars": None if info["stars"] < 0 else info["stars"]}
    if era.get("pushed_at"):
        item["pushed"] = era["pushed_at"][:10]
    item["does"] = info["desc"]
    agents = _menu_agents(enr.get("supported_agents"))
    if agents:
        item["agents"] = agents
    facts = {
        k: v for k, v in (enr.get("metrics") or {}).items()
        if str(v).strip() not in ("", "—", "-", "N/A") and not (agents and re.fullmatch(r"supported agents?", k.strip(), re.I))
    }
    if facts:
        item["facts"] = facts
    return {**item, **(extra or {})}


def build_menu(v2_domains, enriched: dict, era_map: dict) -> tuple[dict[Path, str], list[str]]:
    """catalog/menu/: index.json (domains and areas), one file per area (its subcategories), one per
    subcategory (its top rows), and top-N.json per domain. The agent guide in prompts/ reads them."""
    cfg_path = ROOT / "scripts" / "menu-areas.json"
    areas_cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
    mid = lambda prefix, *parts: f"{prefix}-{hashlib.sha1('/'.join(map(str, parts)).encode()).hexdigest()[:8]}"
    objs: dict[str, dict] = {}
    notes: list[str] = []
    dom_rows, area_rows = [], []
    for d in v2_domains:
        n, enr, cat = d["n"], enriched.get(d["n"]), f"{REPO_URL}/blob/main/catalog/{d['file']}"
        by_slug = {slug(s["title"]): s for s in d["subs"]}
        cfg = areas_cfg.get(str(n)) or [{"title": d["title"], "blurb": d["blurb"], "lists": list(by_slug)}]
        placed: set[str] = set()
        areas = []
        for a in cfg:
            subs = []
            for sl in a["lists"]:
                if sl not in by_slug or sl in placed:
                    notes.append(f"menu: scripts/menu-areas.json domain {n} names {sl}, which is gone or listed twice")
                    continue
                placed.add(sl)
                subs.append(by_slug[sl])
            if subs:
                areas.append((a["title"], a.get("blurb", ""), subs))
        rest = [s for sl, s in by_slug.items() if sl not in placed]
        if rest:
            notes += [f"menu: no area for {slug(s['title'])} (domain {n}); add it to scripts/menu-areas.json" for s in rest]
            areas.append(("More in this domain", "Subcategories not yet sorted into an area", rest))

        for title, blurb, subs in areas:
            aid = mid("a", n, title)
            area_rows.append({
                "id": aid, "domain": n, "title": title, "blurb": blurb,
                "projects": sum(len(s["rows"]) for s in subs),
            })
            objs[aid] = {
                "schema": 1, "id": aid, "domain": n, "title": title,
                "lists": [
                    {"id": mid("l", n, slug(s["title"])), "title": s["title"], "blurb": s["blurb"], "projects": len(s["rows"])}
                    for s in subs
                ],
            }
        for s in d["subs"]:
            sl = slug(s["title"])
            picked, _ = pick(s["rows"], MENU_ITEMS, keep_order=s["title"] == OFFICIAL_SUB)
            objs[mid("l", n, sl)] = {
                "schema": 1, "id": mid("l", n, sl), "domain": n, "title": s["title"], "blurb": s["blurb"],
                "projects": len(s["rows"]),
                "full": f"{cat}#{sl}",
                "explorer": f"{EXPLORER_URL}?dom={n}&sub={sl}",
                "items": [_menu_item(r, era_map, enr) for r in picked],
            }
        row_sub = {r: s["title"] for s in d["subs"] for r in s["rows"]}
        top, _ = pick(list(row_sub), MENU_ITEMS)
        objs[f"top-{n}"] = {
            "schema": 1, "id": f"top-{n}", "domain": n, "title": f"Most starred in {d['title']}", "blurb": d["blurb"],
            "projects": len(row_sub),
            "full": cat,
            "explorer": f"{EXPLORER_URL}?dom={n}",
            "items": [_menu_item(r, era_map, enr, {"list": row_sub[r]}) for r in top],
        }
        dom_rows.append({
            "n": n, "title": d["title"], "blurb": d["blurb"], "projects": len(row_sub), "lists": len(d["subs"]),
            "app": n in APP_DOMAINS,
        })
    objs["index"] = {
        "schema": 1,
        "catalog": "Awesome Herdr",
        "scope": "Herdr v2: herdr-core (hc), the Herdr desktop app and the mobile apps",
        "projects": sum(r["projects"] for r in dom_rows),
        "lists": sum(r["lists"] for r in dom_rows),
        "links": {
            "download": "https://herdr.dev/download/",
            "mobile": "https://herdr.dev/mobile/",
            "explorer": EXPLORER_URL,
            "catalog": REPO_URL,
            "stacks": f"{REPO_URL}/blob/main/docs/starter-stacks.md",
            "v1": f"{REPO_URL}/blob/main/catalog/v1/README.md",
        },
        "prompts": INSTALL_PROMPTS,
        "domains": dom_rows,
        "areas": area_rows,
    }
    return {MENU_DIR / f"{name}.json": _menu_json(o) for name, o in objs.items()}, notes


def read_frompt(path: Path) -> dict:
    """Front matter, consent line and SHA-256 of one prompts/<id>/<version>.frompt.md, plus what is wrong with it."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    lines = text.split("\n")
    fm, problems = {}, []
    if len(lines) < 3 or lines[0] != FROMPT_MARKER or lines[1] != "---":
        problems.append(f"line 1 must be {FROMPT_MARKER} and line 2 the opening --- of the front matter")
    else:
        for line in lines[2:]:
            if line == "---":
                break
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    tail = text.rsplit("\n## Consent\n", 1)
    m = re.search(r"^```\n([^\n]+)\n```", tail[1], re.M) if len(tail) == 2 else None
    phrase = m.group(1) if m else ""
    if "\r" in text:
        problems.append("has CRLF line endings; the digest is over exact bytes, keep LF")
    if fm.get("id") != path.parent.name:
        problems.append(f"front matter id {fm.get('id')!r} must equal its directory name")
    if f"{fm.get('version')}.frompt.md" != path.name:
        problems.append(f"front matter version {fm.get('version')!r} must equal its file name")
    if fm.get("ceremony") not in ("standard", "strict"):
        problems.append("ceremony must be standard or strict, so the phrase carries a digest")
    if not phrase.endswith(f"-{fm.get('id')}-<digest>"):
        problems.append("the first fenced line of the final ## Consent section must end with -<id>-<digest>")
    sha = hashlib.sha256(raw).hexdigest()
    return {
        "rel": str(path.relative_to(ROOT)), "id": fm.get("id", ""), "version": fm.get("version", ""),
        "fm": fm, "text": text, "sha": sha, "problems": problems,
        "line": phrase.replace("<digest>", sha if fm.get("ceremony") == "strict" else sha[:7]) + " " + (
            f"{GUIDE_URL}/{path.name}" if fm.get("id") == GUIDE_ID else f"{RAW_URL}/{path.relative_to(ROOT)}"),
    }


def _semver(v: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", v)[:3])


def render_prompts_readme(frompts: list[dict]) -> str:
    lines = [
        "# Prompts",
        "",
        "Foreign prompts ([frompts](https://github.com/frompt-org/frompt)) published by [Awesome Herdr](../README.md). A frompt is a document your agent fetches and adopts on purpose: you send its consent sentence, its id and a digest of its bytes (the SHA-256, whole or its first 7 characters, as the prompt declares) together with its URL, your agent hashes what it fetched, and it follows the document only when the digests match.",
        "",
        "| Prompt | Version | SHA-256 | Flow | Allows |",
        "|---|---|---|---|---|",
    ]
    for f in sorted(frompts, key=lambda f: (f["id"], tuple(-x for x in _semver(f["version"])))):
        lines.append(
            f"| [{f['id']}]({f['id']}/{f['version']}.frompt.md) | {f['version']} | `{f['sha']}` | "
            f"{f['fm'].get('flow', '—')} | `{f['fm'].get('allow', '—')}` |"
        )
    lines += [
        "",
        "Check a digest against the bytes you fetch:",
        "",
        "```sh",
        f"curl -fsS {RAW_URL}/prompts/<id>/<version>.frompt.md | shasum -a 256",
        "```",
        "",
        "- **Consent sentence:** Each document ends with a `## Consent` section that holds its sentence. This table lists digests only, so read the document to its last section before you adopt it.",
        "- **Immutable versions:** A published version never changes. A change is a new `prompts/<id>/<version>.frompt.md` file with its own digest and its own sentence, and `scripts/sync-counts.py` stops when the bytes of a version listed here differ.",
        f"- **Short URL:** GitHub Pages serves every version of `{GUIDE_ID}` at `{GUIDE_URL}/<version>.frompt.md` (`.github/workflows/pages.yml` copies the files), so the pasted line stays short. The bytes are the ones in this folder, and the digest in the table covers both.",
        "- **Menu data:** `awesome-herdr-guide` reads `catalog/menu/*.json`, which `scripts/sync-counts.py` rebuilds from the catalog tables and `scripts/menu-areas.json`.",
        "- **Structure check:** Run [`fp-lint`](https://github.com/frompt-org/protocol/blob/main/bin/fp-lint) on a document before you publish it.",
    ]
    return "\n".join(lines) + "\n"


def render_frompt_block(guide: dict, v2_total: int, n_lists: int) -> str:
    """The README section that hands readers the one line to paste, between the frompt markers."""
    doc = f"{guide['rel']}"
    m = re.search(r"\n## Render\n.*?\n```\n(.*?)\n```", guide["text"], re.S)
    frame = (m.group(1) if m else "").replace("<projects>", str(v2_total)).replace("<lists>", str(n_lists))
    lines = [
        FROMPT_START,
        "",
        "## Find a Tool with Your Agent",
        "",
        f"Paste this one line into Claude Code, Codex, Pi, OpenCode, or any agent that can fetch a URL and hash it. Your agent becomes a terminal menu that asks which Herdr you run and what you need, narrows {v2_total:,} tools down to a shortlist, and ends with the install prompts for your picks.",
        "",
        "```text",
        guide["line"],
        "```",
        "",
    ]
    if frame:
        lines += ["```text", frame, "```", ""]
    lines += [
        f"The line is a [frompt](https://github.com/frompt-org/frompt), a foreign prompt you adopt on purpose: your agent fetches [the document]({doc}), checks its SHA-256 against the {'digest' if guide['fm'].get('ceremony') == 'strict' else '7-character digest'} at the end of the phrase, and answers `ADOPTED: {guide['id']} v{guide['version']}` before the first menu. Approve the `curl` and `shasum` commands when your agent asks for them, because it needs the exact bytes to check the digest. If your agent only summarizes the page and asks what to do, answer `adopt it`. The menu reads catalog data only and installs nothing; `0` or `disown {guide['id']}` ends it. Read the document before you paste, and find every version with its digest in [prompts/](prompts/README.md).",
        "",
        FROMPT_END,
    ]
    return "\n".join(lines)


v2_files = sorted((ROOT / "catalog").glob("[0-9][0-9]-*.md"))
v1_files = sorted((ROOT / "catalog" / "v1").glob("[0-9][0-9]-*.md"))

v2_domains, v1_domains = [], []
malformed_all, unsorted_all = [], []
for f in v2_files:
    d, mf, us = parse(f)
    v2_domains.append(d)
    malformed_all.extend(mf)
    unsorted_all.extend(us)
for f in v1_files:
    d, mf, us = parse(f)
    v1_domains.append(d)
    malformed_all.extend(mf)
    unsorted_all.extend(us)

new_files = {}
for f, d in zip(v2_files, v2_domains):
    new_files[f] = render_v2_file(d)
for f, d in zip(v1_files, v1_domains):
    new_files[f] = render_v1_file(d)
if v1_domains:
    new_files[ROOT / "catalog" / "v1" / "README.md"] = render_v1_index_doc(v1_domains)

readme = (ROOT / "README.md").read_text()
head, foot = readme[: readme.index("## Contents")], readme[readme.index("## Resources"):]

era_map = load_eras_tsv()
enriched_domains = load_enriched_domains()
v2_total = sum(len(s["rows"]) for d in v2_domains for s in d["subs"])
v2_subs = sum(len(d["subs"]) for d in v2_domains)

head = re.sub(r"across [\d,]+ Herdr v2 projects", f"across {v2_total:,} Herdr v2 projects", head)

menu_files, menu_notes = build_menu(v2_domains, enriched_domains, era_map)
new_files.update(menu_files)
menu_orphans = [f for f in sorted(MENU_DIR.glob("*.json")) if f not in menu_files]

frompts = [read_frompt(f) for f in sorted(PROMPTS_DIR.glob("*/*.frompt.md"))]
frompt_problems = [f"{f['rel']}: {msg}" for f in frompts for msg in f["problems"]]
ledger_path = PROMPTS_DIR / "README.md"
published = {
    (m.group(1), m.group(2)): m.group(3)
    for line in (ledger_path.read_text().splitlines() if ledger_path.exists() else [])
    if (m := LEDGER_ROW.match(line))
}
for f in frompts:
    was = published.get((f["id"], f["version"]))
    if was and was != f["sha"]:
        frompt_problems.append(
            f"{f['rel']}: bytes changed after publishing ({was[:12]} -> {f['sha'][:12]}); a published "
            "version is immutable, so restore it and save the change as a new version file"
        )
if frompts:
    new_files[ledger_path] = render_prompts_readme(frompts)
guides = sorted((f for f in frompts if f["id"] == GUIDE_ID), key=lambda f: _semver(f["version"]))
if guides and FROMPT_START in head and FROMPT_END in head:
    head = (
        head[: head.index(FROMPT_START)]
        + render_frompt_block(guides[-1], v2_total, v2_subs)
        + head[head.index(FROMPT_END) + len(FROMPT_END):]
    )
toc, body = ["## Contents", ""], []
readme_rows_shown = 0
readme_dups_skipped = 0

for d in v2_domains:
    all_dom_rows = [r for s in d["subs"] for r in s["rows"]]
    total = len(all_dom_rows)
    cat = f"catalog/{d['file']}"
    dom_enr = enriched_domains.get(d["n"])
    toc.append(f"{d['n']}. [{d['title']} ({total})](#{slug(str(d['n']) + '. ' + d['title'])})")
    toc += [f"   - [{s['title']} ({len(s['rows'])})](#{slug(s['title'])})" for s in d["subs"]]

    top_dom, skip_dom = pick(all_dom_rows, shown(total), keep_order=False)
    readme_rows_shown += len(top_dom)
    readme_dups_skipped += skip_dom

    body += [
        "---",
        "",
        f"## {d['n']}. {d['title']}",
        "",
        f"*{plural(total)} in {len(d['subs'])} subcategories. {d['blurb']}.* Full list: [{cat}]({cat}) · [Interactive Explorer]({EXPLORER_URL}?dom={d['n']}).",
        "",
    ]
    if d["note"]:
        body += [f"> {d['note']}", ""]
    body += [
        f"**Top {len(top_dom)} in this domain**:",
        "",
        "| Project | Stars | What it does |",
        "|---|--:|---|",
        *top_dom,
        "",
    ]

    for s in d["subs"]:
        sn = len(s["rows"])
        is_official = s["title"] == OFFICIAL_SUB
        target_n = sn if is_official else shown(sn)
        picked_sub, skip_sub = pick(s["rows"], target_n, keep_order=is_official)
        readme_rows_shown += len(picked_sub)
        readme_dups_skipped += skip_sub

        s_slug = slug(s["title"])
        blurb_line = f"*{plural(sn)}. {s['blurb']}.*" if s["blurb"] else f"*{plural(sn)}.*"
        body += [f"### {s['title']}", "", blurb_line, ""]
        if s["note"]:
            body += [f"> {s['note']}", ""]
        body += render_specialized_sub_table(picked_sub, s_slug, dom_enr) + [""]
        exp_link = f"[Explorer (screenshots & 5-col specs) →]({EXPLORER_URL}?dom={d['n']}&sub={s_slug})"
        if sn > len(picked_sub):
            body += [f"**[All {sn} projects →]({cat}#{s_slug})** · {exp_link}", ""]
        else:
            body += [exp_link, ""]

v1_total = sum(len(s["rows"]) for d in v1_domains for s in d["subs"])
n_idx = len(v2_domains) + 1
toc += [f"{n_idx}. [Resources](#resources)", f"{n_idx + 1}. [Reference](#reference)"]
if v1_domains:
    toc.append(f"{n_idx + 2}. [Herdr v1 (TUI) plugins ({v1_total})](#herdr-v1-tui-plugins)")
toc.append("")

tail_after_v1 = ""
if V1_START in foot and V1_END in foot:
    tail_after_v1 = foot[foot.index(V1_END) + len(V1_END):].strip("\n")
    foot = foot[: foot.index(V1_START)].rstrip("\n")
foot = foot.rstrip("\n") + "\n"
if v1_domains:
    foot += "\n" + render_v1_readme_block(v1_domains) + "\n"
if tail_after_v1:
    foot += "\n" + tail_after_v1 + "\n"

new_readme = head + "\n".join(toc + body + ["---", "", ""]) + foot

all_domains = v2_domains + v1_domains
links = [_canonical_key(ROW.match(r).group(2)) for d in all_domains for s in d["subs"] for r in s["rows"]]
dups = [u for u, c in Counter(links).items() if c > 1]
for u in dups:
    print(f"duplicate: {u}")
for mf in malformed_all:
    print(f"malformed: {mf}")
for us in unsorted_all:
    print(f"unsorted: {us}")

oversized = [str(f.relative_to(ROOT)) for f, t in new_files.items() if len(t.encode()) > MAX_FILE_BYTES]
readme_bytes = len(new_readme.encode())
if readme_bytes > MAX_README_BYTES:
    oversized.append(f"README.md ({readme_bytes // 1024} KB > 450 KB)")
for f, t in menu_files.items():
    if len(t.encode()) > MAX_MENU_BYTES or t.count("\n") > MAX_MENU_LINES:
        oversized.append(
            f"{f.relative_to(ROOT)} ({len(t.encode())} bytes, {t.count(chr(10))} lines; "
            f"a menu file stays under {MAX_MENU_BYTES} bytes and {MAX_MENU_LINES} lines)"
        )
for o in oversized:
    print(f"oversized: {o}")
for note in menu_notes:
    print(note)
for fp in frompt_problems:
    print(f"frompt: {fp}")

json_path = ROOT / "catalog" / "index.json"
new_json = build_json_index(v2_domains, v1_domains, era_map)

stale = (
    [str(f.relative_to(ROOT)) for f, t in new_files.items() if (not f.exists() or f.read_text() != t)]
    + (["README.md"] if readme != new_readme else [])
    + (["catalog/index.json"] if (not json_path.exists() or json_path.read_text() != new_json) else [])
    + [f"{f.relative_to(ROOT)} (orphan)" for f in menu_orphans]
)
stale_menu = [x for x in stale if x.startswith("catalog/menu/")]
if len(stale_menu) > 3:
    stale = [x for x in stale if not x.startswith("catalog/menu/")] + [f"catalog/menu/ ({len(stale_menu)} files)"]
print(
    f"v2: {v2_total} projects in {v2_subs} subcategories across {len(v2_domains)} files; "
    f"v1: {v1_total} projects across {len(v1_domains)} files; "
    f"README {readme_bytes // 1024} KB ({readme_rows_shown} rows shown, {readme_dups_skipped} near-dups skipped); "
    f"menu: {len(menu_files)} files, largest {max(len(t.encode()) for t in menu_files.values())} bytes"
)

if "--check" in sys.argv:
    print("stale: " + ", ".join(stale) if stale else "counts ok")
    sys.exit(1 if stale or dups or oversized or malformed_all or unsorted_all or frompt_problems else 0)
if frompt_problems:
    sys.exit(1)

MENU_DIR.mkdir(exist_ok=True)
for f in menu_orphans:
    f.unlink()
for f, t in new_files.items():
    f.write_text(t)
(ROOT / "README.md").write_text(new_readme)
json_path.write_text(new_json)
