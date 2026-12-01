# Field Guides for Herdr

Technical field guides maintained alongside [Awesome Herdr](../README.md). Search every v2 tool interactively in the **[Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/)** ([JSON API](../catalog/index.json) · [Agent Skill](../skills/awesome-herdr/SKILL.md)).

## Herdr v2 (Active)

Guides for the current Herdr desktop app (`herdr-app` `v0.1.18`), `herdr-core` (`hc` `0.1.23`), and official mobile apps:

- **[Building on herdr-core](./herdr-core.md):** Persistent terminals, `hc` CLI, templates (`~/.config/herdr-core/templates/*.md`), SSH/`--via` remote machines, OSC 7501 status, OSC 7577 resume, and the 36-method OpenRPC API.
- **[Building for the Herdr app](./herdr-app.md):** Layouts (`layouts/*.json`), GPUI JavaScript mods (`mods/<name>/main.js`), `link.js` link handlers, themes, `AGENTS.local.md`, `settings.json`, `keys.json`, and gallery sharing.
- **[Herdr v2 Starter Stacks](./starter-stacks.md):** Curated recipes pairing `hc` templates, agent orchestrators, Herdr app layouts/mods, and mobile/remote access.

## Herdr v1 (Frozen — Herdr TUI `0.9.5`)

> [!NOTE]
> The guides below cover **Herdr v1 (`herdr` 0.9.x TUI)**, which runs its own server and does not work with `herdr-core` (`hc`) or the Herdr app. Community Herdr v1 entries are archived in [catalog/v1/](../catalog/v1/README.md).

- **[Agent workflows on Herdr TUI](./agent-workflows.md):** `herdr` CLI pane/agent coordination and the transition to `hc`.
- **[Herdr TUI Socket API](./socket-api.md):** Newline-delimited JSON socket protocol, plugins (`herdr-plugin.toml`), and v1 client SDKs.
- **[Herdr TUI Configuration](./configuration.md):** `config.toml`, workspace/pane layouts, status bar providers, and toast settings.
- **[Herdr TUI Integrations](./integrations.md):** `herdr integration` hooks and `report-agent` / `report-metadata` CLI calls.
