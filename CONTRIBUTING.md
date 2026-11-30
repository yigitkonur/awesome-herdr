# Contributing

Thanks for improving Awesome Herdr. This is a curated list — a good entry helps someone discover a high-quality Herdr tool, client, skill, integration, or workflow.

**Read [AGENTS.md](./AGENTS.md) first** — it has the entry format, the sections, the language badges, and the inclusion bar. Everything you need to add a project is there.

## Pull request checklist

- [ ] I read [AGENTS.md](./AGENTS.md).
- [ ] The project works with Herdr v2 (herdr-core `hc` or the Herdr app); Herdr v1 (TUI)-only projects are not accepted.
- [ ] The project is Herdr-specific and publicly accessible.
- [ ] The entry is added to the right subcategory in `catalog/` (not the README, which is generated) and `python3 scripts/sync-counts.py` was run.
- [ ] The entry uses the current format and its description follows AGENTS.md section 2.
- [ ] The description is factual and specific — no hype, no filler.
- [ ] Links work and `npx markdownlint-cli2 "**/*.md"` passes.
