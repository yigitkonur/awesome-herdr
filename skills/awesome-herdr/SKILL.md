---
name: awesome-herdr
description: "Find, compare, and install Herdr v2 tools, layouts, mods, MCP servers, and hc templates from the awesome-herdr catalog."
---

# Awesome Herdr (Herdr v2 Catalog Skill)

Use this skill when the user asks to find a Herdr app layout, mod, theme, `herdr-core` (`hc`) orchestrator, MCP bridge, mobile client, or starter workflow.

## Catalog sources

- **Live Web Explorer:** <https://yigitkonur.github.io/awesome-herdr/> (supports URL query filters such as `?dom=2`, `?dom=3`, `?q=kanban`, `?era=v2`, `?stars=5`).
- **Live JSON feed:** <https://yigitkonur.github.io/awesome-herdr/catalog.json> (same schema as local `catalog/index.json`: domain, subcategory, URL, stars, description, era tag `v2`/`both`, and matching evidence).
- **Local catalog files:** `catalog/index.json` and `catalog/01-run-and-orchestrate.md` through `catalog/06-apps-and-installation.md`.
- **Field guides:** `docs/herdr-core.md`, `docs/herdr-app.md`, `docs/starter-stacks.md`.
- **Classic Herdr v1 (TUI, frozen):** `catalog/v1/README.md` (do not recommend v1-only plugins when the user runs `hc` or the Herdr desktop app).

## Querying `catalog/index.json`

Filter projects with Python or `jq` instead of scanning large Markdown tables:

```sh
python3 -c '
import json
data = json.load(open("catalog/index.json"))
q = "git graph"
for d in data["domains"]:
    for s in d["subcategories"]:
        for p in s["projects"]:
            if q in (p["label"] + " " + p["description"]).lower():
                print(p["stars"], p["era"], p["label"], "->", p["url"])
'
```

## Installing what you find

- **Herdr app layouts & mods (`catalog/02-*`, `catalog/03-*`):** Follow `~/.config/herdr-app/AGENTS.md`. Read the target repo's `RECIPE.md` and every mod file before copying into `~/.config/herdr-app/layouts/` or `~/.config/herdr-app/mods/`, then validate with `herdr-app check <mod-dir>`.
- **`herdr-core` (`hc`) tools & skills (`catalog/01-*`, `04-*`, `05-*`, `06-*`):** Run `hc --skill` first. Save reusable role templates to `~/.config/herdr-core/templates/<name>.md` and launch background workers with `hc run --bg`.
