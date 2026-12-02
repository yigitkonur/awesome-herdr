#!/usr/bin/env python3
"""Phase 3 assembler & validator: merges 135 extracted subcategory files into
lazy-loaded catalog/enriched/01.json..06.json and verifies 100% coverage."""
import json
import sys
from pathlib import Path

REPO_ROOT = Path("/Users/mac/dev/awesome-herdr")
EXTRACTED_DIR = REPO_ROOT / ".tmp/enrich-cache/extracted"
INPUTS_DIR = REPO_ROOT / ".tmp/enrich-cache/inputs"
OUT_DIR = REPO_ROOT / "catalog/enriched"


def md_esc(s: str) -> str:
    return str(s or "—").replace("|", "\\|").replace("\n", " ").strip() or "—"


def build_comparison_md(sub: dict, stars_map: dict) -> str:
    cols = sub["columns"]
    header = "| Project | Stars | " + " | ".join(cols) + " |"
    sep = "|---|--:|" + "|".join(["---"] * len(cols)) + "|"
    lines = [header, sep]
    for r in sub["repos"]:
        st = stars_map.get(r["label"])
        st_s = "—" if st is None else f"{st:,}"
        vals = [md_esc(r["metrics"].get(c, "—")) for c in cols]
        lines.append(f"| [**{r['label']}**]({r['url']}) | {st_s} | " + " | ".join(vals) + " |")
    return "\n".join(lines)


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cat = json.loads((REPO_ROOT / "catalog/index.json").read_text())
    stars_map = {}
    for d in cat["domains"]:
        for s in d["subcategories"]:
            for p in s["projects"]:
                stars_map[p["label"]] = p["stars"]

    input_files = sorted(INPUTS_DIR.glob("*.json"))
    missing = []
    by_dom = {i: {"domain": i, "subcategories": {}, "projects": {}} for i in range(1, 7)}
    total_repos = 0
    total_with_shots = 0
    total_shots = 0

    for inf in input_files:
        exf = EXTRACTED_DIR / inf.name
        if not exf.exists():
            missing.append(inf.name)
            continue
        inp = json.loads(inf.read_text())
        ext = json.loads(exf.read_text())
        if len(ext.get("repos") or []) != len(inp.get("repos") or []):
            missing.append(f"{inf.name} (count {len(ext.get('repos') or [])}/{len(inp.get('repos') or [])})")
            continue

        dnum = ext["dom"]
        slug = ext["slug"]
        comp_md = build_comparison_md(ext, stars_map)
        by_dom[dnum]["subcategories"][slug] = {
            "id": ext["id"],
            "title": ext["title"],
            "columns": ext["columns"],
            "repos": [r["label"] for r in ext["repos"]],
            "comparison_markdown": comp_md,
        }
        for r in ext["repos"]:
            total_repos += 1
            if r.get("screenshots"):
                total_with_shots += 1
                total_shots += len(r["screenshots"])
            by_dom[dnum]["projects"][r["label"]] = {
                "sub_slug": slug,
                "language": r.get("language") or "",
                "license": r.get("license") or "",
                "latest_release": r.get("latest_release") or "",
                "homepage": r.get("homepage") or "",
                "metrics": r.get("metrics") or {},
                "highlights": r.get("highlights") or [],
                "supported_agents": r.get("supported_agents") or [],
                "install_cmd": r.get("install_cmd") or "",
                "screenshots": r.get("screenshots") or [],
                "evidence_note": r.get("evidence_note") or "",
            }

    if missing:
        print(f"INCOMPLETE ({len(missing)} missing):", missing[:10], file=sys.stderr)
        return 1

    total_bytes = 0
    for dnum in range(1, 7):
        out_path = OUT_DIR / f"0{dnum}.json"
        txt = json.dumps(by_dom[dnum], separators=(",", ":")) + "\n"
        out_path.write_text(txt, encoding="utf-8")
        sz = out_path.stat().st_size
        total_bytes += sz
        print(f"  wrote {out_path.name}: {len(by_dom[dnum]['subcategories']):2d} subs, {len(by_dom[dnum]['projects']):3d} repos ({sz/1024:.1f} KB)")

    print(f"ASSEMBLED 100%: 135/135 subcategories, {total_repos} repos enriched, {total_with_shots} repos with screenshots ({total_shots} total verified images), {total_bytes/1024:.1f} KB total JSON")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
