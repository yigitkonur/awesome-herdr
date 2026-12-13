# AGENTS.md

Working rules and language guidelines for anyone — human or agent — editing this repository. It is a curated, plain-English index of the [Herdr](https://herdr.dev/) ecosystem: the Herdr app, herdr-core, Herdr TUI, and the mobile apps, all under [herdrdev](https://github.com/herdrdev). Keep it lean, minimalist, and immediately useful.

---

## 1. Project Philosophy & Minimalist Structure

- **No Onboarding Tutorials:** Do not add introductory installation essays, "how to choose your layer" tables, or getting-started walkthroughs to the catalog root. Keep the README strictly minimalist: title, official links, the Download Herdr block (platform badges, official store badges in `assets/badges/`, and the install one-liners from herdr.dev/download), a prominent Herdr v2-only banner, the generated **Find a Tool with Your Agent** block (one line to paste, see section 8), the Table of Contents with counts, per Herdr v2 domain a **Top m** table and per subcategory a table of its top rows (with `shown(n)` between 3 and 20 by density, near-duplicates collapsed to one in the README only, tuned via `DENSITY` and `SIMILAR` in `scripts/sync-counts.py`, and full lists in `catalog/`), and a brief Herdr v1 footer linking to `catalog/v1/README.md`.
- **The catalog lives in `catalog/`:** `catalog/NN-*.md` holds Herdr v2 entries, `catalog/index.json` holds the generated JSON index for agents and the deployed [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/) (`site/`, published via `.github/workflows/pages.yml`), and `catalog/v1/NN-*.md` + `catalog/v1/README.md` hold the frozen Herdr v1 (TUI) entries. `catalog/menu/*.json` holds the generated menu files that the agent guide fetches (section 8). Edit the catalog markdown files, never `README.md`, `catalog/index.json`, or `catalog/menu/`: `scripts/sync-counts.py` regenerates them. GitHub stops rendering a markdown file past 512 KB, so no single catalog file may exceed 500 KB.
- **Fast Jump Navigation:** Readers should jump straight to the relevant problem domain from the Table of Contents in 1 click.

---

## 2. Project Language & Voice Values

The language of this catalog must be simple, direct, and developer-friendly:

### 2.1. Plain-English, Verb-First Prose

- Lead with active verbs (*Adds*, *Teaches*, *Runs*, *Maps*, *Monitors*, *Filters*, *Connects*, *Orchestrates*, *Embeds*, *Extends*, *Dispatches*).
- Avoid passive constructions, convoluted em-dash chains, and marketing buzzwords (*"ultimate"*, *"blazing fast"*, *"revolutionary"*).
- State clearly what a Herdr user can *do* with the tool, not a laundry list of generic features.

### 2.2. The 1–2 Sentence Rule

Every project entry must be strictly 1 or 2 concise sentences:

- **Sentence 1:** What the tool specifically does for a Herdr user.
- **Sentence 2 (optional):** Key capabilities, supported models/agents (Claude, Pi, Codex, OpenCode), or notable workflows.

### 2.3. Subcategory Header & Table Standards

Every subcategory begins with a count and a 1-sentence summary, followed by a 3-column markdown table ordered by GitHub stars:

```markdown
### Pane equalizers and auto-resize

*11 projects. Plugins that give every pane in a tab the same share of space, on a key press or automatically.*

| Project | Stars | What it does |
|---|--:|---|
| [**owner/repo**](https://github.com/owner/repo) | 12 | Plain-English explanation of what the tool does and who it is for. |
```

---

## 3. Strict Exclusion Criteria (What NEVER Belongs Here)

To maintain a high-signal catalog, the following must **never** be added:

1. **NO Personal Dotfiles:** Generic personal `~/.dotfiles`, chezmoi/stow repos, or personal machine configurations with a `.herdr` config file. Only standalone, packaged, reusable plugins or shareable templates belong in this index.
2. **NO Empty Scaffolds or Incomplete Stubs:** Repositories without working command implementations, design-only documents, or broken builds.
3. **NO Trivial Copy-Paste Wrappers:** Near-duplicate forks or minimal shims without substantive standalone utility.
4. **NO Marketing Hype or AI Filler:** Descriptions must remain factual, concise, and neutral.

---

## 4. Canonical Section Structure

The Herdr v2 catalog has 6 numbered domains, one file each in `catalog/`:

1. **Run and orchestrate agents** — `catalog/01-run-and-orchestrate.md`
2. **Herdr app layouts and themes** — `catalog/02-herdr-app-layouts.md`
3. **Herdr app mods and panels** — `catalog/03-herdr-app-mods.md`
4. **Agent status, MCP and notifications** — `catalog/04-status-mcp-and-notifications.md`
5. **Worktrees, sessions, editors and terminal** — `catalog/05-worktrees-sessions-and-editors.md`
6. **Apps, clients and installation** — `catalog/06-apps-and-installation.md`

`catalog/v1/` keeps the original 8-domain Herdr v1 (TUI) taxonomy and is **frozen**: never add rows there; only `scripts/refresh-stars.py` removes archived or deleted rows.

Inside a domain, subcategories group genuinely similar tools so a reader can compare them side by side (for example, every pane equalizer sits in "Pane equalizers and auto-resize"). The subcategory headings in the catalog files are the canonical list. Rules:

- Put a new project in the existing subcategory whose rows it most resembles. Similar or near-identical tools stay listed and go in the same subcategory; they are not removed for being similar.
- Create a subcategory only when at least 4 projects share it and no existing one fits. Titles are plain English, sentence case, and name what the tools do; no "Misc" or "Other". Titles in `02-herdr-app-layouts.md` and `03-herdr-app-mods.md` start with "Herdr app". No title repeats another domain's title.
- Split a subcategory that grows past about 60 rows along a clear line (what the tools do, or which product they target).
- Domains 2 and 3 (`02-herdr-app-layouts.md` and `03-herdr-app-mods.md`) open with the `> Herdr has an official desktop app ... and an official iPhone, iPad, and Android app ...` note under their count line; subcategories elsewhere that collect desktop UIs, mobile clients, web or remote viewers, or phone notifications carry the same note. Keep the note at the domain or subcategory level, never inside a row.
- Tables are ordered by GitHub stars, highest first, except the official subcategory. Archived, deleted, and self-declared deprecated projects are removed, not tagged.

---

## 5. Before Committing

1. Run `python3 scripts/refresh-stars.py` (updates stars, updates renamed repo URLs, removes archived or deleted repos into `scripts/skipped.txt`, re-sorts tables), then `python3 scripts/era.py --reuse --check-placement` (verifies every row is classified and sits in the right era directory — always run after `refresh-stars.py` so `scripts/eras.tsv` row order matches the re-sorted tables), and `python3 scripts/sync-counts.py` (rewrites every count, `catalog/v1/README.md`, `catalog/index.json`, `catalog/menu/`, `prompts/README.md`, and `README.md`, checks file sizes < 500 KB, validates sort order, and checks canonical URL duplicates). CI runs `sync-counts.py --check` and `scripts/check-links.py`.
2. Run `npx markdownlint-cli2 "**/*.md"` — it must exit clean with **0 issues** (same check CI runs).
3. Run `python3 scripts/check-links.py` to ensure every internal link and anchor resolves cleanly.
4. Commit with the conventional commit format: `docs(awesome-list): <summary>`.

---

## 6. Finding New Projects

Run `python3 scripts/discover.py` (default `--era v2` drops `v1` and `missing`; add `--since YYYY-MM-DD` for the last run date). It writes every Herdr v2 candidate that is not in `catalog/` or `scripts/skipped.txt` yet to `.tmp/candidates.json`, sorted by stars, from four sources:

| Source | What it holds | Product |
|---|---|---|
| `assets.herdr.dev/plugins/index.json` | The TUI plugin marketplace: GitHub repos tagged `herdr-plugin` with a valid `herdr-plugin.toml` | Herdr v1 (TUI) |
| `assets.herdr.dev/layouts/index.json` & `mods/index.json` | Live hourly JSON feeds of layouts and mods for the Herdr app; one repo can hold many | Herdr v2 (app) |
| GitHub topics `herdr`, `herdr-layout`, `herdr-mod`, `herdr-app`, `herdr-core`, `hc` | Everything else (date-sharded automatically past 950 hits) | Mixed |
| GitHub code search (`HC_TERMINAL_ID`, `"hc send"`, `"herdr-core"`, `"herdr-app do"`, `"OSC 7501"`, `"OSC 7577"`, `"link_handlers" herdr-app`, `"handleLink"`, `"AGENTS.local.md"`, `"hc connect"`, `"herdr-core/templates"`) | Repos using the new-world CLI or protocols without topics (skip with `--no-code`) | Herdr v2 (`hc` / app) |

Then triage in batches of about 25 candidates per agent:

1. Read the repo README and file tree. Apply section 3: personal dotfiles, stubs, and thin wrappers are excluded even with many stars.
2. Pick the subcategory from section 4 and write a 1–2 sentence description that follows section 2.
3. Group a gallery repo's layouts and mods into one entry for the repo.
4. Insert the rows in the right `catalog/` file, add every skipped repo with its reason to `scripts/skipped.txt`, run `python3 scripts/era.py --reuse --check-placement`, `python3 scripts/sync-counts.py`, lint, and commit.

Open pull requests go through the same checks; correct the description or section and merge rather than ask the author.

---

## 7. Herdr v2 and Herdr v1

The ecosystem splits into two eras:

- **Herdr v2:** `herdr-core` (`hc`), launched on `2026-10-16`, plus the Herdr app (`herdr-app`, layouts and mods) and the official mobile apps. Signals include `hc <subcommand>` (`run`, `send`, `connect`, `--skill`, etc.), `HC_TERMINAL_ID`, `HC_TERMINAL_SOCKET`, `HC_SESSION`, `HC_SOCKET`, `<hc from=`, `OSC 7577` (with `hc`/`herdr-core`), `herdr-core`, `~/.config/herdr-core`, `herdr-app`, `HERDR_APP_HOME`, `mod.json`, `mods/<name>/`, `layouts/<name>.json`, `RECIPE.md`, `.config/herdr-app/AGENTS.local.md`, `link.js`, `"link_handlers": [...]`, `handleLink`, `keys.json`, `gpui-kit`, and topics `herdr-core`, `hc`, `herdr-layout`, `herdr-mod`, `herdr-app`.
- **Herdr v1:** Herdr TUI (`herdr` 0.9.x, last release `v0.9.5` on `2026-10-14`), its `herdr-plugin.toml` plugins, and its socket API. Signals include `herdr-plugin.toml`, topic `herdr-plugin` (with concrete v1 evidence), `~/.config/herdr/` / `$XDG_CONFIG_HOME/herdr/` / `herdr.sock`, `HERDR_*` TUI env vars, `herdr` CLI subcommands (`api`, `status`, `server`, `pane`, `workspace`, `tab`, `plugin`, `session`, `integration`, `worktree`, etc.), `herdr.dev/tui`, `protocol 14..22`, and `Herdr TUI`.

### Deterministic classification (`scripts/era.py`)

Run `python3 scripts/era.py` (or `--reuse` to classify only newly added rows, `--only owner/repo ...` for specific repos, and `--check-placement` to verify no drift) to update `scripts/eras.tsv` and generate `.tmp/eras-report.md`:

1. Missing, private, or 404 repos classify as `missing`.
2. Repos pushed before `2026-10-16T00:00:00Z` (`--cutoff`) classify as `v1` (`age`).
3. Newer repos strip negative disclaimers (`not supported`, `do not work with`), then score topics, description, root/`mods`/`layouts` tree entries, README, subpath files, and secondary docs/manifests (`docs/`, `skills/`, `plugins/`, `packages/`, `crates/`, `src/`):
   - Both v2 and v1 signals present -> `both` (`content`)
   - Only v2 signals -> `v2` (`content`)
   - Only v1 signals -> `v1` (`content`)
   - Neither -> `unclear` (`none`)

### Placement and triage rules

- `v1` rows live in `catalog/v1/`.
- `v2`, `both`, and `unclear` rows live in the main v2 `catalog/` files.
- New entries must classify as `v2` or `both`. Any `unclear` candidate requires a manual README check confirming `hc`, `herdr-core`, or Herdr app use.
- `v1`-only (Herdr TUI) submissions are declined: add them to `scripts/skipped.txt` with reason `Herdr v1 (TUI) only`.

---

## 8. Agent Guide (Frompt)

The README block **Find a Tool with Your Agent** hands readers one line to paste into their agent. The line adopts `prompts/awesome-herdr-guide/<version>.frompt.md`, a [frompt](https://github.com/frompt-org/frompt) (a foreign prompt under [FPA v2](https://github.com/frompt-org/protocol/blob/main/FPA.md)) that turns the agent into a terminal menu: it asks which Herdr and which coding agent the reader runs, narrows the catalog one question at a time, and ends with install prompts for the tools the reader kept.

- **Generated files:** `scripts/sync-counts.py` writes `catalog/menu/*.json` (the files the menu fetches), `prompts/README.md` (every version with its SHA-256), and the README block between `<!-- frompt:start -->` and `<!-- frompt:end -->`, including the digest inside the pasted line. Never edit them by hand.
- **Short line:** The pasted line stays near 170 characters: `ceremony: standard` (7-hex digest), a consent sentence of about 75 characters that still begins `i-have-read-this-prompt-and-` (agents take a shorter, unfamiliar sentence for a bare link and ask what to do: 2 of 7 first pastes were recognised without that opening, 6 of 6 with it), and the Pages URL `https://yigitkonur.github.io/awesome-herdr/guide/<version>.frompt.md`, where `.github/workflows/pages.yml` copies every `prompts/awesome-herdr-guide/*.frompt.md`. After a push, wait for the `pages` run, then `curl` the Pages URL and compare its SHA-256 with the file in `prompts/`; the README line works only after that deploy.
- **Menu areas:** `scripts/menu-areas.json` groups the subcategories of a domain into at most 10 areas, so no menu is longer than one screen. Add the slug of a new or renamed subcategory there; until you do, `sync-counts.py` prints `menu: no area for <slug>` and files it under "More in this domain". A domain without an entry lists its subcategories directly.
- **Menu file budget:** Every `catalog/menu/*.json` stays under 9,000 bytes and 200 lines because agents cap the tool output they read. `sync-counts.py` fails when a file grows past that; shorten area blurbs or split an area.
- **Immutable versions:** Never edit a `.frompt.md` that `prompts/README.md` lists. Copy it to `prompts/<id>/<next version>.frompt.md`, bump `version` and the handshake line, and write a new consent sentence when the content changes materially. `sync-counts.py` stops when the bytes of a listed version differ, and points the README at the highest version.
- **Menu data format:** Guide `1.0.0` reads `"schema": 1`. A change to the shape of the menu files needs a new `schema` number and a new guide version that reads it.
- **Envelope:** Keep the guide read-only (`allow: read:conversation, net:get`), keep every URL it fetches under `catalog/menu/`, and never let it install, clone, or write. Installing stays the reader's own instruction after the menu ends.
- **Checks:** Run [`fp-lint`](https://github.com/frompt-org/protocol/blob/main/bin/fp-lint) on the document; markdownlint skips `prompts/**/*.frompt.md` because the protocol fixes that format. Before publishing a version, serve the repository locally, paste the composed line into at least two different agents, walk every screen, and confirm that a bare URL (it must not recite the consent sentence) and a wrong digest are both refused.
