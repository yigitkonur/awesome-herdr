#!/usr/bin/env python3
"""Phase 1 deterministic fetcher for Awesome Herdr enrichment.

Fetches GitHub GraphQL metadata, READMEs, manifest snippets, and verifies real
screenshot URLs for all unique README-featured repos across all 135 subcategories.
Outputs cached raw repo JSONs and compact per-subcategory input bundles under
.tmp/enrich-cache/.
"""
import concurrent.futures
import io
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

REPO_ROOT = Path("/Users/mac/dev/awesome-herdr")
SPECS_PATH = Path("/Users/mac/.gemini/antigravity-cli/brain/17836f50-5c14-40db-a3ee-5998f60e2ccc/scratch/subcategory-prompts-135.json")
CACHE_ROOT = REPO_ROOT / ".tmp/enrich-cache"
RAW_DIR = CACHE_ROOT / "raw"
INPUTS_DIR = CACHE_ROOT / "inputs"

BAD_IMAGE_PATTERNS = re.compile(
    r"(?:shields\.io|badgen\.net|badge\.svg|/badge\b|codecov\.io|coveralls\.io|"
    r"star-history\.com|contrib\.rocks|avatars\.githubusercontent\.com|awesome\.re|"
    r"buymeacoffee|ko-fi|opencollective|patreon|twitter\.com|x\.com|discord\.gg|"
    r"github\.com/[^/]+/[^/]+/workflows/|github\.com/[^/]+/[^/]+/actions/workflows/|"
    r"visitor-badge|komarev\.com|hits\.seeyoufarm|vercel\.com/button|netlify\.com/img|"
    r"codespaces/badge|gitpod\.io/button|img\.youtube\.com|youtu\.be|vimeo\.com|"
    r"\.mp4(?:\?|$)|\.mov(?:\?|$)|\.webm(?:\?|$)|\.svg(?:\?|$))",
    re.I,
)

GH_URL_RE = re.compile(
    r"^https://github\.com/([^/\s]+)/([^/\s#?]+?)(?:\.git)?(?:/(?:tree|blob)/([^/\s]+)/([^\s#?]+))?/?$"
)


def parse_gh_url(url: str):
    m = GH_URL_RE.match(url.strip())
    if not m:
        return None
    owner, name, branch, subpath = m.groups()
    return {
        "owner": owner,
        "name": name,
        "repo_key": f"{owner.lower()}/{name.lower()}",
        "branch": branch or "",
        "subpath": (subpath or "").strip("/"),
    }


def gh_graphql(query: str) -> dict:
    p = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True,
        text=True,
        timeout=60,
    )
    if p.returncode != 0:
        raise RuntimeError(f"gh graphql failed: {p.stderr[:400]}")
    return json.loads(p.stdout)


def fetch_graphql_batch(repos: list[tuple[str, str]]) -> dict:
    """Batch up to 20 repos in a single GraphQL query."""
    blocks = []
    for idx, (owner, name) in enumerate(repos):
        o = json.dumps(owner)
        n = json.dumps(name)
        blocks.append(f"""
        r{idx}: repository(owner: {o}, name: {n}) {{
          nameWithOwner
          description
          homepageUrl
          stargazerCount
          pushedAt
          isArchived
          primaryLanguage {{ name }}
          licenseInfo {{ spdxId }}
          defaultBranchRef {{ name }}
          latestRelease {{ tagName }}
          repositoryTopics(first: 12) {{ nodes {{ topic {{ name }} }} }}
          tree: object(expression: "HEAD:") {{ ... on Tree {{ entries {{ name type }} }} }}
          readmeUpper: object(expression: "HEAD:README.md") {{ ... on Blob {{ text }} }}
          readmeLower: object(expression: "HEAD:readme.md") {{ ... on Blob {{ text }} }}
          readmeTitle: object(expression: "HEAD:Readme.md") {{ ... on Blob {{ text }} }}
          skillMd: object(expression: "HEAD:SKILL.md") {{ ... on Blob {{ text }} }}
          recipeMd: object(expression: "HEAD:RECIPE.md") {{ ... on Blob {{ text }} }}
          modJson: object(expression: "HEAD:mod.json") {{ ... on Blob {{ text }} }}
          pkgJson: object(expression: "HEAD:package.json") {{ ... on Blob {{ text }} }}
        }}""")
    query = "query {\n" + "\n".join(blocks) + "\n}"
    res = gh_graphql(query)
    out = {}
    data = res.get("data") or {}
    for idx, (owner, name) in enumerate(repos):
        node = data.get(f"r{idx}")
        out[f"{owner.lower()}/{name.lower()}"] = node
    return out


def fetch_subpath_readme(owner: str, name: str, branch: str, subpath: str) -> str:
    """Best-effort fetch of a subpath README.md or SKILL.md for monorepo entries."""
    br = branch or "main"
    candidates = []
    if subpath.lower().endswith(".md"):
        candidates.append(subpath)
    else:
        candidates.extend([
            f"{subpath}/README.md",
            f"{subpath}/SKILL.md",
            f"{subpath}/RECIPE.md",
            f"{subpath}/mod.json",
        ])
    for rel in candidates:
        url = f"https://raw.githubusercontent.com/{owner}/{name}/{br}/{rel}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "awesome-herdr-enricher/1.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                if resp.status == 200:
                    return resp.read(24000).decode("utf-8", errors="replace")
        except Exception:
            continue
    return ""


def extract_candidate_images(readme_text: str, owner: str, name: str, branch: str, subpath: str = "") -> list[dict]:
    if not readme_text:
        return []
    br = branch or "main"
    raw_matches = []
    # Markdown images: ![alt](url "optional title")
    for m in re.finditer(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)", readme_text):
        raw_matches.append((m.group(2).strip(), m.group(1).strip()))
    # HTML <img ... src="..." ...>
    for m in re.finditer(r"<img\b[^>]*>", readme_text, re.I):
        tag = m.group(0)
        sm = re.search(r'src=["\']([^"\']+)["\']', tag, re.I)
        if not sm:
            continue
        am = re.search(r'alt=["\']([^"\']*)["\']', tag, re.I)
        raw_matches.append((sm.group(1).strip(), am.group(1).strip() if am else ""))

    seen = set()
    out = []
    base_dir = ""
    if subpath:
        base_dir = str(Path(subpath).parent) if subpath.lower().endswith(".md") else subpath
        if base_dir == ".":
            base_dir = ""

    for src, alt in raw_matches:
        if not src or src.startswith(("data:", "mailto:", "#")):
            continue
        url = src
        if url.startswith("//"):
            url = "https:" + url
        elif not re.match(r"^https?://", url, re.I):
            clean = url.lstrip("./")
            if base_dir and not url.startswith("/"):
                rel = f"{base_dir}/{clean}"
            else:
                rel = url.lstrip("/")
            url = f"https://raw.githubusercontent.com/{owner}/{name}/{br}/{rel}"
        else:
            # Convert github.com/o/r/blob/br/path -> raw.githubusercontent.com/o/r/br/path
            bm = re.match(r"^https://github\.com/([^/]+)/([^/]+)/blob/([^/]+)/(.+?)(?:\?.*)?$", url)
            if bm:
                url = f"https://raw.githubusercontent.com/{bm.group(1)}/{bm.group(2)}/{bm.group(3)}/{bm.group(4)}"
            elif re.match(r"^https://github\.com/([^/]+)/([^/]+)/raw/([^/]+)/(.+?)(?:\?.*)?$", url):
                rm = re.match(r"^https://github\.com/([^/]+)/([^/]+)/raw/([^/]+)/(.+?)(?:\?.*)?$", url)
                url = f"https://raw.githubusercontent.com/{rm.group(1)}/{rm.group(2)}/{rm.group(3)}/{rm.group(4)}"

        if BAD_IMAGE_PATTERNS.search(url):
            continue
        if any(b in alt.lower() for b in ("badge", "shield", "build status", "license", "sponsor", "star history", "coverage")):
            continue
        if url in seen:
            continue
        seen.add(url)
        out.append({"url": url, "alt": alt[:120]})
        if len(out) >= 8:
            break
    return out


def verify_image(cand: dict) -> dict | None:
    url = cand["url"]
    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 awesome-herdr-enricher/1.0",
                "Accept": "image/*,*/*;q=0.8",
            },
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            if resp.status != 200:
                return None
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if "svg" in ctype or "html" in ctype or "text/" in ctype:
                return None
            data = resp.read(2_500_000)
            if len(data) < 4000:
                return None
            im = Image.open(io.BytesIO(data))
            w, h = im.size
            if w < 320 or h < 180:
                return None
            # Reject extreme banner strips (e.g. 1200x40 divider)
            if (w / max(h, 1)) > 5.0 or (h / max(w, 1)) > 4.0:
                return None
            return {
                "url": url,
                "alt": cand["alt"],
                "width": w,
                "height": h,
                "format": (im.format or "").lower(),
            }
    except Exception:
        return None


def main() -> int:
    t0 = time.time()
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    INPUTS_DIR.mkdir(parents=True, exist_ok=True)

    cat = json.loads((REPO_ROOT / "catalog/index.json").read_text())
    specs = json.loads(SPECS_PATH.read_text())["subcategories"]
    readme_text_root = (REPO_ROOT / "README.md").read_text()
    readme_urls = set(re.findall(r"^\| \[\*\*(?:.+?)\*\*\]\((\S+?)\) \|", readme_text_root, re.M))

    # Gather all README-listed entries mapped to their subcategories
    sub_entries = {}  # slug -> list[project]
    unique_repos = {}  # repo_key -> (owner, name)
    subpath_entries = []  # (owner, name, subpath, url)

    for d in cat["domains"]:
        for s in d["subcategories"]:
            items = [p for p in s["projects"] if p["url"] in readme_urls]
            sub_entries[s["slug"]] = items
            for p in items:
                parsed = parse_gh_url(p["url"])
                if not parsed:
                    continue
                unique_repos[parsed["repo_key"]] = (parsed["owner"], parsed["name"])
                if parsed["subpath"]:
                    subpath_entries.append((parsed["owner"], parsed["name"], parsed["branch"], parsed["subpath"], p["url"]))

    print(f"Target README-featured entries: {sum(len(v) for v in sub_entries.values())} across {len(sub_entries)} subcategories; unique GitHub repos: {len(unique_repos)}")

    # 1. Fetch missing repos in GraphQL batches of 20
    to_fetch = []
    for rk, (owner, name) in unique_repos.items():
        cache_file = RAW_DIR / f"{rk.replace('/', '__')}.json"
        if not cache_file.exists():
            to_fetch.append((owner, name))

    print(f"Cached repos: {len(unique_repos) - len(to_fetch)}; fetching {len(to_fetch)} repos via gh GraphQL...")
    batch_size = 20
    fetched_ok = 0
    for i in range(0, len(to_fetch), batch_size):
        batch = to_fetch[i : i + batch_size]
        try:
            res = fetch_graphql_batch(batch)
        except Exception as e:
            print(f"Batch {i//batch_size + 1} error ({e}); retrying 1-by-1...", file=sys.stderr)
            res = {}
            for pair in batch:
                try:
                    res.update(fetch_graphql_batch([pair]))
                except Exception as e2:
                    print(f"  skip {pair}: {e2}", file=sys.stderr)
        for rk, node in res.items():
            cache_file = RAW_DIR / f"{rk.replace('/', '__')}.json"
            if node is None:
                payload = {"missing": True, "repo_key": rk}
            else:
                br = (node.get("defaultBranchRef") or {}).get("name") or "main"
                rm = (
                    (node.get("readmeUpper") or {}).get("text")
                    or (node.get("readmeLower") or {}).get("text")
                    or (node.get("readmeTitle") or {}).get("text")
                    or ""
                )
                entries = [e["name"] for e in ((node.get("tree") or {}).get("entries") or [])][:40]
                topics = [n["topic"]["name"] for n in ((node.get("repositoryTopics") or {}).get("nodes") or [])]
                o, n = rk.split("/", 1)
                owner_orig = (node.get("nameWithOwner") or rk).split("/")[0]
                name_orig = (node.get("nameWithOwner") or rk).split("/")[-1]
                cands = extract_candidate_images(rm, owner_orig, name_orig, br)
                payload = {
                    "missing": False,
                    "repo_key": rk,
                    "nameWithOwner": node.get("nameWithOwner") or rk,
                    "gh_description": node.get("description") or "",
                    "homepageUrl": node.get("homepageUrl") or "",
                    "stargazerCount": node.get("stargazerCount"),
                    "pushedAt": node.get("pushedAt") or "",
                    "isArchived": bool(node.get("isArchived")),
                    "language": (node.get("primaryLanguage") or {}).get("name") or "",
                    "license": (node.get("licenseInfo") or {}).get("spdxId") or "",
                    "latestRelease": (node.get("latestRelease") or {}).get("tagName") or "",
                    "defaultBranch": br,
                    "topics": topics,
                    "rootEntries": entries,
                    "readme": rm[:12000],
                    "skillMd": ((node.get("skillMd") or {}).get("text") or "")[:3000],
                    "recipeMd": ((node.get("recipeMd") or {}).get("text") or "")[:3000],
                    "modJson": ((node.get("modJson") or {}).get("text") or "")[:2000],
                    "pkgJson": ((node.get("pkgJson") or {}).get("text") or "")[:1500],
                    "image_candidates": cands,
                    "verified_images": None,
                }
                fetched_ok += 1
            cache_file.write_text(json.dumps(payload), encoding="utf-8")
        print(f"  GraphQL progress: {min(i + batch_size, len(to_fetch))}/{len(to_fetch)} ({time.time()-t0:.1f}s)")

    # 2. Verify image candidates concurrently across all cached repos where verified_images is None
    raw_files = sorted(RAW_DIR.glob("*.json"))
    jobs = []  # (cache_file, cand_dict)
    raw_cache = {}
    for rf in raw_files:
        obj = json.loads(rf.read_text())
        raw_cache[rf] = obj
        if obj.get("missing") or obj.get("verified_images") is not None:
            continue
        for c in obj.get("image_candidates") or []:
            jobs.append((rf, c))

    print(f"Verifying {len(jobs)} candidate screenshot URLs across {len(raw_files)} repos...")
    verified_by_file = {rf: [] for rf in raw_files}
    if jobs:
        with concurrent.futures.ThreadPoolExecutor(max_workers=28) as ex:
            futs = {ex.submit(verify_image, c): (rf, c) for rf, c in jobs}
            done = 0
            for fut in concurrent.futures.as_completed(futs):
                rf, _ = futs[fut]
                res = fut.result()
                if res:
                    verified_by_file[rf].append(res)
                done += 1
                if done % 200 == 0 or done == len(jobs):
                    print(f"  Image verify progress: {done}/{len(jobs)} ({time.time()-t0:.1f}s)")

        for rf, obj in raw_cache.items():
            if not obj.get("missing") and obj.get("verified_images") is None:
                # Preserve original README order
                order = {c["url"]: i for i, c in enumerate(obj.get("image_candidates") or [])}
                imgs = sorted(verified_by_file[rf], key=lambda x: order.get(x["url"], 99))
                obj["verified_images"] = imgs[:5]
                rf.write_text(json.dumps(obj), encoding="utf-8")

    # 3. Fetch subpath READMEs for monorepo entries (best effort, cached in memory)
    subpath_cache = {}
    if subpath_entries:
        print(f"Fetching {len(subpath_entries)} monorepo subpath docs...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
            futs = {ex.submit(fetch_subpath_readme, o, n, b, sp): u for o, n, b, sp, u in subpath_entries}
            for fut in concurrent.futures.as_completed(futs):
                u = futs[fut]
                subpath_cache[u] = fut.result() or ""

    # 4. Emit 135 compact per-subcategory input bundles for run_workflow workers
    total_with_imgs = 0
    total_entries = 0
    for s in specs:
        items = sub_entries.get(s["slug"], [])
        repo_bundles = []
        for p in items:
            total_entries += 1
            parsed = parse_gh_url(p["url"])
            rk = parsed["repo_key"] if parsed else ""
            rf = RAW_DIR / f"{rk.replace('/', '__')}.json"
            raw = json.loads(rf.read_text()) if rf.exists() else {}
            v_imgs = raw.get("verified_images") or []
            if v_imgs:
                total_with_imgs += 1
            sub_doc = subpath_cache.get(p["url"], "")
            readme_excerpt = (sub_doc[:5000] + "\n---\n" + (raw.get("readme") or "")[:4500]) if sub_doc else (raw.get("readme") or "")[:7500]
            repo_bundles.append({
                "label": p["label"],
                "url": p["url"],
                "stars": p["stars"],
                "era": p["era"],
                "pushed_at": p.get("pushed_at") or (raw.get("pushedAt") or "")[:10],
                "catalog_desc": p["description"],
                "evidence": p.get("evidence") or [],
                "language": raw.get("language") or "",
                "license": raw.get("license") or "",
                "latest_release": raw.get("latestRelease") or "",
                "homepage": raw.get("homepageUrl") or "",
                "topics": raw.get("topics") or [],
                "root_entries": raw.get("rootEntries") or [],
                "readme_excerpt": readme_excerpt,
                "skill_md": (raw.get("skillMd") or "")[:1800],
                "recipe_md": (raw.get("recipeMd") or "")[:1800],
                "mod_json": (raw.get("modJson") or "")[:1200],
                "verified_images": v_imgs,
            })
        in_file = INPUTS_DIR / f"{s['id']}-{s['slug']}.json"
        in_file.write_text(json.dumps({
            "spec": s,
            "repos": repo_bundles,
        }, indent=2), encoding="utf-8")

    print(f"PHASE 1 COMPLETE in {time.time()-t0:.1f}s: 135 input bundles written; {total_entries} repo entries ({total_with_imgs} with verified screenshots!)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
