# Contributing

Thanks for improving Awesome Herdr. This is a curated list — a good entry helps someone discover a high-quality Herdr tool, client, skill, integration, or workflow.

**Read [AGENTS.md](./AGENTS.md) first** — it has the entry format, the sections, the Herdr v2 vs v1 rules, and the inclusion bar. Everything you need to add a project is there.

## Pull request checklist

- [ ] I read [AGENTS.md](./AGENTS.md).
- [ ] The project works with Herdr v2 (herdr-core `hc` or the Herdr app); Herdr v1 (TUI)-only projects are frozen in [catalog/v1/](catalog/v1/README.md) and no longer accepted.
- [ ] The project is Herdr-specific and publicly accessible.
- [ ] The entry is added to the right subcategory in `catalog/` (not the README, which is generated) and `python3 scripts/sync-counts.py` was run.
- [ ] The entry uses the current format and its description follows AGENTS.md section 2.
- [ ] The description is factual and specific — no hype, no filler.
- [ ] Links work and `npx markdownlint-cli2 "**/*.md"` passes.

Once merged, entries are synced by [`scripts/sync-counts.py`](scripts/sync-counts.py) into `README.md`, `catalog/index.json`, and the **[Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/)**.
