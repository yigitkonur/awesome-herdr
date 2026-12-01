#!/usr/bin/env python3
"""Verify every relative markdown link and #anchor across README, docs, and catalog files."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
slug = lambda t: re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")

md_files = (
    [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "CONTRIBUTING.md"]
    + sorted((ROOT / "docs").glob("*.md"))
    + sorted((ROOT / "catalog").rglob("*.md"))
)

headings = {}
for f in md_files:
    headings[f.resolve()] = {
        slug(m.group(1))
        for line in f.read_text().splitlines()
        if (m := re.match(r"^#{1,6}\s+(.+)$", line))
    }

broken = []
for f in md_files:
    body = re.sub(r"```.*?```|`[^`\n]+`", "", f.read_text(), flags=re.S)
    for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", body):
        target = m.group(1)
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        path_part, _, frag = target.partition("#")
        dest = (f.parent / path_part).resolve() if path_part else f.resolve()
        if not dest.exists():
            broken.append(f"{f.relative_to(ROOT)} -> {target} (missing target)")
        elif frag and dest.is_file() and frag not in headings.get(dest, set()):
            broken.append(f"{f.relative_to(ROOT)} -> {target} (missing anchor #{frag})")

print(f"Checked links in {len(md_files)} files; broken: {len(broken)}")
for b in broken:
    print("  BROKEN:", b)
sys.exit(1 if broken else 0)
