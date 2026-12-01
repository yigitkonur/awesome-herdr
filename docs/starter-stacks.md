# Herdr v2 Starter Stacks

Curated starting setups built from verified **Herdr v2** projects in [Awesome Herdr](../README.md) ([Live Explorer](https://yigitkonur.github.io/awesome-herdr/)).

## 1. Multi-Agent Orchestration (`hc` + Templates) — [Explore Domain 1](https://yigitkonur.github.io/awesome-herdr/?dom=1)

Run a lead agent that dispatches scoped workers in background `herdr-core` terminals without polling:

- **Runtime & Skill:** [herdrdev/herdr-core](https://github.com/herdrdev/herdr-core) (`hc --skill` / `skills/herdr-core/SKILL.md`) plus [DeevsDeevs/agent-system · skills/hc](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) or [bext1998/herdr-core-skills](https://github.com/bext1998/herdr-core-skills).
- **Reusable `hc` Role Template** (`~/.config/herdr-core/templates/reviewer.md`):

```markdown
---
description: Read-only code review. Give it file paths and scope.
command: claude
---
Inspect only the assigned files. Do not edit code or start subagents.
Report bugs with paths, lines, and root causes using `hc send $HC_TERMINAL_ID`.
```

- **Dispatch pattern:**

```sh
hc run --bg --name review --cwd /path/to/repo reviewer "Review src/auth.rs only."
hc wait --children all
hc read --lines 100 review
```

## 2. Herdr App Productivity Workspace (Layouts + Mods) — [Layouts](https://yigitkonur.github.io/awesome-herdr/?dom=2) · [Mods](https://yigitkonur.github.io/awesome-herdr/?dom=3)

Combine a full-window layout with targeted panel mods (install by pasting the repository gallery link or prompt to your agent after reading `~/.config/herdr-app/AGENTS.md`):

- **Starter layouts:** [herdrdev/herdr-layout-examples](https://github.com/herdrdev/herdr-layout-examples) (official `Board`, `Chat`, `Mission`, `Pasture`, `Threads` + `tmux-prefix`) or [dan4eck/herdr-prodsovet](https://github.com/dan4eck/herdr-prodsovet) (`Files`, `Changes`, GitHub PR/Issues).
- **Git & Diff panels:** [rabeeh-ta/herdr-git-graph](https://github.com/rabeeh-ta/herdr-git-graph) (interactive commit graph) + [umputun/revdiff](https://github.com/umputun/revdiff) (side-by-side review in terminals).
- **Session safety:** [rawhsejar/herdr-session-restore](https://github.com/rawhsejar/herdr-session-restore) (auto-resumes Claude Code, Codex, and Cursor sessions after reboot/core restart).
- **Personal guardrails:** Save persistent workspace rules in `~/.config/herdr-app/AGENTS.local.md` (never overwritten by app updates).

## 3. Mobile & Remote Machines (SSH + Tailscale + `--via`) — [Clients & Infra](https://yigitkonur.github.io/awesome-herdr/?dom=6) · [MCP & Status](https://yigitkonur.github.io/awesome-herdr/?dom=4)

Supervise agents running on servers or your workstation from your phone or another laptop:

- **Mobile access:** Official [iPhone, iPad, and Android app](https://herdr.dev/mobile/) connecting over SSH directly to `herdr-core`, or community clients like [glattziehen/hirte](https://github.com/glattziehen/hirte) and [nwverse/persona](https://github.com/nwverse/persona).
- **Remote Linux setup:** Add hosts with `hc machine add <host> --name box` and verify `hc machine ls` does not warn `! stops at logout` (if it does, run `sudo loginctl enable-linger -- <user>` once on the server).
- **Push alerts:** [yatping/herdr-push](https://github.com/yatping/herdr-push) (Telegram/Discord/Slack/ntfy alerts with inline reply buttons when an agent blocks or finishes).
- **Custom `--via` transports:** Use `wsl.exe -d Ubuntu -e sh -c` on Windows or adapters like [Syndim/herdr-devtunnel](https://github.com/Syndim/herdr-devtunnel) for environments without direct SSH.
