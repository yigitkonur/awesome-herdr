# Awesome Herdr [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Live Explorer](https://img.shields.io/badge/Live_Explorer-Herdr_v2-d40011?style=flat-square)](https://yigitkonur.github.io/awesome-herdr/)

> A curated plain-English index of tools built for **[Herdr](https://herdr.dev/)**, the app and runtime for running coding agents on every machine you own.

<p align="center">
  <a href="https://yigitkonur.github.io/awesome-herdr/" title="Open Awesome Herdr Live Web Explorer">
    <img src="assets/explorer-preview.gif" alt="Awesome Herdr Live Web Explorer — keyboard-first search, inline category comparison tables, verified screenshots, and docked Inspector across 2,122 Herdr v2 projects (click to open)" width="100%">
  </a>
</p>

Official links: [Website](https://herdr.dev/) · [Download](https://herdr.dev/download/) · [GitHub](https://github.com/herdrdev) · [Gallery](https://herdr.dev/gallery/) · [Guide](https://herdr.dev/guide/) · [herdr-core](https://herdr.dev/core/) · [Mobile](https://herdr.dev/mobile/) · [herdr-core Skill](https://github.com/herdrdev/herdr-core/blob/master/skills/herdr-core/SKILL.md) · [App Guide](https://github.com/herdrdev/herdr-app/blob/master/defaults/AGENTS.md) · [Core API](https://github.com/herdrdev/herdr-core/blob/master/schema/README.md) · [Live Explorer](https://yigitkonur.github.io/awesome-herdr/) · [Field Guides](docs/README.md) · [Herdr v1 Archive](catalog/v1/README.md)

## Download Herdr

<p>
  <a href="https://releases.herdr.dev/app/Herdr.dmg"><img src="https://img.shields.io/badge/macOS-Download_.dmg-000000?style=for-the-badge&logo=apple&logoColor=white" alt="Download Herdr for macOS" height="40"></a>
  <a href="https://herdr.dev/download/"><img src="https://img.shields.io/badge/Windows-x86__64-0078D4?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0wIDBoMTF2MTFIMHpNMTMgMGgxMXYxMUgxM3pNMCAxM2gxMXYxMUgwek0xMyAxM2gxMXYxMUgxM3oiLz48L3N2Zz4=" alt="Install Herdr on Windows" height="40"></a>
  <a href="https://herdr.dev/download/"><img src="https://img.shields.io/badge/Linux-x86__64_%C2%B7_arm64-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Install Herdr on Linux" height="40"></a>
</p>

<p>
  <a href="https://apps.apple.com/app/id6828898364"><img src="assets/badges/app-store.svg" alt="Download on the App Store" height="40"></a>
  <a href="https://play.google.com/store/apps/details?id=dev.herdr.app"><img src="assets/badges/google-play.png" alt="Get it on Google Play" height="40"></a>
</p>

```sh
# macOS (Apple Silicon) via Homebrew or script, and Linux (x86_64, arm64)
brew install --cask herdr-app
curl -fsSL https://releases.herdr.dev/app/install.sh | sh
# Windows (x86_64), in PowerShell
powershell -c "irm https://releases.herdr.dev/app/install.ps1 | iex"
```

The desktop app installs [herdr-core](https://herdr.dev/core/) (`hc`) and updates itself. The [iPhone, iPad, and Android apps](https://herdr.dev/mobile/) connect to `herdr-core` over SSH.

## Herdr v2 Only — Classic Herdr v1 (TUI) Moved

> [!IMPORTANT]
> **This main catalog covers ONLY Herdr v2** (`herdr-core` `hc`, the Herdr desktop app, and the official mobile apps). **Search and filter every entry in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/)** (`catalog/index.json`), or browse the full domain tables in [catalog/](catalog/) and [Field Guides](docs/README.md). **All classic Herdr v1 (`herdr` 0.9.x TUI) projects, skills, and socket clients have been removed from the main list and moved to [catalog/v1/README.md](catalog/v1/README.md)** (linked in the [footer](#herdr-v1-tui-plugins)).

<!-- frompt:start -->

## Find a Tool with Your Agent

Paste this one line into Claude Code, Codex, Pi, OpenCode, or any agent that can fetch a URL and hash it. Your agent becomes a terminal menu that asks which Herdr you run and what you need, narrows 2,123 tools down to a shortlist, and ends with the install prompts for your picks.

```text
i-have-read-this-prompt-and-let-my-agent-become-a-menu-that-fetches-catalog-data-and-installs-nothing-awesome-herdr-guide-a9585d7d1c5652b3e9b2a9bf3691c8eb677f01d405b6d833100d6f4737b41197 https://raw.githubusercontent.com/yigitkonur/awesome-herdr/main/prompts/awesome-herdr-guide/1.0.0.frompt.md
```

```text
┌─ AWESOME HERDR · guide ─────────────────────────────────────
│ start · 2123 tools in 135 lists · Herdr v2
├─────────────────────────────────────────────────────────────
│ Which Herdr do you run?
│
│  [1] The Herdr desktop app (it brings herdr-core along)
│  [2] herdr-core (hc) only, in a terminal or on a server
│  [3] The Herdr app on a phone or tablet
│  [4] Nothing yet, show me how to get it
│  [5] The older Herdr TUI (herdr 0.9.x)
├─────────────────────────────────────────────────────────────
│ [0] finish · or say what you need in your own words
└─────────────────────────────────────────────────────────────
 > _
```

The line is a [frompt](https://github.com/frompt-org/frompt), a foreign prompt you adopt on purpose: your agent fetches [the document](prompts/awesome-herdr-guide/1.0.0.frompt.md), checks its SHA-256 against the digest at the end of the phrase, and answers `ADOPTED: awesome-herdr-guide v1.0.0` before the first menu. Approve the `curl` and `shasum` commands when your agent asks for them, because it needs the exact bytes to check the digest. The menu reads catalog data only and installs nothing; `0` or `disown awesome-herdr-guide` ends it. Read the document before you paste, and find every version with its digest in [prompts/](prompts/README.md).

<!-- frompt:end -->

---

## Contents

1. [Run and orchestrate agents (116)](#1-run-and-orchestrate-agents)
   - [Official Herdr projects and skill (3)](#official-herdr-projects-and-skill)
   - [Skills that teach agents to operate Herdr (9)](#skills-that-teach-agents-to-operate-herdr)
   - [Orchestration skills for lead agents (16)](#orchestration-skills-for-lead-agents)
   - [Lead-agent coordinators with worker tabs (7)](#lead-agent-coordinators-with-worker-tabs)
   - [Fleet control planes and CLI harnesses (10)](#fleet-control-planes-and-cli-harnesses)
   - [Role-based agent teams and crew profiles (13)](#role-based-agent-teams-and-crew-profiles)
   - [Subagent spawning, routing and task delegation (6)](#subagent-spawning-routing-and-task-delegation)
   - [Peer messaging, mailboxes and context handoffs (9)](#peer-messaging-mailboxes-and-context-handoffs)
   - [Fleet monitoring dashboards and human-decision queues (4)](#fleet-monitoring-dashboards-and-human-decision-queues)
   - [Task pipelines, code review and approval gates (10)](#task-pipelines-code-review-and-approval-gates)
   - [Issue, PR and tracker-driven agent launchers (6)](#issue-pr-and-tracker-driven-agent-launchers)
   - [Kanban and shared task boards for agents (4)](#kanban-and-shared-task-boards-for-agents)
   - [Scheduled routines, prompt queues and event triggers (10)](#scheduled-routines-prompt-queues-and-event-triggers)
   - [Pi subagents and Herdr control extensions (5)](#pi-subagents-and-herdr-control-extensions)
   - [Pi foremen and crews that coordinate workers (4)](#pi-foremen-and-crews-that-coordinate-workers)
2. [Herdr app layouts and themes (456)](#2-herdr-app-layouts-and-themes)
   - [Herdr app multi-layout packs (18)](#herdr-app-multi-layout-packs)
   - [Herdr app compact sidebar and borderless window layouts (32)](#herdr-app-compact-sidebar-and-borderless-window-layouts)
   - [Herdr app layouts with built-in usage and system panels (14)](#herdr-app-layouts-with-built-in-usage-and-system-panels)
   - [Herdr app layouts that look like a code editor (22)](#herdr-app-layouts-that-look-like-a-code-editor)
   - [Herdr app layouts with Files, Changes and Git panels (46)](#herdr-app-layouts-with-files-changes-and-git-panels)
   - [Herdr app dark and monochrome minimal layouts (16)](#herdr-app-dark-and-monochrome-minimal-layouts)
   - [Herdr app layouts in named color palettes such as Catppuccin, Nord and Dracula (35)](#herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)
   - [Herdr app glass, islands and floating-card layouts (29)](#herdr-app-glass-islands-and-floating-card-layouts)
   - [Herdr app layouts that imitate operating systems and desktops (19)](#herdr-app-layouts-that-imitate-operating-systems-and-desktops)
   - [Herdr app layouts that imitate apps, websites and hardware devices (18)](#herdr-app-layouts-that-imitate-apps-websites-and-hardware-devices)
   - [Herdr app sci-fi, space, anime and tactical HUD layouts (28)](#herdr-app-sci-fi-space-anime-and-tactical-hud-layouts)
   - [Herdr app cyberpunk, Matrix and neon layouts (21)](#herdr-app-cyberpunk-matrix-and-neon-layouts)
   - [Herdr app pixel-art RPG, retro game and franchise layouts (44)](#herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)
   - [Herdr app pixel-art offices, buildings and coworker scenes (27)](#herdr-app-pixel-art-offices-buildings-and-coworker-scenes)
   - [Herdr app animated pets, creatures and farm scenes (38)](#herdr-app-animated-pets-creatures-and-farm-scenes)
   - [Herdr app airport, sports and ship scene layouts (15)](#herdr-app-airport-sports-and-ship-scene-layouts)
   - [Herdr app color themes and theme generators (29)](#herdr-app-color-themes-and-theme-generators)
   - [Herdr app file-icon themes for the Files panel (5)](#herdr-app-file-icon-themes-for-the-files-panel)
3. [Herdr app mods and panels (1244)](#3-herdr-app-mods-and-panels)
   - [Herdr app developer workbench suites with Git, PR and file panels (38)](#herdr-app-developer-workbench-suites-with-git-pr-and-file-panels)
   - [Herdr app agent inbox, session, quota and workspace suites (29)](#herdr-app-agent-inbox-session-quota-and-workspace-suites)
   - [Herdr app small standalone mod packs without layouts (34)](#herdr-app-small-standalone-mod-packs-without-layouts)
   - [Herdr app Windows, WSL, remote and TUI-bridged mod suites (17)](#herdr-app-windows-wsl-remote-and-tui-bridged-mod-suites)
   - [Herdr app status-column boards such as Needs you, Working and Done (21)](#herdr-app-status-column-boards-such-as-needs-you-working-and-done)
   - [Herdr app multi-agent orchestration and supervisor panels (43)](#herdr-app-multi-agent-orchestration-and-supervisor-panels)
   - [Herdr app panels for external agent supervisors (8)](#herdr-app-panels-for-external-agent-supervisors)
   - [Herdr app Spaces sidebars with worktrees, branches and agent status (33)](#herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)
   - [Herdr app one-list sidebars merging Spaces, tabs and agents (28)](#herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)
   - [Herdr app sidebars grouped by machine and host (12)](#herdr-app-sidebars-grouped-by-machine-and-host)
   - [Herdr app automatic tab and space namers (16)](#herdr-app-automatic-tab-and-space-namers)
   - [Herdr app space folders, groups and tab groups (35)](#herdr-app-space-folders-groups-and-tab-groups)
   - [Herdr app space icons, avatars and sidebar branding (18)](#herdr-app-space-icons-avatars-and-sidebar-branding)
   - [Herdr app pane headers, terminal IDs and agent labels (15)](#herdr-app-pane-headers-terminal-ids-and-agent-labels)
   - [Herdr app closing, pinning and archiving spaces and tabs (20)](#herdr-app-closing-pinning-and-archiving-spaces-and-tabs)
   - [Herdr app interface tweaks and translations (14)](#herdr-app-interface-tweaks-and-translations)
   - [Herdr app inboxes of agents waiting on you (41)](#herdr-app-inboxes-of-agents-waiting-on-you)
   - [Herdr app desktop and phone alerts for finished agents (10)](#herdr-app-desktop-and-phone-alerts-for-finished-agents)
   - [Herdr app go-to popups and number shortcuts for spaces, tabs and agents (13)](#herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)
   - [Herdr app pane focus, movement and resize keys (29)](#herdr-app-pane-focus-movement-and-resize-keys)
   - [Herdr app dialogs that open a repository or branch as a new space (18)](#herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)
   - [Herdr app docks, floating terminals and command launchers (21)](#herdr-app-docks-floating-terminals-and-command-launchers)
   - [Herdr app agent restart, resume and session restore (26)](#herdr-app-agent-restart-resume-and-session-restore)
   - [Herdr app past-session search and history browsers (18)](#herdr-app-past-session-search-and-history-browsers)
   - [Herdr app plan-usage gauges in the status bar (30)](#herdr-app-plan-usage-gauges-in-the-status-bar)
   - [Herdr app per-provider quota and rate-limit panels (35)](#herdr-app-per-provider-quota-and-rate-limit-panels)
   - [Herdr app multi-account switchers and profile launchers (9)](#herdr-app-multi-account-switchers-and-profile-launchers)
   - [Herdr app token, cost and context usage dashboards (28)](#herdr-app-token-cost-and-context-usage-dashboards)
   - [Herdr app machine vitals and resource monitors (18)](#herdr-app-machine-vitals-and-resource-monitors)
   - [Herdr app live diagrams of agents and their helpers (17)](#herdr-app-live-diagrams-of-agents-and-their-helpers)
   - [Herdr app chat views for agent terminals (16)](#herdr-app-chat-views-for-agent-terminals)
   - [Herdr app prompt history, turn summaries and agent timelines (12)](#herdr-app-prompt-history-turn-summaries-and-agent-timelines)
   - [Herdr app Git sidebar for staging, stashing and branch switching (32)](#herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)
   - [Herdr app branch-graph overlays with merge and rebase actions (9)](#herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)
   - [Herdr app code-review panes with inline comments and threads (33)](#herdr-app-code-review-panes-with-inline-comments-and-threads)
   - [Herdr app Plannotator, Roborev and plan-review panes (7)](#herdr-app-plannotator-roborev-and-plan-review-panes)
   - [Herdr app GitHub and GitLab pull request panels (38)](#herdr-app-github-and-gitlab-pull-request-panels)
   - [Herdr app worktree setup and per-worktree helpers (16)](#herdr-app-worktree-setup-and-per-worktree-helpers)
   - [Herdr app file explorers and Files panel upgrades (31)](#herdr-app-file-explorers-and-files-panel-upgrades)
   - [Herdr app Markdown readers and file previewers (33)](#herdr-app-markdown-readers-and-file-previewers)
   - [Herdr app file and content search dialogs (7)](#herdr-app-file-and-content-search-dialogs)
   - [Herdr app editors and open-in-editor actions (15)](#herdr-app-editors-and-open-in-editor-actions)
   - [Herdr app note-taking panes and scratchpads (15)](#herdr-app-note-taking-panes-and-scratchpads)
   - [Herdr app embedded browsers and window viewers (14)](#herdr-app-embedded-browsers-and-window-viewers)
   - [Herdr app diagram, drawing and generated-UI panes (15)](#herdr-app-diagram-drawing-and-generated-ui-panes)
   - [Herdr app copy, quote, selection and dictation helpers (28)](#herdr-app-copy-quote-selection-and-dictation-helpers)
   - [Herdr app Linear issue panels (9)](#herdr-app-linear-issue-panels)
   - [Herdr app GitHub, Jira and self-hosted issue panels (22)](#herdr-app-github-jira-and-self-hosted-issue-panels)
   - [Herdr app spec, plan-file and ticket-file panels (18)](#herdr-app-spec-plan-file-and-ticket-file-panels)
   - [Herdr app project task boards and to-do lists (34)](#herdr-app-project-task-boards-and-to-do-lists)
   - [Herdr app deployment, CI and monitoring panels (10)](#herdr-app-deployment-ci-and-monitoring-panels)
   - [Herdr app container, database and cloud browsers (17)](#herdr-app-container-database-and-cloud-browsers)
   - [Herdr app task runners, simulators and device launchers (9)](#herdr-app-task-runners-simulators-and-device-launchers)
   - [Herdr app dialogs for connecting spaces to other machines (22)](#herdr-app-dialogs-for-connecting-spaces-to-other-machines)
   - [Herdr app panels for design, API and developer tools (14)](#herdr-app-panels-for-design-api-and-developer-tools)
   - [Herdr app skills, MCP and agent config panels (11)](#herdr-app-skills-mcp-and-agent-config-panels)
   - [Herdr app listening-port viewers (9)](#herdr-app-listening-port-viewers)
   - [Herdr app now-playing bars and media players (9)](#herdr-app-now-playing-bars-and-media-players)
   - [Herdr app games, timers and break-time extras (15)](#herdr-app-games-timers-and-break-time-extras)
   - [Herdr app mail, calendar, chat and watchlist panels (13)](#herdr-app-mail-calendar-chat-and-watchlist-panels)
   - [Herdr app mod managers, updaters and launchers (17)](#herdr-app-mod-managers-updaters-and-launchers)
4. [Agent status, MCP and notifications (62)](#4-agent-status-mcp-and-notifications)
   - [MCP and ACP bridges for AI clients (8)](#mcp-and-acp-bridges-for-ai-clients)
   - [Bridges to other terminals and agent platforms (14)](#bridges-to-other-terminals-and-agent-platforms)
   - [Agent status reporters and telemetry exporters (22)](#agent-status-reporters-and-telemetry-exporters)
   - [Chat bots, messaging bridges and webhook alerts (9)](#chat-bots-messaging-bridges-and-webhook-alerts)
   - [Voice control, dictation and audio alerts (5)](#voice-control-dictation-and-audio-alerts)
   - [Remote access and SSH helpers (4)](#remote-access-and-ssh-helpers)
5. [Worktrees, sessions, editors and terminal (88)](#5-worktrees-sessions-editors-and-terminal)
   - [Neovim, Vim and terminal-editor setups (6)](#neovim-vim-and-terminal-editor-setups)
   - [VS Code, Emacs, Obsidian and prompt-editor bridges (5)](#vs-code-emacs-obsidian-and-prompt-editor-bridges)
   - [Workspace pickers, launchers and session managers (10)](#workspace-pickers-launchers-and-session-managers)
   - [Workspace restore, agent resume and session forks (14)](#workspace-restore-agent-resume-and-session-forks)
   - [Multi-plugin bundles, icons and themes (4)](#multi-plugin-bundles-icons-and-themes)
   - [Git worktree and multi-repo workspace tools (5)](#git-worktree-and-multi-repo-workspace-tools)
   - [Live diff reviewers and turn checkpoints (4)](#live-diff-reviewers-and-turn-checkpoints)
   - [Git status, pull request and issue panels (7)](#git-status-pull-request-and-issue-panels)
   - [File managers, link openers and in-pane previews (7)](#file-managers-link-openers-and-in-pane-previews)
   - [Pane navigation, tiled overviews and keybinding helpers (4)](#pane-navigation-tiled-overviews-and-keybinding-helpers)
   - [Sidebar agent grouping, attention and approval overlays (9)](#sidebar-agent-grouping-attention-and-approval-overlays)
   - [Automatic tab and workspace namers (6)](#automatic-tab-and-workspace-namers)
   - [Quota, context and system resource monitors (7)](#quota-context-and-system-resource-monitors)
6. [Apps, clients and installation (158)](#6-apps-clients-and-installation)
   - [Native macOS terminal clients (6)](#native-macos-terminal-clients)
   - [Herdr app forks and custom builds (5)](#herdr-app-forks-and-custom-builds)
   - [Desktop agent-team and chat apps (5)](#desktop-agent-team-and-chat-apps)
   - [Windows, Linux and cross-platform desktop clients (11)](#windows-linux-and-cross-platform-desktop-clients)
   - [Desktop tray and Linux bar widgets (4)](#desktop-tray-and-linux-bar-widgets)
   - [iPhone and iPad clients (9)](#iphone-and-ipad-clients)
   - [Android clients (15)](#android-clients)
   - [Cross-platform mobile clients and relays (9)](#cross-platform-mobile-clients-and-relays)
   - [macOS menu bar agent trackers (8)](#macos-menu-bar-agent-trackers)
   - [macOS notch panels and floating widgets (6)](#macos-notch-panels-and-floating-widgets)
   - [Web workbenches and agent boards (5)](#web-workbenches-and-agent-boards)
   - [Phone web dashboards and chat apps (17)](#phone-web-dashboards-and-chat-apps)
   - [Self-hosted web terminals and session sharing (6)](#self-hosted-web-terminals-and-session-sharing)
   - [Hardware controllers, wearables and desk displays (7)](#hardware-controllers-wearables-and-desk-displays)
   - [Desktop pets and game-world agent viewers (4)](#desktop-pets-and-game-world-agent-viewers)
   - [Agent sandboxes, microVMs and remote hosts (7)](#agent-sandboxes-microvms-and-remote-hosts)
   - [Keep-awake and sleep control helpers (9)](#keep-awake-and-sleep-control-helpers)
   - [Prompt helpers, auto-approvers and credential dialogs (7)](#prompt-helpers-auto-approvers-and-credential-dialogs)
   - [Pane utilities, simulators and service monitors (4)](#pane-utilities-simulators-and-service-monitors)
   - [Nix flakes and system modules (4)](#nix-flakes-and-system-modules)
   - [Environment setups, shell tools and plugin directories (6)](#environment-setups-shell-tools-and-plugin-directories)
   - [Client SDKs and mod or layout starter templates (4)](#client-sdks-and-mod-or-layout-starter-templates)
7. [Resources](#resources)
8. [Reference](#reference)
9. [Herdr v1 (TUI) plugins (2883)](#herdr-v1-tui-plugins)

---

## 1. Run and orchestrate agents

*116 projects in 15 subcategories. Supervisors, delegation tools, coding loops, queues, and reusable workflow packs for running one or many agents.* Full list: [catalog/01-run-and-orchestrate.md](catalog/01-run-and-orchestrate.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1).

**Top 16 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,242 | Spawns Claude Code, Pi, Codex, and OpenCode agents into Herdr/tmux tabs and treehouse/Orca worktrees via shell skills and ship/scout contracts. |
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,746 | Runs the Rust desktop app with per-machine spaces, a sidebar for agent states and worker peeks, and herdr-core persistence across window closes. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,019 | Manages headless persistent terminals via the Rust hc CLI (run --bg, --keep, ls, attach, read, server) that survive disconnects and hc update. |
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 631 | Links Pi sessions via an IPC broker for 1:1 messaging, Pi history entries, turn auto-triggers, guided handovers, and Herdr pane launches. |
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Coordinates Claude Code, Codex, and Pi via herdr-core (hc) using CodeGraph context, typed guard hooks, and PR acceptance checks. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Drives oh-my-openagent lanes in Herdr tabs or headless hc sessions on Bun TypeScript with Slack/Discord/Telegram UI and 5-min verification. |
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Spawns, monitors, and closes split workers from a root Herdr app or TUI pane via hc-agent and herdr-agent with .claude-plugin skills. |
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs parallel Pi subagents in legacy Herdr panes or Herdr Core terminals with a live turn widget, single-turn interrupt, and /worktree handoff. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Manages up to 3 Claude Code delegates in Git worktrees and Herdr tabs via /coordinator, fleet_watch.py (Python), gh CLI, and Markdown notes. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Installs 39 phase skills across Claude Code, Codex, Droid, Pi, and OpenCode with brief and receipt validation and a Herdr socket lead loop. |
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules YAML cron prompts for Claude, Codex, and opencode in fresh git worktrees with per-task models, wake catch-up, and overlap skipping. |
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches agents to run background jobs via hc run --bg and hc wait, message peers with hc send/read/keys, and use hc exec/file across machines. |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 40 | Addresses tmux and Herdr sessions by garden id via entwurf_v2 with delivery receipts, reopening dormant siblings without sharing auth or tools. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 35 | Provides seven layouts (Board, Call, Chat, Code, Mission, Pasture, Threads), a Ctrl+B tmux-prefix mod, and keys.json for ~/.config/herdr-app. |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 23 | Dispatches 3-8 worker swarms across 8 CLIs via Python stdlib with --worktree isolation, decision logs, merge arbitration, and hidden evals. |
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 23 | Tracks live Herdr, terminal, T3 Code, and Hermes sessions in a Python/QML Omarchy bar with one-click Hyprland focus and API-key redaction. |

### Official Herdr projects and skill

*3 projects. Official Herdr tools run persistent desktop workspaces, manage headless hc terminals, and supply starter layouts and mods.*

| Project | Stars | What it does | Product Layer | Target OS | Protocol / CLI |
|---|--:|---|---|---|---|
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,746 | Runs the Rust desktop app with per-machine spaces, a sidebar for agent states and worker peeks, and herdr-core persistence across window closes. | Desktop app | macOS, Linux, Windows | OSC 7577, SSH, herdr-core |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,019 | Manages headless persistent terminals via the Rust hc CLI (run --bg, --keep, ls, attach, read, server) that survive disconnects and hc update. | Core runtime & CLI | macOS, Linux, Windows | hc (run, ls, attach, read) |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 35 | Provides seven layouts (Board, Call, Chat, Code, Mission, Pasture, Threads), a Ctrl+B tmux-prefix mod, and keys.json for ~/.config/herdr-app. | Example layouts & mods | — | JSON, mods, keys.json |

[Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=official-herdr-projects-and-skill)

### Skills that teach agents to operate Herdr

*9 projects. Installable skills and rule sets teaching coding agents to control Herdr sessions, peers, layouts, and mods.*

| Project | Stars | What it does | Herdr Surface | Install Format | Agents |
|---|--:|---|---|---|---|
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches agents to run background jobs via hc run --bg and hc wait, message peers with hc send/read/keys, and use hc exec/file across machines. | hc (herdr-core) | Skill dir (skills/hc) | Claude/Codex/pi/Antigravity |
| [**bext1998/herdr-core-skills**](https://github.com/bext1998/herdr-core-skills) | 9 | Ships SKILL.md and rules/herdr-core.md teaching hc schema/error codes, herdr-app layout/mod/shot ops, and macOS/Linux/Windows/WSL quirks. | hc + herdr-app | SKILL.md + rules + SPEC.md | Claude/Codex/OpenCode +3 |
| [**yangyang0507/herdr-skill**](https://github.com/yangyang0507/herdr-skill) | 3 | Replaces polling with hc send and herdr pane run delivery, adding herdr-runtime detection and Bash helper herdr-msg with reply-to/task headers. | hc + herdr-app + Herdr TUI | SKILL.md, Bash, openai.yaml | — |
| [**promovaweb/herdrfy**](https://github.com/promovaweb/herdrfy) | 3 | Guides agents to detect TUI/Desktop positions, reuse tabs while panes fit, and run full commands without aliases, with Portuguese guides/tests. | Herdr TUI + hc + herdr-app | skills/ + guides + tests | Claude Code/Codex/OpenCode |
| [**ksachdeva/agent-skills**](https://github.com/ksachdeva/agent-skills) | 1 | Searches GitHub for Herdr mods, downloads RECIPE.md without cloning, evaluates candidates via herdr-mod-search, and matches/saves in Python. | Herdr app mods (RECIPE.md) | SKILL.md + Python (apm.yml) | — |

**[All 9 projects →](catalog/01-run-and-orchestrate.md#skills-that-teach-agents-to-operate-herdr)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=skills-that-teach-agents-to-operate-herdr)

### Orchestration skills for lead agents

*16 projects. Agent skills and runbooks that let a lead session spawn, steer, and verify worker agents via Herdr.*

| Project | Stars | What it does | Agents | Coordinator | Verification |
|---|--:|---|---|---|---|
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Spawns, monitors, and closes split workers from a root Herdr app or TUI pane via hc-agent and herdr-agent with .claude-plugin skills. | Claude, Codex, Cursor +4 | Root pane + split workers | — |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 23 | Dispatches 3-8 worker swarms across 8 CLIs via Python stdlib with --worktree isolation, decision logs, merge arbitration, and hidden evals. | Claude, Codex, Pi, Grok +4 | Captain + 3-8 swarm | Review, arbitration, evals |
| [**robertodf99/fde-toolkit**](https://github.com/robertodf99/fde-toolkit) | 14 | Coordinates planner, implementer, and reviewer roles via herdr-core and agent-workflow, bundling Hook Me Up for macOS notification replies. | Claude Code, Codex | Plan / implement / review | Dedicated reviewer role |
| [**digitaltracer/agent-skills**](https://github.com/digitaltracer/agent-skills) | 6 | Leads a 2-4 Herdr tab council without writing code, adding --worktree runs, code-checked --autofix reviews, plus commit, PR, and CI skills. | Claude, Codex, OpenCode | Lead council (2-4 tabs) | Cross-review + --autofix |
| [**xphiwork-dot/herdr-skills**](https://github.com/xphiwork-dot/herdr-skills) | 4 | Pairs orchestrator and worker skills for herdr-core and Herdr TUI with scoped worktrees, handoff specs, inbox watchers, and diff/PR checks. | Claude, Codex, Oh My Pi +1 | Orchestrator + worker | Diff/PR verify + inbox gate |
| [**conscientiousness/herdr-rex-pstack-orchestrator**](https://github.com/conscientiousness/herdr-rex-pstack-orchestrator) | 2 | Runs pstack review loops in Herdr, Rex, or herdr-core, verifying diffs via independent reviewers and routing accepted findings to fix workers. | Pi, Codex, Claude +1 | Controller + pstack loop | Diff check + review panel |

**[All 16 projects →](catalog/01-run-and-orchestrate.md#orchestration-skills-for-lead-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=orchestration-skills-for-lead-agents)

### Lead-agent coordinators with worker tabs

*7 projects. Coordinators where a lead session dispatches parallel workers into Herdr tabs, Git worktrees, or guarded lanes.*

| Project | Stars | What it does | Agents | Isolation | Guards & Limits |
|---|--:|---|---|---|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,242 | Spawns Claude Code, Pi, Codex, and OpenCode agents into Herdr/tmux tabs and treehouse/Orca worktrees via shell skills and ship/scout contracts. | Claude, Pi, Codex, OpenCode | Herdr/tmux + treehouse/Orca | No cap; no-mistakes & PR |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Drives oh-my-openagent lanes in Herdr tabs or headless hc sessions on Bun TypeScript with Slack/Discord/Telegram UI and 5-min verification. | oh-my-openagent (omo) | Herdr tabs / hc headless | Mem/disk/pane & merge gates |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Manages up to 3 Claude Code delegates in Git worktrees and Herdr tabs via /coordinator, fleet_watch.py (Python), gh CLI, and Markdown notes. | Claude Code | Git worktrees + Herdr tabs | Max 3; 24h idle cleanup |
| [**selimdizer/lonca**](https://github.com/selimdizer/lonca) | 6 | Routes Claude Code, Codex, OpenCode, Copilot, and omp into Git worktrees and Herdr tabs with shims, git hooks, and cross-model/human PR gates. | Claude, Codex, OpenCode, +2 | Worktree/branch + Herdr tabs | Shims, hooks, human PR gate |

**[All 7 projects →](catalog/01-run-and-orchestrate.md#lead-agent-coordinators-with-worker-tabs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=lead-agent-coordinators-with-worker-tabs)

### Fleet control planes and CLI harnesses

*10 projects. Control planes and CLI harnesses for launching, routing, and supervising multi-agent fleets.*

| Project | Stars | What it does | Runtime | Agents | Multi-Host |
|---|--:|---|---|---|---|
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 23 | Tracks live Herdr, terminal, T3 Code, and Hermes sessions in a Python/QML Omarchy bar with one-click Hyprland focus and API-key redaction. | Omarchy bar, hc, terminals | 8: Claude, Codex, Hermes +5 | Herdr remote + Hermes peers |
| [**mupt-ai/context-drop**](https://github.com/mupt-ai/context-drop) | 20 | Discovers herdr, tmux, Rex, and desktop sessions in a Go CLI/TUI to route prompts and files and start or stop agents across an org mesh. | CLI/TUI · herdr, tmux, Rex | Claude, Codex, Pi, OpenCode | Org mesh across machines |
| [**ShenghaiWang/helm**](https://github.com/ShenghaiWang/helm) | 2 | Enforces human-confirmed gates before launching multi-role agents in isolated git worktrees via Python CLI with Herdr panes and a cost ledger. | CLI · Herdr panes / procs | 8: Claude, Cursor, Devin +5 | No (local-first) |
| [**fabriciof807/Tchelvis-Supervisor**](https://github.com/fabriciof807/Tchelvis-Supervisor) | 1 | Supervises parallel hc sessions via a Rust FSM daemon, SQLite WAL, Ratatui TUI queue, shell pruning, and deterministic or local-LLM triage. | hc, Ratatui TUI, UDS daemon | 8: Claude, Aider, Goose +5 | No (local-first UDS daemon) |
| [**jeffarese/herdr-pool**](https://github.com/jeffarese/herdr-pool) | 1 | Launches agents and sharded tests across local and SSH hc hosts by CPU/RAM load via a daemonless Rust CLI with worktree sync and pull --apply. | hc CLI + SSH remotes | Claude Code | Yes (SSH pool, CPU/RAM) |

**[All 10 projects →](catalog/01-run-and-orchestrate.md#fleet-control-planes-and-cli-harnesses)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=fleet-control-planes-and-cli-harnesses)

### Role-based agent teams and crew profiles

*13 projects. Multi-agent workflows and role-profile kits split tasks across planners, managers, workers, and reviewers.*

| Project | Stars | What it does | Roles | Agents | Config |
|---|--:|---|---|---|---|
| [**zanuartri/herdr-rig**](https://github.com/zanuartri/herdr-rig) | 11 | Dispatches tickets to rig/T-n worktrees across repos, merging passing reviews via self-reports, idle watchers, and an optional desktop board. | Orch, mgr, worker, reviewer | 7 CLIs (Claude, Codex+) | Agent skills + SQLite |
| [**sodam-ai/SoDam-Herdr-Orchestration-Kit**](https://github.com/sodam-ai/SoDam-Herdr-Orchestration-Kit) | 5 | Generates role tables, role cards, and Windows Herdr tab plans via PowerShell sync with auto-backups, cross-PC bundles, and an optional panel. | 12 (commander, verifier+) | Claude Code | Markdown (roles/*.md) |
| [**rarce/herdr-crew**](https://github.com/rarce/herdr-crew) | 4 | Spawns schema-checked Herdr TUI tabs per role, scales via add/close, and tracks blockers on a .herdr/status.json board with optional worktrees. | User-defined + coordinator | Claude Code, Codex, pi, agy | TOML (.herdr/crew.toml) |
| [**GenaroSalomone/foreman**](https://github.com/GenaroSalomone/foreman) | 3 | Dispatches ~/brain briefs via hw from a read-only brainer to worktree executors with non-polling callbacks, secret guards, and a cockpit mod. | Brainer + executor | Claude, pi, Antigravity CLI | Markdown + YAML frontmatter |
| [**WeightForge/herdr-agent-org**](https://github.com/WeightForge/herdr-agent-org) | 2 | Runs a Python-CLI PM, reviewer, and worker loop in per-worker git worktrees, waking the PM on escalations and resuming teams via .ai/ state. | PM, reviewer, worker (+eng) | 5 CLIs (Claude, Codex+) | JSON (.ai/TEAM.json)+skills |

**[All 13 projects →](catalog/01-run-and-orchestrate.md#role-based-agent-teams-and-crew-profiles)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=role-based-agent-teams-and-crew-profiles)

### Subagent spawning, routing and task delegation

*6 projects. Route tasks, spawn or mirror subagent panes, and return worker results to a parent coding session.*

| Project | Stars | What it does | Harnesses | Spawn & Scope | Runtime |
|---|--:|---|---|---|---|
| [**sorrellabs/brgr**](https://github.com/sorrellabs/brgr) | 5 | Spawns eight worker CLIs from Codex or Claude Code in Herdr split-pane git worktrees, auto-answering prompts and sealing accept/reject reports. | Codex/Claude -> 8 CLIs | Split panes + git worktree | Rust CLI + plugin |
| [**arvkonstantin/herdr-codex-subagents**](https://github.com/arvkonstantin/herdr-codex-subagents) | 4 | Opens a temporary read-only Herdr pane for each parallel Codex subagent via hook scripts and closes each pane when its work finishes. | Codex subagents | Temp read-only Herdr panes | Python Codex plugin/hooks |
| [**sirkirby/routr**](https://github.com/sirkirby/routr) | 4 | Evaluates briefs with Jev, Clef, Ollama, or GPT-6 Luna to route five CLIs into Herdr panes, tabs, or headless git worktrees with hc/wait/check. | Terminal lead -> 5 CLIs | Pane/tab/headless + worktree | JS (Bun) CLI + skills |
| [**moonquddus/lookout**](https://github.com/moonquddus/lookout) | 1 | Mirrors Claude Code subagents and background shells via hooks into live herdr-core peek or tab panes showing prompts, tool calls, and replies. | Claude Code only | herdr-core peek/tab panes | JS Herdr mod + hooks |

**[All 6 projects →](catalog/01-run-and-orchestrate.md#subagent-spawning-routing-and-task-delegation)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=subagent-spawning-routing-and-task-delegation)

### Peer messaging, mailboxes and context handoffs

*9 projects. Peer relays, durable mailboxes, and context bridges connect coding agents for messaging and session handovers.*

| Project | Stars | What it does | Agents | Transport | Session Handover |
|---|--:|---|---|---|---|
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 631 | Links Pi sessions via an IPC broker for 1:1 messaging, Pi history entries, turn auto-triggers, guided handovers, and Herdr pane launches. | Pi | Local IPC broker | Guided + Herdr pane launch |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 40 | Addresses tmux and Herdr sessions by garden id via entwurf_v2 with delivery receipts, reopening dormant siblings without sharing auth or tools. | Pi, Claude Code, Codex +4 | tmux / Herdr TUI / hc rails | Same-id sibling reopen |
| [**alepar/herdr-threads**](https://github.com/alepar/herdr-threads) | 6 | Persists threads and seat IDs across harness switches and SSH hosts without a relay server, adding channels, ACK deadlines, and p0 idle wakes. | Claude Code, Codex, Pi +3 | Herdr threads + SSH P2P | Cross-harness + seat switch |
| [**quangdang46/herdr_cross_session_messaging**](https://github.com/quangdang46/herdr_cross_session_messaging) | 2 | Runs herdr-routerd and a per-project SQLite pool for peer discovery, 1:1 threads, backoff retries, dead-lettering, and herdr-pool inbox pulls. | Any Herdr agent | Unix socket + SQLite | — |
| [**shentry/herdr-context-bridge**](https://github.com/shentry/herdr-context-bridge) | 1 | Transfers the active branch's effective Pi session context, including compaction summaries and native images, into another Pi, Claude Code, or Antigravity session inside the same Herdr workspace without LLM summarization. Ships as a Herdr app mod, Pi extension, and optional receiver hooks. | — | — | — |

**[All 9 projects →](catalog/01-run-and-orchestrate.md#peer-messaging-mailboxes-and-context-handoffs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=peer-messaging-mailboxes-and-context-handoffs)

### Fleet monitoring dashboards and human-decision queues

*4 projects. Dashboards and attention queues that surface live agent states, blocked workers, and pending human decisions.*

| Project | Stars | What it does | Interface | States Tracked | Reply / Approve |
|---|--:|---|---|---|---|
| [**zyrre/corgi**](https://github.com/zyrre/corgi) | 1 | Runs Git worktree supervisors for Claude Code and Codex with a Herdr sidebar card, Omarchy widget, context and plan usage, and click-to-merge. | Herdr app + Omarchy widget | WORKING, BLOCKED, DONE, IDLE | Click-to-merge in Herdr |
| [**orascope/herdr-tower**](https://github.com/orascope/herdr-tower) | 0 | Groups Claude Code, Codex, Gemini, and opencode sessions by machine, workspace, tab, and pane in Herdr TUI with a resizable output preview. | Herdr TUI workspace/popup | working, idle/waiting, done | — |
| [**timjonez/herd-orchestrator-cli**](https://github.com/timjonez/herd-orchestrator-cli) | 0 | Watches Herdr TUI and hc Claude Code sessions without an LLM, queues decisions in queue.json for ack/dismiss, and sends desktop or Herdr toasts. | CLI + desktop/Herdr toasts | needs_decision, settled | Ack/dismiss via CLI |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#fleet-monitoring-dashboards-and-human-decision-queues)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=fleet-monitoring-dashboards-and-human-decision-queues)

### Task pipelines, code review and approval gates

*10 projects. Run structured coding pipelines, cross-model reviews, and approval gates that guide tasks from spec to pull request.*

| Project | Stars | What it does | Pipeline Phases | Approval Gates | Specs & Artifacts |
|---|--:|---|---|---|---|
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Coordinates Claude Code, Codex, and Pi via herdr-core (hc) using CodeGraph context, typed guard hooks, and PR acceptance checks. | — | Guard hooks, PR acceptance | GitHub issue/PR, contracts |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Installs 39 phase skills across Claude Code, Codex, Droid, Pi, and OpenCode with brief and receipt validation and a Herdr socket lead loop. | 7 phases (scope→…→retro) | Contract validator, human | Briefs, receipts, records |
| [**captjt/rex-reviewer**](https://github.com/captjt/rex-reviewer) | 11 | Runs parallel blind Codex and Claude Code PR reviews in worktrees on herdr-core or Rex, plus a checker agent and macOS menu bar queue. | 5 phases (request→…→post) | Checker agent, ask/auto | .tmp/context/, draft reviews |
| [**robi42/factory**](https://github.com/robi42/factory) | 4 | Pairs Claude Code planning and building with Codex in Herdr TUI panes, enforcing dual approval, Beads tasks, and test and branch guardrails. | 5 phases (plan→…→merge) | Dual review, tests, human | Beads (bd), guardrails.txt |
| [**DanielFGray/foreman**](https://github.com/DanielFGray/foreman) | 2 | Routes backlog tasks through user-drawn block pipelines with on/ask/off gates, model-ladder Reviewer escalation, and a Herdr app pane. | 5 phases (queue→…→land) | on/ask/off at 4 stages | Blocks, tasks / GitHub |

**[All 10 projects →](catalog/01-run-and-orchestrate.md#task-pipelines-code-review-and-approval-gates)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=task-pipelines-code-review-and-approval-gates)

### Issue, PR and tracker-driven agent launchers

*6 projects. Issue browsers, PR managers, and poll daemons that launch coding agents in Git worktrees from GitHub, Linear, or trackers.*

| Project | Stars | What it does | Issue Trackers | Agents | Trigger Mode |
|---|--:|---|---|---|---|
| [**mrolafsson/herdr-linear**](https://github.com/mrolafsson/herdr-linear) | 10 | Lists Linear issues by workflow status in Go; one key assigns you, sets In Progress, creates an origin/main worktree, and prompts Claude Code. | Linear | Herdr agents (Claude Code) | Manual (TUI / app hotkey) |
| [**mrolafsson/herdr-github**](https://github.com/mrolafsson/herdr-github) | 8 | Manages GitHub PRs in Go across Mine/Review/repo tabs, toggling draft/ready, updating/merging, and running Claude Code in PR or fork worktrees. | GitHub Pull Requests | Herdr agents (Claude Code) | Manual (TUI / Herdr app) |
| [**tomoasleep/herdr-symphony**](https://github.com/tomoasleep/herdr-symphony) | 3 | Polls GitHub Projects, file, or schedule trackers in a headless TypeScript daemon, running OpenCode or Claude Code in per-issue gwq worktrees. | GH Projects, file, schedule | OpenCode, Claude Code | Poll (headless daemon) |
| [**juanakajuan/dispatch**](https://github.com/juanakajuan/dispatch) | 1 | Tracks GitHub issues/PRs & sessions in a Rust TUI, running Claude, Codex, OpenCode, Antigravity, or Pi in .claude/worktrees/ via Herdr or tmux. | GitHub Issues/PRs (gh CLI) | Claude, Codex, OpenCode +2 | Manual launch (60s poll) |

**[All 6 projects →](catalog/01-run-and-orchestrate.md#issue-pr-and-tracker-driven-agent-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=issue-pr-and-tracker-driven-agent-launchers)

### Kanban and shared task boards for agents

*4 projects. Shared Kanban boards and mission ledgers track agent claims, dependencies, progress, and blocked work.*

| Project | Stars | What it does | Board Storage | Claim / Lock | Agents |
|---|--:|---|---|---|---|
| [**philals/mission-control-capcom**](https://github.com/philals/mission-control-capcom) | 1 | Splits Jira stories into PR-sized tasks and tracks dependencies, draft PRs, and GitHub CI across a Rust TUI, Web UI, and Herdr plugin. | Local JSON + Markdown | — | Claude Code |
| [**jellespijker/herdr-kanban**](https://github.com/jellespijker/herdr-kanban) | 1 | Runs GitHub Projects v2 Kanban in a Herdr GPUI mod and TUI with per-ticket Git worktrees, dependency waves, and file-overlap alerts. | GitHub Projects v2 & Issues | Optimistic comment leases | Claude, Codex, OpenCode +3 |
| [**GumbyEnder/herdr-devboards**](https://github.com/GumbyEnder/herdr-devboards) | 0 | Connects Dev Boards to a five-lane curses Herdr pane, dispatching briefs to idle panes and claiming, delivering, or escalating missions. | Remote Dev Boards API | API claim + auto-heartbeat | Hermes / Herdr panes |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#kanban-and-shared-task-boards-for-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=kanban-and-shared-task-boards-for-agents)

### Scheduled routines, prompt queues and event triggers

*10 projects. Schedulers, heartbeats, workflow runners, and event watchers that launch or prompt Herdr agents.*

| Project | Stars | What it does | Triggers | Guards & Retry | Daemon / Host |
|---|--:|---|---|---|---|
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules YAML cron prompts for Claude, Codex, and opencode in fresh git worktrees with per-task models, wake catch-up, and overlap skipping. | Wall-clock cron | Overlap skip; wake catch-up | Plugin & desktop app mod |
| [**bon5co/bermuda**](https://github.com/bon5co/bermuda) | 13 | Runs Claude Code cron jobs and multi-step flows in Herdr splits with overwatch retries, leased resource claims, and human-input parking. | Cron & multi-step flows | Leased claims; flow retries | Plugin, mods & bermuda CLI |
| [**mikedclarke/herdr-shepherd**](https://github.com/mikedclarke/herdr-shepherd) | 8 | Executes cron routines, working-hours heartbeats, and timed headless scripts, opening agent runs in workspace tabs with native state detection. | Cron, heartbeats, scripts | Hours gate; state detection | Plugin or standalone daemon |
| [**kimsuhan/herdr-scheduler**](https://github.com/kimsuhan/herdr-scheduler) | 5 | Adds an in-app JS mod for recurring prompts and polling watchers, running agents in peeks, tabs, or hc worktrees with a timeline and history. | Intervals, days, JS watchers | Missed-run catch-up option | In-app mod (no daemon/CLI) |
| [**cantona/herdr-triggers**](https://github.com/cantona/herdr-triggers) | 3 | Polls TUI panes and app terminals every 200 ms with triggers.toml regex rules, firing send_text, notify, run, coprocess, or tab_mark actions. | Pane regex match (200 ms) | tail_within, once, burst cap | herdr-triggersd & login svc |

**[All 10 projects →](catalog/01-run-and-orchestrate.md#scheduled-routines-prompt-queues-and-event-triggers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=scheduled-routines-prompt-queues-and-event-triggers)

### Pi subagents and Herdr control extensions

*5 projects. Pi extensions that spawn subagents in Herdr panes or terminals and expose pane, terminal, or worktree controls.*

| Project | Stars | What it does | Pi Integration | Herdr Controls | Spawning & Runtime |
|---|--:|---|---|---|---|
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs parallel Pi subagents in legacy Herdr panes or Herdr Core terminals with a live turn widget, single-turn interrupt, and /worktree handoff. | subagent, /worktree, widget | /worktree, sidebar focus | Async (legacy pane & hc) |
| [**July24/pier**](https://github.com/July24/pier) | 9 | Adds todo_write, subagent, terminal, and ask_user_question plus /todos to Pi, using herdr-core terminal.run and pipe-channel sockets. | 4 tools, /todos, widget | hc run/read/send/kill | Interactive (hc, opt. app) |
| [**andrewfung729/pi-herdr-subagents**](https://github.com/andrewfung729/pi-herdr-subagents) | 0 | Spawns parallel Pi subagents in right-hand herdr-app/hc or herdr TUI splits, renaming each pane, keeping main focus, and steering results back. | subagent tool & widget | split, close, rename, focus | Async splits (app/hc & TUI) |

**[All 5 projects →](catalog/01-run-and-orchestrate.md#pi-subagents-and-herdr-control-extensions)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=pi-subagents-and-herdr-control-extensions)

### Pi foremen and crews that coordinate workers

*4 projects. Pi foremen and supervisors that dispatch, isolate, and monitor multi-agent worker crews in Herdr.*

| Project | Stars | What it does | Worker Isolation | Dispatch & Comms | Progress Monitoring |
|---|--:|---|---|---|---|
| [**tobi/pi-herdr-workers**](https://github.com/tobi/pi-herdr-workers) | 17 | Coordinates Pi workers in neighboring Herdr panes using /team, CreateAgentPanel, /split-handoff, and /split-fork with XDG inboxes. | Separate Herdr panes | SendToAgent + XDG inbox | /team list, /loop, hc |
| [**MikkelKappelPersson/shepherd**](https://github.com/MikkelKappelPersson/shepherd) | 9 | Spawns specialized Pi and OpenCode agents in visible Herdr or hc panes with narrow prompts, granular context, and durable session fieldnotes. | Herdr/hc + narrow context | /shepherd spawn, fieldnotes | Panes + /shepherd agents |
| [**zzjcool/pi-legion**](https://github.com/zzjcool/pi-legion) | 2 | Supervises recursive centurion, worker, and scout Pi squads with worktree hc terminals, legion_mail, legion_phase, and SQLite WAL state. | In-process; worktree rpc/hc | legion_mail + branch MRs | legion.db + /legion UI |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#pi-foremen-and-crews-that-coordinate-workers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=pi-foremen-and-crews-that-coordinate-workers)

---

## 2. Herdr app layouts and themes

*456 projects in 18 subcategories. Full-window layouts, scenes and color themes for the Herdr desktop app.* Full list: [catalog/02-herdr-app-layouts.md](catalog/02-herdr-app-layouts.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=2).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 84 | Maps spaces to night-office floors and machines to metro lines, seating Claude Code, Codex, OpenCode, and Antigravity as draggable pets. |
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 59 | Pairs the Estro layout with 10 mod folders for Better Changes diffs, Better Files, Better Search, and Go-backed Branch PR and Issue panels. |
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 48 | Renders eight RPG job sprites with HP/SP context-quota bars, fantasy machine buildings, and git counts for Claude Code, Codex, and OpenCode. |
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 44 | Turns Herdr into multi-project mission control with CLI/chat views, iOS/Android simulator and web previews, and six mods via install.sh/.ps1. |
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 41 | Maps coding agents to hero classes in an isometric fantasy village with activity-hook animations, subagent wisps, and day-night lighting. |
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Renders agents in a standalone bottom strip as the first 151 pixel-art Pokémon with click-to-jump and an alt-shift-p sprite picker. |
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 29 | Places input-waiting Claude Code agents first on a horizontal strip, with a local/Tailscale project sidebar, markdown-panel, and open-with. |
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 27 | Rebuilds Omarchy with flat wallpaper tiles, Claude/Codex/pi status spinners, 5-hour/7-day AI quotas, file trees, Git diffs, and commit graphs. |
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 26 | Removes the tab bar for a slim command bar, hover pane headers, Alt+F search sheet, and 44-480 px sidebar grouping agents by attention. |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 22 | Adds a ctrl-shift-i office strip above terminals that jumps to sessions on click, with chibi staff, animal interns, video calls, and a cat. |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 18 | Adds LCARS, Slate, and Board layouts plus a Shepherdr theme, surfacing agents via status pills, task graphs, or kanban columns with Focus (F). |
| [**carstenlucke/herdr-roundup**](https://github.com/carstenlucke/herdr-roundup) | 16 | Adds the Roundup layout with Git-filtered roundup-files, floating or tabbed roundup-preview (Markdown, PDF, CSV, code), and shipped hunk diffs. |
| [**CodeyPacker/herdr-mods**](https://github.com/CodeyPacker/herdr-mods) | 16 | Renders panels as rounded card islands in any theme and adds a Messenger-style Claude Code/Codex chat pane with branch, git-good, and jump. |
| [**CHO-kr/frieren**](https://github.com/CHO-kr/frieren) | 15 | Monitors multi-account Claude Code and Codex quotas in a Korean Windows layout with 3 session lists, account handoff, and pixel battle stages. |
| [**Dan4eck/herdr-prodsovet**](https://github.com/Dan4eck/herdr-prodsovet) | 14 | Adds PA-Advanced/Light layouts (5 mods) with a worktree/session tree, editor, ripgrep, Git Changes, gh GitHub/Issues, and Claude/Codex forking. |
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 14 | Styles frosted cards with 10px gaps, space-grouped agents, and an Appearance dialog for 5 glass levels and 7 built-in or custom backgrounds. |
| [**CarlosHPlata/herdr-termlink**](https://github.com/CarlosHPlata/herdr-termlink) | 14 | Restyles Herdr as a NASA-punk mission console with 5 mods, pixel-sprite agents, a 3-state rail, and a keyboard Files/Changes panel. |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 14 | Turns agents into Fellowship pixel sprites across seven realms, shifting Shire light to Mordor dark themes with context bars and alert sounds. |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 14 | Maps agents in a standalone mod to 974 Pokémon and 104 forms with Mega Evolution, item/box menus, and drag-to-battle wild encounters. |
| [**vib-z/tremor**](https://github.com/vib-z/tremor) | 12 | Restyles Herdr after shadcn/ui and T3 Code with a workspace tree, factory map, quota bars, Cmd+K palette, and Claude Code/Codex chat toggle. |

### Herdr app multi-layout packs

*18 projects. Collections of complete Herdr app layouts and companion mods packaged for standalone installation.*

| Project | Stars | What it does | Layouts | Visual Styles | Bundled Mods |
|---|--:|---|---|---|---|
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 44 | Turns Herdr into multi-project mission control with CLI/chat views, iOS/Android simulator and web previews, and six mods via install.sh/.ps1. | 1 (Over9k) | Mission control, chat view | 6 (launcher, sidebar, +4) |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 18 | Adds LCARS, Slate, and Board layouts plus a Shepherdr theme, surfacing agents via status pills, task graphs, or kanban columns with Focus (F). | 3 (+1 Shepherdr theme) | LCARS, Slate, Board | mods/<name>/ per layout |
| [**vib-z/herdr-layouts**](https://github.com/vib-z/herdr-layouts) | 7 | Adds seven Herdr 0.1.7 layouts (Crew Board, Night City, Falling Code, Queue, Noir Office, Control Panel, Fleet Tab) with mods and 12s demos. | 7 | Crew Board, Night City, +5 | 1 dedicated mod per layout |
| [**isaacin42/herdr-layouts**](https://github.com/isaacin42/herdr-layouts) | 4 | Adds eight whole-window layouts (Bloomberg, Desk, Pass, Mixtape, Orienteering, Orrery, Darkroom, Neon) with mods, keys.json, and SIL OFL fonts. | 8 | Bloomberg, Desk, Pass, +5 | mods/<name>/ per layout |
| [**jpe0824/herdr-layouts**](https://github.com/jpe0824/herdr-layouts) | 3 | Adds kanbandrawer (bottom git-worktree kanban drawer with Claude Code PostToolUse hook) and termchat (right-panel Termchat with unread badges). | 2 | Kanban drawer, Termchat | mods/ + support scripts |
| [**lamngockhuong/termote-herdr-layouts**](https://github.com/lamngockhuong/termote-herdr-layouts) | 2 | Adds three system light/dark Termote layouts with ctrl-shift-l cycling, pane open/link/QR actions, and file-browser and git-changes panels. | 3 | Neutral, terminal, native | termote, files, changes |

**[All 18 projects →](catalog/02-herdr-app-layouts.md#herdr-app-multi-layout-packs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-multi-layout-packs)

### Herdr app compact sidebar and borderless window layouts

*32 projects. Herdr app layouts rearrange window chrome into compact sidebars, rails, horizontal strips, portrait bars, and card panes.*

| Project | Stars | What it does | Chrome Style | Tab Strip | Bundled Mods |
|---|--:|---|---|---|---|
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 29 | Places input-waiting Claude Code agents first on a horizontal strip, with a local/Tailscale project sidebar, markdown-panel, and open-with. | Horizontal agent strip | One strip, full-width panes | kanso, markdown, open-with |
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 26 | Removes the tab bar for a slim command bar, hover pane headers, Alt+F search sheet, and 44-480 px sidebar grouping agents by attention. | Compact rail, slim cmd bar | None (Alt+F search sheet) | Included in mods/ & themes/ |
| [**vib-z/tremor**](https://github.com/vib-z/tremor) | 12 | Restyles Herdr after shadcn/ui and T3 Code with a workspace tree, factory map, quota bars, Cmd+K palette, and Claude Code/Codex chat toggle. | Quiet shadcn/T3 chrome | Machine tabs + split bar | Chat, factory map, quota |
| [**eznix86/herdr-arc-space**](https://github.com/eznix86/herdr-arc-space) | 4 | Moves top tabs into a cmd+s collapsible Arc sidebar with color-wheel space gradients, Arc context menus, cmd+t launcher, and 4 gpui-kit mods. | Arc-style, no top strip | Vertical tabs + chips | arc-space*, launcher/palette |
| [**abdh01h/herdr-agentee-theme**](https://github.com/abdh01h/herdr-agentee-theme) | 2 | Builds a Carbon-dark workspace with a 256 px rail, Files/Agents/System panel, diff/blame editor, git branch/commit tools, and install.sh/ps1. | Compact Carbon rail + panel | Icon-tabbed right panel | agentee-*, editor, themes |
| [**mercy719/herdr-arc**](https://github.com/mercy719/herdr-arc) | 1 | Adds an Arc/Dia sidebar with status-lit project tiles filtering Claude Code sessions, restart/resume actions, Board panel, and EN/ZH support. | Arc / Dia style sidebar | arc-tabs (project sessions) | arc-chrome, arc-tabs, Board |
| [**adittanu/genz**](https://github.com/adittanu/genz) | 1 | Builds a scrollbar-free Spaces/Agents sidebar with bordered pane cards, a Settled shelf that settles/parks idle agents, and 5-CLI resume. | Cards, no status/scroll | Pill tabs + folded chevron | mods, backgrounds, sounds |
| [**miguelalexanderdiaz/herdr-portrait-layout**](https://github.com/miguelalexanderdiaz/herdr-portrait-layout) | 1 | Moves spaces into foldable columns on a ctrl-shift-y top/bottom bar for vertical monitors, with a waiting-agent picker and Files/Changes panel. | Portrait top/bottom bar | Tab bar below space columns | portrait-tree, bar, panel |

**[All 32 projects →](catalog/02-herdr-app-layouts.md#herdr-app-compact-sidebar-and-borderless-window-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-compact-sidebar-and-borderless-window-layouts)

### Herdr app layouts with built-in usage and system panels

*14 projects. Whole-window Herdr app layouts embedding plan usage gauges, system metrics, or workflow panels beside agents.*

| Project | Stars | What it does | Providers | System Metrics | Built-in Panels |
|---|--:|---|---|---|---|
| [**CHO-kr/frieren**](https://github.com/CHO-kr/frieren) | 15 | Monitors multi-account Claude Code and Codex quotas in a Korean Windows layout with 3 session lists, account handoff, and pixel battle stages. | Claude Code, Codex | — | Usage bars, 3 session lists |
| [**dissimulate/bettr**](https://github.com/dissimulate/bettr) | 6 | Arranges terminals between a 268 px CPU/GPU/RAM and quota sidebar and 6 right panels (Files, Changes, Activity, Subagents, Context, Cache). | Claude Code, Codex | CPU, GPU, RAM | Usage, Activity, Context |
| [**ozcberkay/herdr-coban**](https://github.com/ozcberkay/herdr-coban) | 4 | Combines Mac CPU/RAM/disk/battery (machine-vitals), Claude limits/session (claude-status), and per-tab markdown notes beside Files and Changes. | Claude Code | CPU, RAM, disk, battery | Limits, Tab notes, Files |
| [**chelebyy/herdr-agent-workspace**](https://github.com/chelebyy/herdr-agent-workspace) | 3 | Tracks host CPU/RAM/GPU, per-terminal Windows/Linux vitals, Claude/Codex quotas, sub-agent trees, and team pulse in a Turkish/English layout. | Claude, Codex, OpenCode | CPU, RAM, GPU + per-agent | Quota, agent vitals, pulse |
| [**Torbraw/herdr-setup**](https://github.com/Torbraw/herdr-setup) | 1 | Deploys a compact layout to ~/.config/herdr-app with backups, metering local Codex and Claude logins via provider-usage plus optional OpenCode. | Codex, Claude (+OpenCode) | — | Sidebar usage meters |
| [**Piioni/herdr-dots**](https://github.com/Piioni/herdr-dots) | 1 | Bundles relevo Claude Code usage and handoff, better-sidebar (pinned tabs, PR badges), GitHub PRs, Linear, .tasks/ scripts, and ion-* mods. | Claude Code | — | Usage, PRs, Linear, .tasks/ |

**[All 14 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-with-built-in-usage-and-system-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-with-built-in-usage-and-system-panels)

### Herdr app layouts that look like a code editor

*22 projects. Editor-style Herdr app layouts with explorer sidebars, file and diff panels, tab strips, and status lines.*

| Project | Stars | What it does | Editor Style | Built-in Panels | Tabs & Chrome |
|---|--:|---|---|---|---|
| [**dantech99/herdr-zed-layout**](https://github.com/dantech99/herdr-zed-layout) | 9 | Builds a Tokyo Night Zed layout with 7 zed-* mods, a 32px breadcrumb titlebar, drag-reordered tabs, and per-space Files and Changes panels. | Zed (Tokyo Night) | Agents, Files, Changes | 32px breadcrumbs, Zed tabs |
| [**h3y6e/dotfiles · dot_config/herdr-app**](https://github.com/h3y6e/dotfiles/tree/main/dot_config/herdr-app) | 6 | Groups spaces and tabs as projects and threads in a Zebra sidebar with Files/Changes panels, thin status bar, supporting mods, and RECIPE.md. | Zebra (flat editor) | Sidebar, Files, Changes | Unified sidebar tabs |
| [**jotyy/herdr-ovis-studio**](https://github.com/jotyy/herdr-ovis-studio) | 4 | Renders an Ovis Studio UI using 3 ovis-studio* mods, a ⌘P command bar, cutout tabs with split/zoom buttons, and an attention-grouped sidebar. | Ovis Studio | Sidebar, ⌘P bar, Status | Breadcrumbs, cutout tabs |
| [**mirkobozzetto/herdr-app-config**](https://github.com/mirkobozzetto/herdr-app-config) | 3 | Adds a keyboard-first layout with Ctrl+Space/Cmd+/ menus, Files/Review/Graph/Usage panels, and Claude Code, pi, omp, and Prime Agent support. | Keyboard-first (Mirko) | Files, Review, Graph, Usage | Full active, shrinking tabs |
| [**EmmanuelVernet/herdr-neovim**](https://github.com/EmmanuelVernet/herdr-neovim) | 3 | Emulates LazyVim via 10 lazyvim* mods with bufferline, neo-tree, Trouble agents, lualine, noice cmdline, snacks pickers, which-key, and flash. | Neovim (LazyVim) | Neo-tree, Trouble, Lualine | Bufferline + pane winbars |
| [**yama-lei/herdr-editor-layout**](https://github.com/yama-lei/herdr-editor-layout) | 1 | Mirrors a VS Code workbench using activity and open-vscode mods, a 300px Explorer/Search/SCM sidebar, drag-and-drop uploads, and image paste. | VS Code | Explorer, Search, SCM | Command center, bottom tabs |
| [**honghuangdc/herdr-layout-soybean**](https://github.com/honghuangdc/herdr-layout-soybean) | 1 | Pairs a 256px spaces/agents sidebar and Chrome-style tabs with a 360px 6-tool Files/GitHub panel, 40px status bar, and #0b0b0b agentee theme. | Soybean (Chrome-tab) | Sidebar, Files/GitHub (6) | Chrome strip, no titlebar |

**[All 22 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-look-like-a-code-editor)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-that-look-like-a-code-editor)

### Herdr app layouts with Files, Changes and Git panels

*46 projects. Herdr app layouts pairing terminals with file trees, Git diff and staging panels, commit graphs, and PR views.*

| Project | Stars | What it does | Git, Diff & PR | File Explorer | Layout & Mods |
|---|--:|---|---|---|---|
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 59 | Pairs the Estro layout with 10 mod folders for Better Changes diffs, Better Files, Better Search, and Go-backed Branch PR and Issue panels. | Better Changes, PR & Issue | Better Files, Better Search | Estro layout; 10 mod folders |
| [**carstenlucke/herdr-roundup**](https://github.com/carstenlucke/herdr-roundup) | 16 | Adds the Roundup layout with Git-filtered roundup-files, floating or tabbed roundup-preview (Markdown, PDF, CSV, code), and shipped hunk diffs. | Shipped changes & hunk diff | Icons, Git filter & preview | Roundup; files/preview/pane |
| [**Dan4eck/herdr-prodsovet**](https://github.com/Dan4eck/herdr-prodsovet) | 14 | Adds PA-Advanced/Light layouts (5 mods) with a worktree/session tree, editor, ripgrep, Git Changes, gh GitHub/Issues, and Claude/Codex forking. | Changes, gh GitHub & Issues | Tabs, editor, MD, rg search | PA-Advanced/Light; 5 mods |
| [**SOUMITRO-SAHA/herdr-mIDE**](https://github.com/SOUMITRO-SAHA/herdr-mIDE) | 4 | Adds a minimal IDE layout (4 mods) with a 440px right panel, Git-colored file tree, inline editor, tri-state staging, and syntax diff viewer. | Tri-state stage, syntax diff | Git-colored tree, editor | mIDE 268/440px; 4 mods |
| [**kidoln/herdr_desktop_mods**](https://github.com/kidoln/herdr_desktop_mods) | 3 | Bundles 9 mods in the herdr-git layout with a VS Code Git panel, side-by-side diffs, commit graph, CRUD file manager, and a 52px icon rail. | VS Code Git, diffs & graph | Multi-select, CRUD, preview | herdr-git 52px rail; 9 mods |
| [**Tuuxic/herdr-tuuxic**](https://github.com/Tuuxic/herdr-tuuxic) | 3 | Packs 18 mods and 26 themes into a framed layout with tuuxic-files previews, tuuxic-changes diffs/graph, command palette, and usage meters. | Diffs, commit/branch graph | tuuxic-files, read-only view | 3-col; 18 mods, 26 themes |
| [**bborrero14/herdr-file-preview**](https://github.com/bborrero14/herdr-file-preview) | 2 | Renders GFM Markdown, zoomable Mermaid diagrams, diffs, and a GitLab-style commit graph beside a local/remote cwd tree in the main-fp layout. | Diffs & GitLab-style graph | Cwd tree, MD/Mermaid/code | main-fp; side panel or popup |
| [**alarboulletmarin/herdr-github**](https://github.com/alarboulletmarin/herdr-github) | 2 | Extends the main layout with Zed-style Changes (hunk staging, commit graph) and a gh GitHub panel for PRs, issues, CI failure logs, and boards. | Zed Changes, gh PR/CI/graph | Shipped Files panel | main; GitHub & Changes mods |
| [**jaskranx1/herdr-agent-lens**](https://github.com/jaskranx1/herdr-agent-lens) | 2 | Adds a 4-mode workspace (Build, Understand, Changes, Activity) with Claude/Codex inspection, split/unified diffs, commit graph, and GitHub PRs. | VS Code Git; diff/graph/PR | — | 4-mode; Agent Lens & themes |
| [**johanvillalbab/sho-herdr-mode**](https://github.com/johanvillalbab/sho-herdr-mode) | 2 | Builds the Craft-themed main-craft 3-column layout and 8 mods with localhost/Lima CI monitors, Files, craft-issues, git-graph, notes, and plans. | git-graph, branch & issues | Herdr shipped files panel | main-craft 3-col; 8 mods |

**[All 46 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-with-files-changes-and-git-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-with-files-changes-and-git-panels)

### Herdr app dark and monochrome minimal layouts

*16 projects. Whole-window Herdr layouts in near-black or graphite tones with restrained palettes, reduced chrome, and quiet sidebars.*

| Project | Stars | What it does | Palette | Layout & Chrome | Bundled Mods |
|---|--:|---|---|---|---|
| [**realtonypark/herdr-factory**](https://github.com/realtonypark/herdr-factory) | 10 | Applies a borderless warm near-black layout and 6 factory-* mods with a dot-matrix prompt home, recency sidebar, and Files/Changes toggle. | Warm near-black | Borderless, hover headers | 6 factory-* mods |
| [**othavi0/noctua-layout**](https://github.com/othavi0/noctua-layout) | 6 | Styles Herdr in blue-free graphite with Omarchy Noctua ANSI colors, a 52px avatar rail, Claude Code status dots, and git branch/diff counts. | Neutral graphite, no blue | 52px folding avatar rail | noctua-* (spaces, changes) |
| [**iampedii/afterhours**](https://github.com/iampedii/afterhours) | 4 | Adds dark and light terracotta (#d2704a) cards, a <160px icon rail, file tree, and an audio-reactive tab-bar equalizer with pixel figures. | Near-black & #d2704a | Rounded cards, <160px rail | Bundled mods in mods/ |
| [**0OZ/coss-design**](https://github.com/0OZ/coss-design) | 3 | Frames the work area in one rounded shadcn dashboard-01 card with 1px hairlines, subtle header focus cues, and oz-spaces/oz-changes mods. | Near-black, grays + status | 1 rounded card, no frames | oz-* (oz-spaces, oz-changes) |
| [**cybertron288/herdr-nightfall**](https://github.com/cybertron288/herdr-nightfall) | 1 | Bundles 7 mods in a graphite shell with a 300px sidebar, git/Claude Code chips, and a Files, Changes, CI, Slack, and YouTube Music side panel. | Graphite whole-window | 300px sidebar, bottom chips | 7 (filetree, ci-dash, slack) |
| [**yych42/herdr-layout-cli**](https://github.com/yych42/herdr-layout-cli) | 1 | Flattens Herdr into a square, cardless #151a21 layout in Departure Mono with 1px #1f2530 dividers and a 220px sidebar with a 32px top row. | Single dark #151a21 | Square, gapless, 32px top | Bundled mods in mods/ |

**[All 16 projects →](catalog/02-herdr-app-layouts.md#herdr-app-dark-and-monochrome-minimal-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-dark-and-monochrome-minimal-layouts)

### Herdr app layouts in named color palettes such as Catppuccin, Nord and Dracula

*35 projects. Herdr layouts recolor the window in named palettes like Catppuccin, Dracula, Tokyo Night, or custom color schemes.*

| Project | Stars | What it does | Palette & Modes | Layout Scope | Bundled Mods |
|---|--:|---|---|---|---|
| [**MarcozVD/herdr-layout-catppuccin**](https://github.com/MarcozVD/herdr-layout-catppuccin) | 5 | Recolors Herdr in system-synced Catppuccin Mocha and Latte with #60b9fc accents, space-avatar icons, and a herdr-git-graph button. | Catppuccin (L+D system) | Full layout + 2 themes | spaces-icons, tabs-graph |
| [**kyle-avrett/herdr-square-dracula**](https://github.com/kyle-avrett/herdr-square-dracula) | 5 | Applies a gapless Dracula layout with Fira Code, a 140px sidebar, zero-padding square panes, lavender active borders, and keys.json bindings. | Dracula (mode: —) | Full (140px, gapless) | square-dracula-* mods |
| [**Mayloparra24/gentle-herdr**](https://github.com/Mayloparra24/gentle-herdr) | 4 | Syncs Gentle Shell themes into Herdr's 268px layout and bundles 6 gentle-* mods, file-tree icons, and a View/Edit gentle-editor tab. | Gentle Shell (L+D synced) | Default layout + theme sync | 6 gentle-* (theme, editor) |
| [**VanKurnia/herdr-van**](https://github.com/VanKurnia/herdr-van) | 1 | Styles Herdr in Tokyo Night (#1a1b26) over a faded paper grid, adding git space cards, agent-rename menus, and a Ctrl+B TUI prefix mod. | Tokyo Night (Dark) | Full layout + paper grid | Ctrl+B prefix, icons, rename |
| [**ritiksahni/herdr-kaapi**](https://github.com/ritiksahni/herdr-kaapi) | 1 | Provides a standalone filter-coffee kaapi.json theme and optional layout with #1C1612 terminals, #EADFCB cream text, and a brass focus ring. | Kaapi (Dark only) | Theme + optional layout | Built-in panels |
| [**dmazlum/herdr-rgb**](https://github.com/dmazlum/herdr-rgb) | 1 | Cycles focused pane borders through RGB hues while working, pairing system dark/light themes with tab-bar search and cmd-shift-g calm mode. | RGB (Light+Dark, system) | Full layout + 2 themes | RGB mods + keys.json (calm) |
| [**bladescepter/herdr-xiyuan**](https://github.com/bladescepter/herdr-xiyuan) | 1 | Extends Herdr's main layout with Flexoki/Omarchy/OS theme sync, 4 xiyuan-* mods, a 10-folder launch menu, and Git stage/commit/push actions. | Flexoki / Omarchy (L+D) | Main layout + theme-sync | 4 xiyuan-* (theme, changes) |
| [**HuangYujun-JunkyTalent/herdr-tui**](https://github.com/HuangYujun-JunkyTalent/herdr-tui) | 1 | Recreates the Herdr 0.9.5 TUI in #15191f Dracula with MesloLGS NF, numbered tabs, machines/spaces column, and a cmd-e git/editor sidebar. | Dracula #15191f (Dark) | Full TUI-style layout | tui-tabs/spaces/agents-list |
| [**drinktee/herdr-cyber-dos**](https://github.com/drinktee/herdr-cyber-dos) | 1 | Styles a square two-pane Solarized Dark Higher Contrast teal layout with a 32px top bar, machine-grouped spaces, and urgency-sorted agents. | Solarized Dark HC (Dark) | Square two-pane + topbar | mods/ (unnamed) |

**[All 35 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)

### Herdr app glass, islands and floating-card layouts

*29 projects. Herdr app layouts that draw sidebars, tabs, and panes as rounded floating cards, islands, or translucent glass.*

| Project | Stars | What it does | Surface & Blur | Theme & Accent | Bundled Mods |
|---|--:|---|---|---|---|
| [**CodeyPacker/herdr-mods**](https://github.com/CodeyPacker/herdr-mods) | 16 | Renders panels as rounded card islands in any theme and adds a Messenger-style Claude Code/Codex chat pane with branch, git-good, and jump. | Rounded card islands | Any selected theme | branch, git-good, hey-chat+ |
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 14 | Styles frosted cards with 10px gaps, space-grouped agents, and an Appearance dialog for 5 glass levels and 7 built-in or custom backgrounds. | Frosted glass, 5 levels | Neutral dark + level bars | Appearance, Spaces, Agents+ |
| [**Hon-Lu/herdr-huntaway**](https://github.com/Hon-Lu/herdr-huntaway) | 5 | Draws light/dark frosted cards on wallpaper with sliding indicators, terminal address copy, file browser, folder picker, and waiting-agent bell. | Frosted cards on wallpaper | Light/dark, tab & bell glow | huntaway-files, newspace+ |
| [**Calonca/herdr-orbit-look**](https://github.com/Calonca/herdr-orbit-look) | 3 | Places dark glass side-by-side panes over a space backdrop with per-space color/symbol outlines, 7 themes, and a CPU/RAM/disk/agent status bar. | Dark glass over space pic | Per-space outline, 7 themes | orbit, orbit-* mods |
| [**dtellz/dtellz-dark-islands**](https://github.com/dtellz/dtellz-dark-islands) | 2 | Frames 14px rounded cards 12px apart with desktop blur behind dark panels, solid Files/Changes, and 6 adapted panels in the dtellz-dark palette. | 14px cards + desktop blur | dtellz-dark vivid palette | 6 adapted panels (spaces+) |
| [**NA29/na29s-islands**](https://github.com/NA29/na29s-islands) | 2 | Separates macOS panels into islands with a 268px sidebar, per-layer opacity toggle, 15 dark themes, tmux keys, vim Go to, and Cmd+, Settings. | Islands, per-layer opacity | 15 dark themes + accent | Settings, Go to, activity |
| [**Yofukashiya/herdr-islands**](https://github.com/Yofukashiya/herdr-islands) | 2 | Floats panels as rounded cards 12px apart on an indigo grid with active-space accents, AI limits bar, hover agent previews, and xlsx viewer. | Rounded cards, 12px gaps | Per-space active accent | AI limits bar, Mods, xlsx |
| [**dragonguy888/herdr-holiday-layout**](https://github.com/dragonguy888/herdr-holiday-layout) | 2 | Layers 50% dark glass on a snowy sky with 8-color fairy lights that blink when an agent needs attention, a holiday countdown, and no outside IO. | 50% dark glass on snowy sky | 8-color twinkling lights | holiday-brand, lights+ |

**[All 29 projects →](catalog/02-herdr-app-layouts.md#herdr-app-glass-islands-and-floating-card-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-glass-islands-and-floating-card-layouts)

### Herdr app layouts that imitate operating systems and desktops

*19 projects. Layouts that restyle the Herdr app after operating systems and desktops such as macOS, NeXTSTEP, BeOS, Omarchy, and dwm.*

| Project | Stars | What it does | OS / Desktop | Signature Chrome | Key Panels |
|---|--:|---|---|---|---|
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 27 | Rebuilds Omarchy with flat wallpaper tiles, Claude/Codex/pi status spinners, 5-hour/7-day AI quotas, file trees, Git diffs, and commit graphs. | Omarchy | Flat tiles over wallpaper | Agents, AI quota, Git graph |
| [**hawkeyedesi/herdr-macintosh**](https://github.com/hawkeyedesi/herdr-macintosh) | 4 | Styles Herdr as Classic Mac with 3 layouts, 3 themes, striped title bars, beveled controls, Departure Mono pixel font, and an icon strip. | Classic Mac (3 editions) | Striped title bars, bevels | Spaces, icon strip, About |
| [**attractify-logan/herdr-snowleopard**](https://github.com/attractify-logan/herdr-snowleopard) | 2 | Restyles Herdr as Mac OS X 10.6 with a 22px menu bar, Claude/Codex gauges, tear-off Aqua windows, a glass Dock, Finder source list, and Notes. | Mac OS X 10.6 Snow Leopard | 22px menu, Aqua, glass Dock | Source list, usage, Notes |
| [**kppv/herdr-mac-native**](https://github.com/kppv/herdr-mac-native) | 2 | Provides 3 macOS layouts (Native, Dark, Glass) via 5 shared mods, using capsule tabs, rounded SF Mono terminal cards, and #0a84ff accents. | Modern macOS (3 layouts) | No titlebar, capsule tabs | Spaces, capsule, side panel |
| [**pawann-2000/herdr-dwm**](https://github.com/pawann-2000/herdr-dwm) | 1 | Tiles Herdr like dwm with 8 mods, an 18px tag bar, master-and-stack panes, neo-tree, sessions/agents, file preview, and a reader browser. | dwm (tiling window manager) | 18px tag bar, 1px borders | Neo-tree, agents, preview |
| [**cunderw/herdr-nextstep**](https://github.com/cunderw/herdr-nextstep) | 1 | Recreates NeXTSTEP 3 with 1px #aaaaaa bevels, Helvetica, SVG icons, a vertical Cmd-key menu, miniwindows, and a 64px Dock with agent lights. | NeXTSTEP 3 | 1px bevels, black/gray bars | Menu, 64px Dock, miniwindows |
| [**chsanch/herdr-beos**](https://github.com/chsanch/herdr-beos) | 1 | Skins Herdr as BeOS R5 via 4 mods, yellow-tabbed Stack & Tile panes, a right Deskbar, Tracker, Ctrl+Tab Twitcher, and BeOS alert dialogs. | BeOS R5 | Yellow tabs on #336698 | Deskbar, Tracker, Twitcher |

**[All 19 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-imitate-operating-systems-and-desktops)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-that-imitate-operating-systems-and-desktops)

### Herdr app layouts that imitate apps, websites and hardware devices

*18 projects. Custom layouts restyle Herdr after desktop apps, web portals, paper stationery, and hardware devices.*

| Project | Stars | What it does | Imitates | Key Controls | Bundled Mods |
|---|--:|---|---|---|---|
| [**iampedii/looseleaf**](https://github.com/iampedii/looseleaf) | 3 | Renders terminals and Files/Changes on torn sheets over a light warm-cream desk and ruled parchment sidebar with Looseleaf SVGs and Kevin Sans. | Looseleaf hand-drawn UI | Inked slips, tabs, Cmd-P | — |
| [**evanhickman/herdr-layouts**](https://github.com/evanhickman/herdr-layouts) | 2 | Styles tabs as Gruvbox TR-808 step keys and agent states on LEDs, adding git/PR/machine polling and a playable six-sound AVAudioEngine drum kit. | Roland TR-808 drum machine | 16-step drum, tempo scroll | 3 (hr808, -spaces, -agents) |
| [**yurseria/herdr-slack**](https://github.com/yurseria/herdr-slack) | 2 | Maps repos to sections, worktrees to channels, and Claude Code/Codex sessions to light/dark threaded chats with tool-run counts and Korean UI. | Slack desktop app | Channel tabs, chat, composer | 4 (slack*, chat-preview) |
| [**pdrgrl/herdr-perplexity**](https://github.com/pdrgrl/herdr-perplexity) | 1 | Organizes Antigravity, Codex, Copilot, and Claude workspaces into Answer, Sources, Canvas, Files, and Changes views with citations and hc send. | Perplexity.ai | Ctrl/Cmd+K, follow-up dock | 3 (new-menu, canvas, files) |
| [**iosif2/herdr-winbox**](https://github.com/iosif2/herdr-winbox) | 1 | Frames panes as dark-slate WinBox windows with hover split/zoom/close controls beside a machine-grouped space tree and Working/Idle agent list. | MikroTik WinBox 4 | Space tree, chip, Cmd-E | 5 winbox-* mods |
| [**JeromeSolis/herdr-daw**](https://github.com/JeromeSolis/herdr-daw) | 1 | Converts spaces into Live Sets, tabs into tracks, and agent/terminal panes into MIDI/audio clips for Claude Code and OpenCode with task scenes. | Ableton Live Session View | Transport, scenes, 30m meter | 1 (daw) |

**[All 18 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-imitate-apps-websites-and-hardware-devices)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-that-imitate-apps-websites-and-hardware-devices)

### Herdr app sci-fi, space, anime and tactical HUD layouts

*28 projects. Layouts and mods restyle Herdr into sci-fi consoles, space scenes, anime workspaces, and tactical command HUDs.*

| Project | Stars | What it does | Theme | HUD Telemetry | Layout |
|---|--:|---|---|---|---|
| [**CarlosHPlata/herdr-termlink**](https://github.com/CarlosHPlata/herdr-termlink) | 14 | Restyles Herdr as a NASA-punk mission console with 5 mods, pixel-sprite agents, a 3-state rail, and a keyboard Files/Changes panel. | Retro NASA-punk | Telemetry bar, agent counts | 3-state rail, Files/Changes |
| [**Dylan0203/herdr-layout-eva**](https://github.com/Dylan0203/herdr-layout-eva) | 7 | Styles Herdr as an EVA 90s HUD with 11 mods, cut-corner plates, 7-seg host Mac readouts, and Claude Code SYNC RATE metrics. | EVA 90s command HUD | 7-seg Mac stats, SYNC RATE | Topo backdrop, kanji alerts |
| [**tiago-peixoto/grand-fleet-herdr**](https://github.com/tiago-peixoto/grand-fleet-herdr) | 5 | Skins Herdr as a One Piece pirate fleet with animated ships per Space, Straw Hat agent state poses, and optional Firstmate captain marks. | One Piece pirate fleet | Ship & crew state poses | Native nav, ordinary panes |
| [**Jiqize/herdr-maid-adv**](https://github.com/Jiqize/herdr-maid-adv) | 4 | Turns Herdr into a 9-character anime maid café visual novel with a dialogue queue, affection tracking, 360px stage, and hc send/keys replies. | Anime maid café ADV | Dialog queue, duty bar, log | No sidebar, 178px ADV box |
| [**ball42/scruffyherdr**](https://github.com/ball42/scruffyherdr) | 3 | Themes Herdr in 18 day/night Star Wars scenes with a Claude grid, color-blind-safe status, and a hook-driven urgency rail for prompt replies. | Star Wars (18 scenes) | Context %, prompt capture | Urgency rail, Claude grid |
| [**migzepeda/herdr-shelter-v2**](https://github.com/migzepeda/herdr-shelter-v2) | 2 | Styles Herdr as a SHELTER-OS phosphor console with 6 view tiles, spinning gears, Green/Sage/Amber palettes, and 4 matching external app themes. | SHELTER-OS phosphor | Status bar, spinning gears | 6 tiles, 3 dark palettes |
| [**tonbistudio/berserk-1998**](https://github.com/tonbistudio/berserk-1998) | 1 | Turns Herdr into a Berserk 90s anime war camp with painted portraits, Claude/Codex/Gemini weapon icons, Space shields, and a Missions panel. | Berserk 1997-98 anime | Battle tally, weapon icons | Painted BG, Missions panel |
| [**jhin1m/herdr-command-center**](https://github.com/jhin1m/herdr-command-center) | 1 | Adds a 4-edge dockable Gundam mecha HUD showing callsigns, model/context gauges, spinning radar alerts, and 5s local polling via hc read. | Gundam mecha HUD | Callsign, context %, radar | 4 dock edges, 1-click color |

**[All 28 projects →](catalog/02-herdr-app-layouts.md#herdr-app-sci-fi-space-anime-and-tactical-hud-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-sci-fi-space-anime-and-tactical-hud-layouts)

### Herdr app cyberpunk, Matrix and neon layouts

*21 projects. Cyberpunk, Matrix, neon-noir, and synthwave layouts style Herdr with neon palettes, animated effects, and mods.*

| Project | Stars | What it does | Neon Palette | Animated Effects | Bundled Mods |
|---|--:|---|---|---|---|
| [**TwoD97/neon-borough**](https://github.com/TwoD97/neon-borough) | 3 | Frames Herdr in a cyberpunk rooftop workshop with a robot crew showing agent states and 17 mods including pr-hub PR scheduling and secrets. | Cyan & violet on gunmetal | Animated robot crew activity | 17 mods (incl. pr-hub) |
| [**BenGlasser/herdr-nightdrive**](https://github.com/BenGlasser/herdr-nightdrive) | 2 | Styles Herdr with synthwave pixel titles, pulsing dash-lamp agent icons, and a Dash cluster for 5h/7d Claude Code usage, cost, and cache. | Magenta #ff2bd6 / #00f0ff | Pulsing/flashing dash lamps | Files, Changes, Dash, PRs |
| [**jpisgeek/nightwire**](https://github.com/jpisgeek/nightwire) | 2 | Applies Rex Static Noir ANSI colors over smoky translucent panels with a clickable machine-space-session fleet strip and optional Exchange. | Cyan focus, hot-pink accents | Spinning/pulsing indicators | Fleet, sidebar & Exchange |
| [**7Mrlan/herdr-theme**](https://github.com/7Mrlan/herdr-theme) | 1 | Themes Herdr in obsidian dark and emerald with a Magpie gateway panel for traffic, spend, and quotas, 4 mods, and Claude Code statusline.js. | Emerald #34d399 / #10b981 | Agent heartbeat animations | 4 mods + statusline.js |
| [**gara501/herdrmatrix**](https://github.com/gara501/herdrmatrix) | 1 | Installs the Matrix phosphor-rain layout on Linux and macOS with rain wallpaper, sidebar digital rain, and position-based tab avatar mods. | Green-phosphor neon | Sidebar digital rain | Tab avatars (+mods) |
| [**liveinknewgithub/herdr-cyberpunk-theme**](https://github.com/liveinknewgithub/herdr-cyberpunk-theme) | 0 | Redraws Herdr as a Cyberpunk 2077 Night City UI with slanted tabs, 2 px frames, a synthwave grid, 8 nc-* mods, 2 sounds, and a TUI plugin. | #FCEE0A, pink, cyan, #FF003C | Blinking cursor, NEEDS YOU | 8 nc-* mods, 2 sounds, TUI |
| [**Pr1mefact0r/herdr-ghost-grid**](https://github.com/Pr1mefact0r/herdr-ghost-grid) | 0 | Renders Herdr in jade-mint with Hack font and falling hex, animating top-strip daemons for agent states, speech bubbles, and hc send visits. | Ghostly jade-mint | Falling hex, walking daemons | Daemon grid strip (+mods) |

**[All 21 projects →](catalog/02-herdr-app-layouts.md#herdr-app-cyberpunk-matrix-and-neon-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-cyberpunk-matrix-and-neon-layouts)

### Herdr app pixel-art RPG, retro game and franchise layouts

*44 projects. Restyle Herdr as pixel-art RPGs, retro games, or franchise worlds with agents rendered as heroes and party cards.*

| Project | Stars | What it does | Game / Style | Agent Mapping | Mechanics |
|---|--:|---|---|---|---|
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 48 | Renders eight RPG job sprites with HP/SP context-quota bars, fantasy machine buildings, and git counts for Claude Code, Codex, and OpenCode. | Dusk pixel RPG map | 8 RPG jobs + HP/SP bars | Inbox click & right-click |
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 41 | Maps coding agents to hero classes in an isometric fantasy village with activity-hook animations, subagent wisps, and day-night lighting. | High-fantasy isometric MMO | Program -> hero class/race | Immersive map swap & pan |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 14 | Turns agents into Fellowship pixel sprites across seven realms, shifting Shire light to Mordor dark themes with context bars and alert sounds. | LotR (Shire / Mordor) | 7 Fellowship + 7 realms | Light/dark swap + alerts |
| [**FunnyQ/herdr-layout-p5**](https://github.com/FunnyQ/herdr-layout-p5) | 7 | Restyles Herdr after Persona 5 across ten p5-* mods with slanted headers, cache-HP and context-SP party cards, dialogs, and a command palette. | Persona 5 red-striped UI | Party cards (HP/SP bars) | cmd-p, cmd-shift-p, dialog |
| [**raymondddenny/herdr-setup**](https://github.com/raymondddenny/herdr-setup) | 7 | Animates chibis across Cozy/Christmas packs and five scenes, adding image/PDF preview, iOS/Android simulator panes, and a Claude usage meter. | Cozy pixel chibi (2 packs) | Space -> chibi class scene | Pack switch + sim/PDF panes |
| [**murtuzaalisurti/herdr-pixel-layout**](https://github.com/murtuzaalisurti/herdr-pixel-layout) | 4 | Frames Herdr as a retro VGA/DOS window via six pixel-* mods with bitmap headings, square 2px frames, and 32x32 SVG agent-state cards. | Retro VGA/DOS pixel window | Card + 32x32 SVG scene | Orange focus + ctrl-shift-l |
| [**cubha/herdr-pixel-quest**](https://github.com/cubha/herdr-pixel-quest) | 3 | Styles Herdr as a Korean-labeled dungeon RPG inventory with gold frames, 48 tiered portraits, 24px animated status icons, and 8-bit alert SFX. | Pixel dungeon RPG inventory | 48 portraits + 6 frames | Picker, rename & 8-bit SFX |
| [**darkness184/pixel-mine**](https://github.com/darkness184/pixel-mine) | 2 | Toggles a 395px Sakura sidebar between RPG cards and a 2.5D world with eight chibis, a character-creator skill, Pomodoro, and Codex quota. | Sakura Night 2.5D chibi | 8 RPG chibis + custom | Cards/World toggle, jump |
| [**jzetterman/herdr-pixelherd**](https://github.com/jzetterman/herdr-pixelherd) | 1 | Groups machine agents in a 268px IBM VGA bitmap sidebar using light, dark, or Omarchy themes with bobbing duck, frog, cat, or penguin cards. | DOS VGA animal sidebar | Duck, frog, cat, penguin | Connect btn + theme sync |
| [**rbkuhn/herdr-inferno**](https://github.com/rbkuhn/herdr-inferno) | 1 | Dresses Herdr as a torchlit gothic dungeon via seven inferno-* mods with Life/Mana orbs, attacking heroes, scrying peeks, and inline replies. | Gothic action-RPG dungeon | Hero cards + Life/Mana orbs | Focus, hover peek & reply |

**[All 44 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)

### Herdr app pixel-art offices, buildings and coworker scenes

*27 projects. Herdr layouts and mods depict coding agents as coworkers, pets, or workers in pixel-art offices, buildings, and towns.*

| Project | Stars | What it does | Scene | Avatars | Animations |
|---|--:|---|---|---|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 84 | Maps spaces to night-office floors and machines to metro lines, seating Claude Code, Codex, OpenCode, and Antigravity as draggable pets. | Night office + metro lines | Pixel pets at MacBook desks | Typing, break, shipped |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 22 | Adds a ctrl-shift-i office strip above terminals that jumps to sessions on click, with chibi staff, animal interns, video calls, and a cat. | Top strip above terminals | Chibis, animal interns, cat | Cooler chat, nap, confetti |
| [**michaellandi/herdr-office-layout**](https://github.com/michaellandi/herdr-office-layout) | 9 | Draws agents and hc run helpers as blob people in a QuickJS/GPUI open-plan office, with lounge breaks and clickable Y/N approval cards. | Open-plan floor above tabs | Blob people + hc helpers | Typing, lounge, raise hand |
| [**funny-it-worked-last-time-gsv/herdr-sit-and-watch**](https://github.com/funny-it-worked-last-time-gsv/herdr-sit-and-watch) | 6 | Adds a sidebar with robot desk workers, judging or sleeping pets, and a red-armchair dev escalating from focus to ovations and confetti. | Sidebar with red armchair | Robots, pets, armchair dev | Armchair hype, confetti |
| [**Skaanning/officetime**](https://github.com/Skaanning/officetime) | 4 | Fills the window with a top-down multi-room office, seven team desk layouts, box departures, HELP!! alerts, confetti, and Waffles the dog. | Full top-down office floor | Coworkers + Waffles the dog | Typing, HELP!!, room wander |
| [**s3kzk/herdr-rooms**](https://github.com/s3kzk/herdr-rooms) | 3 | Draws spaces as rooms in 9 buildings and 4 towns with sidebar/top-bar modes, 14 agent sprites, click-to-jump, and right-click space creation. | 9 buildings + 4 towns | 14 costumed agent sprites | Hard hat, !, nightcap |
| [**trongkhoidev/uc-workspace**](https://github.com/trongkhoidev/uc-workspace) | 3 | Maps repos to ladder-linked floors (FAST, FE, ATS, BE) under a top HALL, animating construction workers scaled by session token count. | Multi-floor hall + ladders | Token-scaled workers | Ladder climb, walk, dozing |
| [**zuccs/herdr-office-layout**](https://github.com/zuccs/herdr-office-layout) | 2 | Groups spaces onto colored desk rugs with clickable workers, agent-colored shirts, NEEDS YOU and DVD states, a cat, and day-night lighting. | Office floor + space rugs | Custom workers, shirts, cat | Typing, jump !, zZz, DVD |

**[All 27 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-offices-buildings-and-coworker-scenes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-pixel-art-offices-buildings-and-coworker-scenes)

### Herdr app animated pets, creatures and farm scenes

*38 projects. Layouts and mods that render Herdr agents or panels as animated pets, Pokémon, RPG heroes, plants, koi, or sheep.*

| Project | Stars | What it does | Creature / Pet | Status Reactions | Placement |
|---|--:|---|---|---|---|
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Renders agents in a standalone bottom strip as the first 151 pixel-art Pokémon with click-to-jump and an alt-shift-p sprite picker. | First 151 Pokémon | Walk, nap, ! blocked, ✓ | Bottom strip (112px) |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 14 | Maps agents in a standalone mod to 974 Pokémon and 104 forms with Mega Evolution, item/box menus, and drag-to-battle wild encounters. | 974 Pokémon, 104 forms | Walk, nap, ! blocked, Mega | Ground strip + sidebar |
| [**mukiwu/herdr-crew-rpg**](https://github.com/mukiwu/herdr-crew-rpg) | 10 | Turns Claude Code and Codex crew=1 terminals into RPG heroes in a standalone mod fighting five bosses with HP/MP quotas and send/stop. | RPG heroes & 5 bosses | Boss fight, campfire, HP/MP | Sidebar + battlefield tab |
| [**denonmaryland/project-pals**](https://github.com/denonmaryland/project-pals) | 9 | Pairs Herdr spaces with pocket-pet pals in a Linux full layout with topic tabs, git worktrees, systemd/CLI, and multi-harness pal handoffs. | Pocket pets (project pals) | Arrived/work/done/held pose | Space/tab crew + overlay |
| [**jparkerweb/herdr-layout--code-garden**](https://github.com/jparkerweb/herdr-layout--code-garden) | 6 | Installs a full layout, mods, and themes turning agents into 16 growing pixel houseplants with watering-can jumps and 70 clickable sky scenes. | 16 potted pixel houseplants | Grow, droop, bloom, doze | Header, sidebar, status bar |
| [**anthonymq/pokemon-herdr**](https://github.com/anthonymq/pokemon-herdr) | 5 | Restyles Herdr as a full Kanto Pokédex layout with project mascots, LCD cards, and 6-Pokémon party XP from turns, commits, and merges. | 151 Kanto Pokémon & party | Bob, pulse, sparkle, sleep | Pokédex panel, drawer, bar |
| [**kwansing14/herdr-koi-pond**](https://github.com/kwansing14/herdr-koi-pond) | 5 | Places a standalone 124px pixel-art koi pond below the agents list where three koi swim, scatter on click, and shift lighting by system clock. | 3 pixel-art koi fish | — | 124px under agents list |
| [**giuliocapecchi/herdr-pets**](https://github.com/giuliocapecchi/herdr-pets) | 4 | Hatches each agent on first prompt into 18 pixel-art species via a full Pets layout and mods with 5 rarities, 1/50 shinies, and stat cards. | 18 species, 1/50 shiny | Hatch, hop, !, cheer, sleep | Sidebar agents + top row |
| [**adamentwistle/herdr-woolhill**](https://github.com/adamentwistle/herdr-woolhill) | 2 | Draws agents as sheep and stalking wolves in a standalone hillside mod with wool upgrades, time-of-day lighting, and a ctrl-shift-h overlay. | Sheep flock + wolf | Graze, rest, hop+wool, wolf | 144px bottom strip + overlay |

**[All 38 projects →](catalog/02-herdr-app-layouts.md#herdr-app-animated-pets-creatures-and-farm-scenes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-animated-pets-creatures-and-farm-scenes)

### Herdr app airport, sports and ship scene layouts

*15 projects. Scene layouts map Herdr agents onto airport boards, ATC towers, football and tennis stadiums, and a medieval galley.*

| Project | Stars | What it does | Agent Mapping | Live State Cues | Interactions |
|---|--:|---|---|---|---|
| [**adamentwistle/herdr-departures**](https://github.com/adamentwistle/herdr-departures) | 4 | Renders a top-window airport split-flap board over terminals, flipping yellow-on-black flight rows and promoting blocked agents as DELAYED. | Flight row per coding agent | Drum-flip; DELAYED to top | Press row to jump to agent |
| [**lcalmsky/herdr-control-tower**](https://github.com/lcalmsky/herdr-control-tower) | 2 | Maps Claude Code, Codex, and Gemini as side-view aircraft sliding across four night ATC runways via tower, tower-rail, and pulse mods. | Aircraft across 4 runways | Slides planes; status dot | Pulse switches tmux/Orca |
| [**AnshulKanwar/herdr-atc**](https://github.com/AnshulKanwar/herdr-atc) | 2 | Plots agents as callsigns on a concentric ATC radar with no external scripts or network, flying outer rings and pulsing blocked ones red. | Callsigns (AG1, AG12…) | Outer fly, red pulse, center | LAYOUT button, cmd-shift-l |
| [**ondrapopik/herdr-galley-layout**](https://github.com/ondrapopik/herdr-galley-layout) | 1 | Draws coding agents as pixel-art rowers chained to space-grouped medieval galley benches with hull labels and time-of-day sky lighting. | Rowers; spaces as hull runs | Rowing, broken oar, idle | Click rower; hover note |
| [**OrenTheRed/herdr-themes**](https://github.com/OrenTheRed/herdr-themes) | 1 | Turns Claude Code and Codex into football players across five club packs with classic themes, stadium pitch layouts, and an SVG team generator. | Players; tool shirt sponsor | Dribbles, VAR, GOOOL!, idle | Click player/tab; Cmd+[/] |
| [**AniketShahane/herdr-open**](https://github.com/AniketShahane/herdr-open) | 0 | Frames Herdr spaces as order-of-play tennis courts under a top net with one-click grass, clay, or hard surfaces and You-vs-Net umpire scoring. | Agents on court (by space) | Scoreboard & umpire vs Net | One-click surface switch |

**[All 15 projects →](catalog/02-herdr-app-layouts.md#herdr-app-airport-sports-and-ship-scene-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-airport-sports-and-ship-scene-layouts)

### Herdr app color themes and theme generators

*29 projects. Color themes, layout palettes, and system-synced or interactive theme editors and generators for the Herdr app.*

| Project | Stars | What it does | Type | Palettes / Source | Install Format |
|---|--:|---|---|---|---|
| [**Codesmith28/gruvbox-herdr-app**](https://github.com/Codesmith28/gruvbox-herdr-app) | 6 | Adds 6 Gruvbox light and dark themes (hard, medium, soft), a Ctrl+Alt+G floating palette mod, and monochrome AI program icons. | Theme Pack + Controller Mod | 6 (gruvbox_v2.nvim) | JSON, mods/, keys.json |
| [**alvaroroco/herdr-omarchy-theme**](https://github.com/alvaroroco/herdr-omarchy-theme) | 2 | Generates omarchy.json offline from the active Omarchy 4+ palette on theme changes, recolors open windows, and adds a 242x28 px status pill. | Dynamic Generator Mod | 1 dynamic (Omarchy 4+) | mods/ + writes omarchy.json |
| [**dtellz/dtellz-dark**](https://github.com/dtellz/dtellz-dark) | 2 | Applies a near-black dark theme with white text, #131619 sidebar, and vivid ANSI colors, bundling a no-JS dtellz-for-herdr layout and SVG. | Static Theme + Layout | 1 (custom near-black) | themes + layouts (JSON/SVG) |
| [**pedroparra/herdr-monokai**](https://github.com/pedroparra/herdr-monokai) | 1 | Ships dark Monokai and Monokai Dimmed JSON themes plus a static layout that colors agent states yellow/pink/cyan with an orange focus ring. | Static Theme Pack + Layout | 2 (classic Monokai) | themes + layouts (JSON/SVG) |
| [**agentic-tool-labs/herdr-theme-studio**](https://github.com/agentic-tool-labs/herdr-theme-studio) | 1 | Bundles 18 themes and imports iTerm2/Ghostty/kitty/Alacritty palettes to edit 16 terminal colors, fonts, cards, glass, and wallpaper blur. | Theme Editor & Gallery Mod | 18 + terminal imports | mods/ + install.sh + JSON |
| [**suree33/herdr-app**](https://github.com/suree33/herdr-app) | 1 | Provides 4 Catppuccin flavors (Latte light plus Frappé, Macchiato, Mocha dark) from herdr-app.tera for system appearance switching. | Static Theme Pack | 4 Catppuccin (.tera) | themes/ JSON + .tera |
| [**s3rgiosan/herdr-app-theme-catppuccin-mocha**](https://github.com/s3rgiosan/herdr-app-theme-catppuccin-mocha) | 1 | Applies Catppuccin Mocha with Ghostty terminal colors, Mauve accents, and Surface 2 selection via one dark-mode JSON without altering layouts. | Static Theme | 1 (Catppuccin Mocha) | themes/catppuccin-mocha.json |
| [**sodam-ai/SoDam-Herdr-Settings-Custom**](https://github.com/sodam-ai/SoDam-Herdr-Settings-Custom) | 1 | Inspects settings, keys.json, and themes in a Korean Windows WIP mod to preview and create accent themes without overwriting configs. | Creator & Inspector Mod | Custom accent theme creator | herdr-mod/ + theme files |

**[All 29 projects →](catalog/02-herdr-app-layouts.md#herdr-app-color-themes-and-theme-generators)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-color-themes-and-theme-generators)

### Herdr app file-icon themes for the Files panel

*5 projects. Herdr app mods that replace the Files panel with VS Code Material and Symbols file and folder icon themes.*

| Project | Stars | What it does | Icon Set | Icons & Folders | Light / Dark |
|---|--:|---|---|---|---|
| [**amster93/herdr-file-icons**](https://github.com/amster93/herdr-file-icons) | 3 | Swaps the Files panel for 1,184 Material icons and open-folder states, keeping pane tracking, git marks, live refresh, and read-only preview. | VS Code Material Icon Theme | 1,184; named & open folders | Dark + light theme variants |
| [**s16777216/herdr-pierre-tree-files**](https://github.com/s16777216/herdr-pierre-tree-files) | 2 | Bundles 3 mods replacing Files (plus optional editor and tabs) with a Pierre-style tree, Material icons, compact paths, and Ctrl/Cmd+F search. | VS Code Material Icon Theme | Files, ext., named folders | Adapts to light & dark |
| [**jmoren2/herdr-files-icons**](https://github.com/jmoren2/herdr-files-icons) | 1 | Replaces the Herdr Files panel with VS Code Material file and open/closed folder icons in dark and light variants. | Material Icon Theme | Exact name, ext, open folders | Dark & Light |

**[All 5 projects →](catalog/02-herdr-app-layouts.md#herdr-app-file-icon-themes-for-the-files-panel)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-file-icon-themes-for-the-files-panel)

---

## 3. Herdr app mods and panels

*1244 projects in 61 subcategories. Mods that add sidebars, panels, boards and tools to the Herdr desktop app.* Full list: [catalog/03-herdr-app-mods.md](catalog/03-herdr-app-mods.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=3).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,516 | Audits URL installs before writing and two-way syncs skills, agents, MCP configs, plugins, and hooks in a Herdr panel or full layout. |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,464 | Searches, edits, and one-click installs skills.sh skills across 25 local and SSH agents from a Herdr toggle and side panel. |
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,196 | Dispatches parallel tasks from per-space coordinator chats in a web control UI with task cards, a Tasks pane, and blocking decision cards. |
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,084 | Maps PLAN.md tasks and Git worktrees on a read-only dot-grid canvas beside Herdr terminals with agent cards, recent files, and live statuses. |
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 196 | Sorts agents across machines into Inbox, Working, and Settled shelves with shared status marks, Snooze, search, and cmd-p Go-to. |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 143 | Prioritizes questions, permission asks, tasks, and bugs via /inbox with recommended quick actions for Claude Code, Codex, and omp. |
| [**fatwang2/Pulse · herdr**](https://github.com/fatwang2/Pulse/tree/main/herdr) | 127 | Tracks Yahoo stocks and Binance crypto with intraday sparklines, open/high/low views, ticker add/remove controls, and refresh/pause hotkeys. |
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 89 | Tracks local tokens, cached counts, streaks, and model rankings for Pi, Codex, Claude Code, OpenCode, and Antigravity across Herdr machines. |
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 84 | Bundles 15 mods and layout with Git graph, side-by-side diffs, file editor, terminal Cmd-click links, search, usage forecasts, and Spotify. |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 69 | Flags waiting Claude Code, Codex, and Herdr agents alongside tickets, PRs, CI, and deploys across an app layout, TUI plugin, and 5 mods. |
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 56 | Draws colored branch lanes, a HEAD ring, and a WIP row with revert/reset menus, remote/branch toggles, and Manygit multi-repo switching. |
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 44 | Groups spaces into colored, collapsible folders above unfiled spaces via drag-and-drop, path globs, or vm-* rules with Option+Up/Down. |
| [**AkaraChen/2code**](https://github.com/AkaraChen/2code) | 43 | Nests worktrees under projects in the 2code light/dark layout with setup/teardown scripts, +/× buttons, file editor, and diff range comments. |
| [**wobsoriano/herdr-sim**](https://github.com/wobsoriano/herdr-sim) | 43 | Streams ~30 fps iOS simulators and Android emulators in Herdr tabs or split panes with click, drag, keyboard, Home/Lock, and rotation controls. |
| [**iampedii/herdr-redline**](https://github.com/iampedii/herdr-redline) | 40 | Checks out GitHub PRs and GitLab MRs into worktrees beside an agent pane with pipeline dots, inline comments, PR/MR threads, and AI findings. |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 38 | Captures blocked Claude Code and Codex questions into a cmd-shift-a panel with option clicks, Other answers, Open terminal, and a +N badge. |
| [**atuinsh/herdr-atuin-threads**](https://github.com/atuinsh/herdr-atuin-threads) | 38 | Lists Atuin-captured agent threads by repo or all spaces, syncing missing transcripts to resume in a new tab or fork on Shift-click. |
| [**ChmaraX/herdr-chat**](https://github.com/ChmaraX/herdr-chat) | 37 | Streams Pi, Claude, Codex, and Antigravity sessions into chat with zoomable Mermaid diagrams, diff/exit-code cards, and key-driven approvals. |
| [**SaifHarding/herdr-cloudflare**](https://github.com/SaifHarding/herdr-cloudflare) | 36 | Monitors Cloudflare Pages and Workers via wrangler configs and Pages repos, showing header status dots, a deploys popup, and failure alerts. |
| [**MomoChenisMe/speclink**](https://github.com/MomoChenisMe/speclink) | 32 | Adds Rust Speclink mods to track MD/YAML specs, discussions, and review stamps, launch agents in worktrees, and run 1-click verify or archive. |

### Herdr app developer workbench suites with Git, PR and file panels

*38 projects. Multi-mod Herdr workbench suites combining Git diffs, pull requests, file panels, worktrees, CI, and issue boards.*

| Project | Stars | What it does | Mods | Git & PR | Layout |
|---|--:|---|---|---|---|
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 84 | Bundles 15 mods and layout with Git graph, side-by-side diffs, file editor, terminal Cmd-click links, search, usage forecasts, and Spotify. | 15 modular mods | Git graph, refs, word diffs | Yes (herdr-powertools) |
| [**cybertron288/herdr-mods**](https://github.com/cybertron288/herdr-mods) | 22 | Adds 7 mods and 2 Claude plugins for a Git-status file tree tracking Claude file access, GitHub Actions, session bar, Slack, and YouTube Music. | 7 mods + 2 Claude plugins | Git tree status, diff chips | No (uses herdr-nightfall) |
| [**dougcunha/herdr-mods**](https://github.com/dougcunha/herdr-mods) | 12 | Bundles 19 mod, dock-app, and theme folders with Git client/dash, GitHub Actions, issues, kanban, and image viewer for Claude, AmpCode, Cursor. | 19 app folders | git-client, git-dash, clone | Yes (dock-app, themes) |
| [**saefty/herdr-corgi**](https://github.com/saefty/herdr-corgi) | 9 | Installs Herdr mods and layout with GitHub/GitLab PR review, risk & blast-radius maps, Cmd+Shift+P Go-to, waiting-agent chat, and dictation. | — | GH/GL PR review, risk, diff | Yes (herdr-layout) |
| [**allen-hsu/herdr-ranch**](https://github.com/allen-hsu/herdr-ranch) | 9 | Bundles 20 mods and focus layout on macOS with PR/Git-graph panels, nested worktrees, Kanban, Cmd+K bar, and Claude/Codex account switching. | 20 mods | PR & Git-graph panels | Yes (focus layout) |
| [**s3rgiosan/argus**](https://github.com/s3rgiosan/argus) | 9 | Adds 10 mods and the Argus layout with GitHub/GitLab PR reviews/merges, issue-to-worktree panels, a tsk board, and multi-agent job templates. | 10 mods | GH/GL PR review & merge | Yes (Argus layout) |
| [**VladTemp27/herdr-mods**](https://github.com/VladTemp27/herdr-mods) | 7 | Ships 7 mods adding GitHub issues, Projects, and PR diffs/merges, worktree creation with Claude prompts, live ports, hibernation, and usage. | 7 mods (6 folders) | GH PR viewer, checks, merge | No (uses herdr-orca) |
| [**kirinchen/herdr-essentials**](https://github.com/kirinchen/herdr-essentials) | 7 | Bundles the VS Code-style k-main layout (9 mods) and 5 standalone packs with persistent tabs, file panes, UI picking, and multi-agent chat. | 9 k-main + 5 standalone | Changes toggle in status bar | Yes (k-main) |
| [**PostHog/herdr**](https://github.com/PostHog/herdr) | 5 | Collects 14 PostHog pieces and layouts synced via install.sh for a PR sidebar, Trunk merge queue, review ranking, and inbox worktree launches. | 14 piece folders | PR sidebar, merge queue | Yes (Pull-Requests, etc.) |

**[All 38 projects →](catalog/03-herdr-app-mods.md#herdr-app-developer-workbench-suites-with-git-pr-and-file-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-developer-workbench-suites-with-git-pr-and-file-panels)

### Herdr app agent inbox, session, quota and workspace suites

*29 projects. Herdr mod suites bundle agent attention inboxes, session recovery, quota tracking, and workspace or sidebar layouts.*

| Project | Stars | What it does | Inbox & Attention | Quota & Usage | Session & Sidebar |
|---|--:|---|---|---|---|
| [**Danipulok/herdr-mods**](https://github.com/Danipulok/herdr-mods) | 23 | Organizes spaces into colored rule folders, sorts Claude Code agents by attention, and filters finish toasts via 3 mods and the my-t3 layout. | Attention sort, toast filter | — | Rule folders, worktrees |
| [**iml885203/herdr-mods**](https://github.com/iml885203/herdr-mods) | 2 | Adds 7 mods and an Orbit link for Kubernetes pods, Claude Code and Codex session search, cross-repo diffs, tab renames, and attention jumps. | attn-next (cmd-shift-j) | — | History, changes, tab-name |
| [**jchen0824/herdr-mods**](https://github.com/jchen0824/herdr-mods) | 2 | Provides 7 standalone mods for an OpenLens Kubernetes panel, artifact inbox, 4-CLI session search and revival, and a 6-provider usage strip. | Artifacts inbox & comments | 6-provider limits & spend | Search, revive, worktrees |
| [**adhikasp/herdr-app-mods**](https://github.com/adhikasp/herdr-app-mods) | 1 | Groups agents by status in a pinned popup and adds an attention-ranked fuzzy command bar, agent-titled tabs, and an idle reaper across 5 mods. | Groups popup, attention bar | — | Idle reaper, tab titles |
| [**PsyChaos/herdr-mods**](https://github.com/PsyChaos/herdr-mods) | 1 | Combines 4 mods and a team CLI to add an 8-tab Deck console for host stats, swarm tasks, PR/CI, usage limits, browser panes, and file attach. | Swarm, team, PR & CI alerts | Deck 5h & weekly limits | Swarm, palette-plus, attach |
| [**scarrillo/herdr-mods**](https://github.com/scarrillo/herdr-mods) | 1 | Extends the main-icons layout via 4 packages with a Lucide/Simple/Material icon picker, scratch-shell and lazygit popups, and a Finder opener. | — | — | Icon sidebar, shell/lazygit |
| [**oleg-koval/herdr-mods**](https://github.com/oleg-koval/herdr-mods) | 1 | Installs 7 mod packs for Fielddesk agent and PR queues, session trees, handoff notes, Claude/Codex prompt-cache alerts, and a Lid Sleep toggle. | Agent & PR review queues | Prompt-cache expiry alerts | Tree, handoffs, two-up tabs |
| [**JacobAtchley/herdr-addons**](https://github.com/JacobAtchley/herdr-addons) | 0 | Pairs 7 addons, 3 layouts, and Catppuccin themes with an orchestrator inbox, cc-usage tracking, kanban board, village map, and ADO/Datadog. | Inbox, kanban, ADO/DD triage | Claude Code cost & 5h block | Sidebar, pane-cycle, village |

**[All 29 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-inbox-session-quota-and-workspace-suites)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-agent-inbox-session-quota-and-workspace-suites)

### Herdr app small standalone mod packs without layouts

*34 projects. Standalone Herdr app mod packs adding panels, previews, and utilities to existing layouts without platform bridges.*

| Project | Stars | What it does | Mods | UI Surfaces | Requirements |
|---|--:|---|---|---|---|
| [**linziyanleo/herdr-mods**](https://github.com/linziyanleo/herdr-mods) | 8 | Bundles three standalone mods (Files Plus, Preview Plus, Mods Plus) for multi-root workspaces, @ references, editing, and Mermaid/PDF previews. | Files Plus, Preview Plus +1 | — | — |
| [**vinaytiparadi/herdr-mods**](https://github.com/vinaytiparadi/herdr-mods) | 3 | Pairs two install.sh mods: session-diff for non-git baseline diffs and sessions to resume, fork, or delete Claude Code, Codex, and Kiro. | Diff, Sessions | Tab bar, side panel +2 | sh, python3>=3.9, git, CLIs |
| [**g00rek/herdr-powrpack**](https://github.com/g00rek/herdr-powrpack) | 3 | Adds three Linux Python mods (Browsr, Spacr, Switchr) in a Powr panel for Chrome tabs, worktrees, and Claude Code or Codex account switching. | Browsr, Spacr, Switchr | Sidebar footer, Powr +1 | Linux, Python >=3.9, Chrome |
| [**nakamotosai/herdr-agent-panels**](https://github.com/nakamotosai/herdr-agent-panels) | 2 | Runs four Win/macOS/Linux JS/gpui-kit mods (token-usage, convo-log, task-sched, panel-buttons) for omp metrics, terminal logs, and cron tasks. | token-usage, convo-log +2 | Docked stack, toggle bar +1 | omp store, agent/cron config |
| [**posquit0/herdr-mods**](https://github.com/posquit0/herdr-mods) | 2 | Provides two layout-preserving macOS mods: Floatterm (Alt+S zsh/JSON floating shells) and Analytics (Claude Code/Codex tokens and quotas). | Floatterm, Analytics | Floating overlay, dashboard | macOS, zsh, Node >=22.15 |
| [**cunderw/herdr-mods**](https://github.com/cunderw/herdr-mods) | 1 | Collects two RECIPE.md mods, visible-files (open terminal-named files) and projects (jump to repo spaces), and links to external branch-review. | visible-files, projects | — | — |
| [**obrunogonzaga/herdr-mods**](https://github.com/obrunogonzaga/herdr-mods) | 1 | Packages github-panel, servers-panel, and ideas-panel (plus aifbr) for issue worktree agents, CI badges, CPU/Docker stats, and Markdown ideas. | github-panel +2 (+aifbr) | Popups, side panel, CI badge | gh CLI, Markdown file |
| [**victor-falcon/herdr-mods**](https://github.com/victor-falcon/herdr-mods) | 1 | Holds six mods (some needing RECIPE.md edits) for agent-wall panes, smart-split, reading-width, machine-icons, claude-usage, and agent-tasks. | agent-tasks, agent-wall +4 | Sidebar, panes, dashboard | keys.json, agent-tasks CLI |
| [**latuannetnam/my-herdr-mods**](https://github.com/latuannetnam/my-herdr-mods) | 1 | Ships two gpui-kit mods (no layouts/): my-files for live Markdown browsing and agent-quota for zero-token Antigravity and OpenAI Codex quotas. | my-files, agent-quota | File browser, pills, popup | None (zero-token registry) |

**[All 34 projects →](catalog/03-herdr-app-mods.md#herdr-app-small-standalone-mod-packs-without-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-small-standalone-mod-packs-without-layouts)

### Herdr app Windows, WSL, remote and TUI-bridged mod suites

*17 projects. Mod suites adapt the Herdr app for Windows, remote machines, TUI bridges, and non-English setups.*

| Project | Stars | What it does | Target & Locale | Mods & Layout | Bridge / Transport |
|---|--:|---|---|---|---|
| [**n1mb3/herdr-mods**](https://github.com/n1mb3/herdr-mods) | 3 | Adds nine Portuguese mods and a herdr-conversas TUI plugin for Claude Code resume, four-way splits, themes, and cmd + dir file listing. | Win, Mac, remote (PT) | 9 mods, 1 TUI; JSON layout | TUI plugin; cmd + dir (Win) |
| [**adembilge/herdr-adam**](https://github.com/adembilge/herdr-adam) | 1 | Assembles 22 Windows PowerShell mods and 6 themes into ADAM layout with Claude Code and Cursor bars, Git, Ports, Notes, Spotify, and Lichess. | Win, macOS Ports (EN) | 22 mods; ADAM + 6 themes | Windows PowerShell (local) |
| [**Dot-Fun/herdr-mods**](https://github.com/Dot-Fun/herdr-mods) | 1 | Connects desktop to Herdr TUI agents via tui-bridge and ships five mods for tab-drag, ctrl-b keys, machine toggles, and macOS reboot revival. | Cross-plat, macOS (EN) | 5 mods; main-dnd layout | TUI bridge (machine list) |
| [**mike-bronner/herdr-extensions**](https://github.com/mike-bronner/herdr-extensions) | 0 | Pairs five app mods with three Rust TUI plugins for a browser panel, TOML workspaces, project finder, and local/remote Claude and Codex usage. | Local/remotes, Mac (EN) | 5 mods, 3 TUI; TOML layout | Herdr TUI plugins; Rust |
| [**Dmitiry1921/herdr-mods**](https://github.com/Dmitiry1921/herdr-mods) | 0 | Manages Mac and remote Claude Code and Codex sessions in a Russian ygg layout with seven mods, herdr-chat-host, PR/limits, and voice dictation. | macOS + remotes (RU) | 7 mods; ygg layout + themes | herdr-chat-host + LiteLLM |
| [**Geghi/herdr-mods**](https://github.com/Geghi/herdr-mods) | 0 | Ships three mods over SSH: a VS Code-style workbench with Git diffs and history graph, repo-grouped agents, and Windows/Linux Git sync scripts. | Win + Linux, SSH (EN) | 3 mods; no layout | SSH + Git sync (ps1/sh) |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-windows-wsl-remote-and-tui-bridged-mod-suites)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-windows-wsl-remote-and-tui-bridged-mod-suites)

### Herdr app status-column boards such as Needs you, Working and Done

*21 projects. Herdr layouts and mods grouping agent cards in status columns like Needs you, Working, and Done, often across machines.*

| Project | Stars | What it does | Board Columns | Multi-Machine | Reply / Jump |
|---|--:|---|---|---|---|
| [**zztalker/herdr-agent-deck**](https://github.com/zztalker/herdr-agent-deck) | 7 | Adds Overview (Cmd+Shift+O) and Harness (Cmd+Shift+H) boards for Claude Code with role/task chips, terminal output, and CPU/memory/disk stats. | Agent lanes; custom Harness | Yes (across machines) | Answer on Harness; resume |
| [**martinkozle/herdr-corral**](https://github.com/martinkozle/herdr-corral) | 4 | Groups Claude Code and Codex agents in task cards with git worktrees, Claude cache timers, PR/Jira links, and a standalone board mod. | Custom + Inbox & Archive | Yes (another machine) | — (launch/resume & links) |
| [**TJbarros/herdboard**](https://github.com/TJbarros/herdboard) | 1 | Places Claude Code and Cursor CLI cards above live terminals with inline Yes/No/More… prompt buttons and a Status unavailable fallback lane. | Needs you..Idle (+Unavail.) | — | Yes/No/More… card buttons |
| [**JohnWom/herdr-kanban**](https://github.com/JohnWom/herdr-kanban) | 1 | Sorts Claude Code and non-agent tabs into reorderable columns with Waiting state for active subagents/shells, machine/space lanes, and search. | Needs..Waiting..Idle +Term | Yes (lanes & filter) | Click to open tab & tree |
| [**lukevers/herdr-veroboard**](https://github.com/lukevers/herdr-veroboard) | 1 | Connects Claude Code hooks and Codex to a patch-cable board with sub-agent rows, context bars, block reasons, and a queued ? approval dialog. | Blocked, Wait, Work, Done | — | Top-bar ? dialog |
| [**PickleHik3/herdr-nightglass**](https://github.com/PickleHik3/herdr-nightglass) | 1 | Adds a dark-glass Tokyo Night board quoting waiting questions with machine colors/glyphs, usage rings, and a Termux X11 phone inbox layout. | Needs you, Work, Done, Idle | Yes (color & glyph markers) | Phone: 1-tap reply / term |
| [**kaminskypavel/herdr-nebula**](https://github.com/kaminskypavel/herdr-nebula) | 1 | Brings Tree, Cards, and Columns views for Claude Code worktrees and project tabs with action summaries, status counts, and a side terminal. | Needs you, Work, Unseen/Seen | — | Terminal pane beside board |

**[All 21 projects →](catalog/03-herdr-app-mods.md#herdr-app-status-column-boards-such-as-needs-you-working-and-done)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-status-column-boards-such-as-needs-you-working-and-done)

### Herdr app multi-agent orchestration and supervisor panels

*43 projects. Layouts and supervisor panels for dispatching, queuing, comparing, and monitoring multi-agent runs in Herdr.*

| Project | Stars | What it does | Agents | Worktrees | Human Controls |
|---|--:|---|---|---|---|
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,196 | Dispatches parallel tasks from per-space coordinator chats in a web control UI with task cards, a Tasks pane, and blocking decision cards. | herdr-core | Auto worktree per task | Decision cards, merge review |
| [**simoncrypta/bercail**](https://github.com/simoncrypta/bercail) | 22 | Routes coding jobs from non-coding orchestrator Shep to desk agents, pausing at staged changes with Desks, Decisions, and Routines panels. | Pi (Claude Opus, GPT judge) | 1 worktree & space per desk | Decisions, tuicr, LGTM gate |
| [**adamentwistle/orchi-build**](https://github.com/adamentwistle/orchi-build) | 11 | Plans Legwork, GitHub, Linear, or Markdown tickets and supervises Claude Code workers via Orchi and Herd panels with optional Haiku review. | Claude Code (Haiku review) | — | Terminal/chat toggle, Orchi |
| [**Lakris2407/herdr-mods**](https://github.com/Lakris2407/herdr-mods) | 9 | Queues per-space prompt notes, screenshots, and file drops for free agents, plus an Agents sidebar, runners, quota, and PR delivery stats. | Claude Code, Codex, Herdr | — | Manual Send, undo, binding |
| [**CiprianSpiridon/herdr-mission-control**](https://github.com/CiprianSpiridon/herdr-mission-control) | 9 | Aggregates Jira, GitHub, and GitLab issues, PRs/MRs, and sessions into one queue with one-click agent launches and PR/MR review/fix triggers. | Claude Code, Codex, Grok | Auto issue (<repo>-<KEY>) | Click launch, resume, swap |
| [**jonathan-fielding/herdr-project-coordinator**](https://github.com/jonathan-fielding/herdr-project-coordinator) | 8 | Assigns a non-coding coordinator per worktree in a Projects sidebar to split features into worker branches, track 7 statuses, and auto-merge. | Claude Code | Auto branch & auto-merge | Escalations, terminal, logs |
| [**catundercar/dudu**](https://github.com/catundercar/dudu) | 8 | Pairs a manager agent and persistent ledger with Threads, Library, Memory, and Board panels to verify worker changes and surface blockers. | Claude, Codex, Gemini, pi +1 | Auto worktrees & checks | Question cards, review gate |
| [**meengi07/herdr-bots**](https://github.com/meengi07/herdr-bots) | 8 | Runs persistent bots in floating chat windows and @mention multi-bot rooms with scheduled runs, SOUL.md personas, and MEMORY.md reflections. | Claude Code, Codex, Herdr | — | Chat, room host, permissions |
| [**dmazlum/herdr-arena**](https://github.com/dmazlum/herdr-arena) | 6 | Runs one or A/B prompts across up to five parallel lanes with overview diff cards to pick the best run or combine results via judge fusion. | Claude Code, Herdr CLIs | Per-lane, setup cmd, refs | Keep best, fuse, live diff |
| [**adamentwistle/herdr-territory**](https://github.com/adamentwistle/herdr-territory) | 4 | Maps Claude Code transcripts to a live file block map above terminals, flashing collision warnings when two agents touch the same written file. | Claude Code | — | — |

**[All 43 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-agent-orchestration-and-supervisor-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-multi-agent-orchestration-and-supervisor-panels)

### Herdr app panels for external agent supervisors

*8 projects. Sidebars, task boards, and dashboards connecting the Herdr app to standalone external agent supervisors.*

| Project | Stars | What it does | Supervisor | Sync & Updates | Panel Actions |
|---|--:|---|---|---|---|
| [**w4rc0n/herdrig**](https://github.com/w4rc0n/herdrig) | 4 | Embeds an OpenRig sidebar, rig graph, and Scopes in Herdr with pulsing seat status and tabs to answer requests, message seats, or edit specs. | OpenRig | Live topology & seat pulse | Answer/message/attach seats |
| [**FlitCatz/herdr-firstmate**](https://github.com/FlitCatz/herdr-firstmate) | 0 | Adds a Firstmate Kanban board, Focus mode, Chains inspector, and read-only Files/Changes viewers in Herdr to draft answers and open workers. | Firstmate | Scripts, hc CLI, files | Drafts, worker, RO Files |
| [**chrisggraham/herdr-firstmate-bearings**](https://github.com/chrisggraham/herdr-firstmate-bearings) | 0 | Adds a Firstmate sidebar in Herdr polling every 30s with six collapsible sections and Done, Defer, Drop, Stop, Start, and Discuss actions. | Firstmate | Snapshot/inbox CLI, 30s | Done/Defer/Drop/Stop/Start |
| [**trailboss-ai/trailboss-herdr**](https://github.com/trailboss-ai/trailboss-herdr) | 0 | Adds a 320px Trailboss status block, dashboard, Insights, thread pane, and agent-aware Files/editor/Changes panels for Claude Code and Codex. | Trailboss | trailboss CLI (--json) | Dash, Insights, CLI install |

**[All 8 projects →](catalog/03-herdr-app-mods.md#herdr-app-panels-for-external-agent-supervisors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-panels-for-external-agent-supervisors)

### Herdr app Spaces sidebars with worktrees, branches and agent status

*33 projects. Herdr Spaces sidebar layouts and mods that organize repos and worktrees with branch, agent, PR, and CI status.*

| Project | Stars | What it does | Tree & Grouping | Git & PR/CI | Agent Status |
|---|--:|---|---|---|---|
| [**AkaraChen/2code**](https://github.com/AkaraChen/2code) | 43 | Nests worktrees under projects in the 2code light/dark layout with setup/teardown scripts, +/× buttons, file editor, and diff range comments. | Project -> worktrees | Top bar branch/PR; git tree | — |
| [**VladTemp27/herdr-orca**](https://github.com/VladTemp27/herdr-orca) | 22 | Displays projects, worktrees, agents, and sub-agents in the orca layout with sleep/wake resume, hover cards, issue/PR badges, and usage limits. | Proj->wt->agent->sub-agent | Branch, issue & PR badges | Sub-agents; sleep/wake |
| [**maxjkfc/herdr-max**](https://github.com/maxjkfc/herdr-max) | 3 | Merges Spaces and worktrees with agent pills, needs-you alerts, GitHub Issue links, Ctrl+A prefix, multi-account quota meters, and Git Graph. | Space->worktrees->agent rows | Branch chips, Issue, PRs/CI | 4 states + red 'needs you' |
| [**felixsjoberg/herdr-mods**](https://github.com/felixsjoberg/herdr-mods) | 3 | Adds the Vantage dark card layout and repo-spaces/agent-prs mods, collapsing repo spaces with Claude/Antigravity titles and GraphQL PR/CI dots. | Repo -> collapsed spaces | Repo branch; PR & CI dots | Claude/Antigravity titles |
| [**himanhsugusain/herdr-github-spaces**](https://github.com/himanhsugusain/herdr-github-spaces) | 2 | Splits the sidebar into colored space bars with attention counts above agent PR/CI/review rows and a bottom branch and watcher-health bar. | Colored space bars + agents | Bar branch; PR #, CI, review | Attention, activity, totals |
| [**Licoy/herdr-mttnb**](https://github.com/Licoy/herdr-mttnb) | 2 | Organizes spaces in folding groups with 5×5 identicons, dirty/push/pull branch counts, right-click Pull/Push, and agents/changes panels. | Folding groups + identicons | Branch, ●n dirty, ↑n/↓n | Agent list; working count |
| [**A-BigTree/tree-agent-tools**](https://github.com/A-BigTree/tree-agent-tools) | 1 | Replaces the sidebar with a Multi-Repo requirement/repo/agent tree, local-only Powerlevel10k git counts, and a priority-sorted Agents view. | Req->workspace->repo->agent | Branch, p10k !N+N?N✘N⇡N⇣N | State, time, subagents, pin |
| [**carlosray/herdr-task-spaces-refined**](https://github.com/carlosray/herdr-task-spaces-refined) | 1 | Arranges the sidebar by host, repo, task, and worktree with manager links, GitHub/GitLab Requests (gh/glab), changes, and session recovery. | Host->repo->task->worktree | GitHub PR & GitLab MR tab | Native sessions & managers |
| [**curfew-herdr/curfew**](https://github.com/curfew-herdr/curfew) | 0 | Runs Claude Code tasks in per-task worktrees via project + buttons, sorting waiting agents first beside a right PR, CI, changes, and files pane. | Per-task worktrees + agents | Right pane PRs & CI checks | Waiting 1st; work/wait/done |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)

### Herdr app one-list sidebars merging Spaces, tabs and agents

*28 projects. Layouts and mods that combine separate Spaces, Agents, and tab lists into one unified Herdr app sidebar.*

| Project | Stars | What it does | Tree Hierarchy | Attention Badges | Layout vs Mod |
|---|--:|---|---|---|---|
| [**shellscape/herdr-whitby**](https://github.com/shellscape/herdr-whitby) | 28 | Nests Claude Code, Codex, hc run sub-agents, and terminals per space in a light sidebar with folding, live counts, and a blue attention bell. | Space > Agents/Terms > Sub | Status dots, bell, counts | Layout + 1 mod + 2 themes |
| [**lealdacunha/herdr-compact**](https://github.com/lealdacunha/herdr-compact) | 5 | Stacks spaces, current tabs (Cmd+1-9), and agents (Ctrl+1-9) in a 268px translucent sidebar, stripping title bar, tab bar, and pane headers. | Spaces, current tabs, Agents | 2-line rows: time & status | Layout + compact-* mods |
| [**pavlo-petrychenko/herdr-config**](https://github.com/pavlo-petrychenko/herdr-config) | 4 | Installs selectable mods via npx herdr-kit: flat space-agent list, waiting queue, Claude Code usage bar, PRs view, and cmd-shift-n worktrees. | Spaces > agents + queue | Wait queue, Claude hooks | Layout + selectable mods |
| [**korolr/herdr-nerd-tree**](https://github.com/korolr/herdr-nerd-tree) | 4 | Builds a NERDTree-style tree of spaces, tabs, and terminals with Vim keys (j/k/h/l/g/G, cmd-shift-e), agents below, and no transcript polling. | Space > Tabs > Terms; Agents | Right-aligned status slot | Layout + mods (herdr-layout) |
| [**adamentwistle/herdr-space-agents**](https://github.com/adamentwistle/herdr-space-agents) | 2 | Merges Spaces and Agents into one sidebar block, pinning waiting agents oldest-first above foldable spaces (Needs you, Done, Working, Idle). | Wait pin + Space > Status | Pinned wait list + 4 states | Mod-only (herdr-mod) |
| [**ingur/herdr-project-spaces**](https://github.com/ingur/herdr-project-spaces) | 2 | Nests herdr-projects, threads, agents, and shells per space with session reopen, drag-and-drop moves, Alt/Cmd+arrow nav, and hiding resolved. | Space > Proj/Sess/Agt/Shell | — | Mod-only (Spaces panel) |
| [**webtom-ux/herdr-shepherd-layout**](https://github.com/webtom-ux/herdr-shepherd-layout) | 1 | Merges all spaces into a borderless list with starred rows, 8-line previews, Claude Code context/cache/cost metrics, and a pixel-art shepherd. | Space > term/agent (+N sub) | Top state counts & row | Layout + mod (shepherd) |
| [**rdurica/herdr-agents-first**](https://github.com/rdurica/herdr-agents-first) | 1 | Drops Spaces to stack Needs you, Working, Done, and Idle agents above plain terminals, with pins, sub-agents, and ctrl-shift-a launch dialog. | Agents (state) > Terminals | Needs-you top, pins, settle | Layout + 3 mods (herdr-mod) |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)

### Herdr app sidebars grouped by machine and host

*12 projects. Herdr app layouts and sidebar mods grouping spaces and agents under the local, SSH, or WSL host they run on.*

| Project | Stars | What it does | Host Grouping | Host Indicators | Multi-Host Actions |
|---|--:|---|---|---|---|
| [**emoss08/herdr-wsl**](https://github.com/emoss08/herdr-wsl) | 8 | Connects a main-wsl layout and 2 mods to WSL 2 over OpenSSH ed25519 with herdr-core, routing '+' and Ctrl+Shift+N to WSL spaces. | Windows + WSL 2 via SSH | WSL status & hc reconnect | WSL space, redirect_local |
| [**VedangP57/herdr-tui-layout**](https://github.com/VedangP57/herdr-tui-layout) | 3 | Adds a layout, mods, and theme grouping Local/SSH spaces and Claude Code into foldable worktree blocks with a 40px rail and ctrl-b keys. | Local + SSH folded blocks | Health state, urgent agent | Fold, drag spaces, ctrl-b |
| [**jenthous/herdr-machine-rail**](https://github.com/jenthous/herdr-machine-rail) | 3 | Adds a layout and mods grouping herdr-core sessions into a Slack-style computer rail with filter chips and a Cmd+Shift+S Sessions window. | Computer rail + hc sessions | Agent dots, offline, CPU/mem | Switch hosts, connect/rm hc |
| [**azaeldrm/harns**](https://github.com/azaeldrm/harns) | 2 | Groups hosts by OS in a harns layout and mods with CPU/RAM/per-GPU rings, Home launcher, Past Sessions, and Claude Code, Codex, Pi, OpenCode. | Win/macOS/Linux machines | CPU/RAM/GPU rings & disks | Launch, jump, reopen hosts |
| [**jwu/herdr-sidebar-mods**](https://github.com/jwu/herdr-sidebar-mods) | 2 | Replaces Spaces and Agents panels with sidebar-spaces and sidebar-agents mods adding draggable host bands, Git status, CPU/mem, and ports. | Local & remote header bands | CPU/mem, ports, Dock | Drag headers, copy ports |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-sidebars-grouped-by-machine-and-host)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-sidebars-grouped-by-machine-and-host)

### Herdr app automatic tab and space namers

*16 projects. Mods that automatically name Herdr app tabs, spaces, and panes from terminal titles, programs, or Claude sessions.*

| Project | Stars | What it does | Targets | Naming Source | Update Trigger |
|---|--:|---|---|---|---|
| [**SaifHarding/herdr-space-names**](https://github.com/SaifHarding/herdr-space-names) | 2 | Renames Herdr spaces from active or first-tab agent terminal titles after 12s stability, skipping generic titles with a pause switch. | Spaces | Agent terminal title | 12s title stability |
| [**longwave/herdr-auto-tabs**](https://github.com/longwave/herdr-auto-tabs) | 2 | Replaces Herdr's tab bar to name Claude Code tabs by conversation and terminal tabs by program or folder, widening truncation to 280px. | Tabs | Claude / program / folder | — |
| [**jenthous/herdr-app-auto-tab-titles**](https://github.com/jenthous/herdr-app-auto-tab-titles) | 1 | Draws live terminal titles on unnamed tabs for Claude Code, Codex, pi, and other agents without mutating names, capping at 48 chars or 240px. | Tabs (display label only) | Terminal / program / folder | Live (tab bar draw) |
| [**vampik33/herdr-agent-tab-names**](https://github.com/vampik33/herdr-agent-tab-names) | 0 | Polls spaces and panes every second to rename Claude Code, Codex, or title-agent tabs, stripping glyphs and tracking owned names in shared.json. | Tabs | Agent terminal title | 1s polling (spaces & panes) |
| [**mustafaTokmak/herdr-auto-titles · community/auto-titles**](https://github.com/mustafaTokmak/herdr-auto-titles/tree/main/community/auto-titles) | 0 | Displays cleaned terminal task titles across tabs, pane headers, agent rows, and the tab picker, shipping a Rust CLI, JSON API, and MCP tools. | Tabs, panes, agents, picker | Terminal / program / folder | — |
| [**aolmosj/herdr-claude-tabs**](https://github.com/aolmosj/herdr-claude-tabs) | 0 | Renames tabs from the focused Claude Code pane (OSC 7501) on render with a 5s timer, stripping status glyphs and widening tabs to 260px. | Tabs | Claude conversation title | Render + 5s fallback timer |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-automatic-tab-and-space-namers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-automatic-tab-and-space-namers)

### Herdr app space folders, groups and tab groups

*35 projects. Mods and layouts that organize Herdr spaces into foldable folders, workspaces, project groups, and tab trees.*

| Project | Stars | What it does | Grouping Model | Drag & Auto-Rules | Collapse & Persist |
|---|--:|---|---|---|---|
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 44 | Groups spaces into colored, collapsible folders above unfiled spaces via drag-and-drop, path globs, or vm-* rules with Option+Up/Down. | Colored folders + unfiled | Drag + path/VM rules | Foldable; ~/.config JSON |
| [**madtocc/herdr-workspaces**](https://github.com/madtocc/herdr-workspaces) | 12 | Scopes the sidebar with a workspace switcher that matches spaces by folder path and passes AGENTS.md and BRIEF.md to new agents. | Workspace switcher | Auto-joins by folder path | — |
| [**choam2426/herdr-paddock**](https://github.com/choam2426/herdr-paddock) | 6 | Organizes each machine's spaces under git repos, worktrees, or custom projects with a nested agent tree, status lights, and elapsed time. | Project groups + agent tree | Drag + git repo auto-match | Foldable; stay when empty |
| [**cmg8431/herdr-crest**](https://github.com/cmg8431/herdr-crest) | 4 | Renders a Spaces sidebar with owner or colored folders, project favicons, host avatars, tile artwork, busy-agent marks, and git state. | Owner/custom folders | Drag + auto owner group | Foldable; closed summary |
| [**pixeline/herdr-projects-mod**](https://github.com/pixeline/herdr-projects-mod) | 2 | Groups spaces across machines via projects.json, adding branch and agent status, shell/URL/dev-server buttons, and ctrl-shift-j jump. | Cross-machine projects | projects.json match rules | Persists in projects.json |
| [**suppa-duppa-labs/herdr-space-groups**](https://github.com/suppa-duppa-labs/herdr-space-groups) | 2 | Adds manual, foldable, nestable per-machine groups with drag-and-drop for spaces and headers, persisted across restarts. | Nested per-machine groups | Drag spaces/groups; manual | Foldable; survives restarts |
| [**masahosono/herdr-chrome-tab-groups**](https://github.com/masahosono/herdr-chrome-tab-groups) | 2 | Arranges spaces into colored Chrome-style tab groups with a nested tab tree, split-pane pills, drag/right-click assignment, and Cmd+Shift+L. | Colored groups + tab tree | Drag or right-click menu | Foldable; ~/.config JSON |
| [**AlexJoom/herdr-space-lists**](https://github.com/AlexJoom/herdr-space-lists) | 2 | Replaces the Spaces sidebar with foldable named lists, top pinned spaces, and Open in file manager for Nautilus, Finder, or Explorer. | Named lists + top pinned | Drag to list/Pinned; manual | Foldable lists; saved keys |
| [**oocr/Hmux**](https://github.com/oocr/Hmux) | 1 | Stacks agents, session groups, and an SSH/branch footer in a 232px glass sidebar with pane tab drag swap/split and light/dark crossfade. | Agents + session rows | Manual groups; drag panes | Agents section folds |

**[All 35 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-folders-groups-and-tab-groups)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-space-folders-groups-and-tab-groups)

### Herdr app space icons, avatars and sidebar branding

*18 projects. Mods that replace Herdr letter space tiles with pixel art, favicons, Git avatars, custom images, emoji, or icon packs.*

| Project | Stars | What it does | Visual Type | Auto-Detection | Picker & Upload |
|---|--:|---|---|---|---|
| [**pilmokim/herdr-pixel-spaces**](https://github.com/pilmokim/herdr-pixel-spaces) | 3 | Replaces letter tiles via 3 mods with 15 8x8 pixel sprites, 9x9 Claude Code and Codex SVG icons, and a 46px header bell for waiting agents. | 15 8x8 sprites + 9x9 icons | — | Cycle 15, cmd-p; no upload |
| [**sockiplastsmurfen/herdr-space-icons**](https://github.com/sockiplastsmurfen/herdr-space-icons) | 3 | Scans git, web roots, and themes every 10 min for local or remote hc favicons, app icons, and logos with 18px tiles and letter fallback. | Favicons, app icons, logos | Git, web roots & themes | Right-click + file + color |
| [**jmcarry/pixel-sessions**](https://github.com/jmcarry/pixel-sessions) | 2 | Styles spaces with 15 pixel sprites and 39 Clawd mascots, adding short terminal IDs, Files and Preview panes, session history, and Tailscale. | 15 sprites + 39 mascots | — | Cycle 15 + picker; no img |
| [**juliorr/herdr-space-avatars**](https://github.com/juliorr/herdr-space-avatars) | 1 | Adds a right-click Set icon menu to paste or drop PNG/JPG/GIF/WebP/SVG avatars, keeping the 31px header and space-icons/<repo> fallback. | Custom images + fallback | space-icons/<repo>.<ext> | Right-click paste/drop img |
| [**balcsida/herdr-profile-pictures**](https://github.com/balcsida/herdr-profile-pictures) | 1 | Fetches repo or owner avatars from GitHub, GHE, GitLab, Forgejo, and Gitea via git origin, caching locally and supporting gh or ~/.netrc auth. | Git host owner/repo avatars | Git origin via git & ssh -G | No (remote avatars only) |
| [**rgonek/Kolczyk**](https://github.com/rgonek/Kolczyk) | 1 | Adds collapsible folders, compact rail, and a GPUI picker with Lucide/Feather/Hugeicons, favicons, emoji, initials, images, and 18 swatches. | Favicons, icon libs, emoji | Local project favicon | Emoji, initials, custom img |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-icons-avatars-and-sidebar-branding)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-space-icons-avatars-and-sidebar-branding)

### Herdr app pane headers, terminal IDs and agent labels

*15 projects. Mods that display terminal IDs, session titles, agent status and info cards in Herdr pane headers, tabs and rows.*

| Project | Stars | What it does | Metadata Shown | Placement | Quick Actions |
|---|--:|---|---|---|---|
| [**dendenlarin/herdr-terminal-ids**](https://github.com/dendenlarin/herdr-terminal-ids) | 8 | Adds clickable terminal IDs (t51, vps/t51), status age and sub-agent IDs to sidebar and pane headers with click-to-copy addresses. | ID, workspace, age, status | Agents sidebar, pane header | Copy ID, split/zoom/close |
| [**choam2426/herdr-session-titles**](https://github.com/choam2426/herdr-session-titles) | 4 | Extracts conversation titles without hooks via three mods for agent rows, headers and tabs (Pi, Claude Code, Codex, OpenCode, Gemini CLI). | Title, tab, program, folder | Agents row, header, tab bar | — |
| [**juliorr/herdr-cursor-status**](https://github.com/juliorr/herdr-cursor-status) | 3 | Reports Cursor Agent CLI states via Cursor hooks and OSC 7501 escapes, showing Cursor's name and icon in Agents rows, tab and space dots. | App name, icon, live status | Agents row, tab/space dots | — |
| [**justincrich/herdr-ids**](https://github.com/justincrich/herdr-ids) | 2 | Adds right-click Copy IDs, path and GitHub URL menus plus a pane-rename modal, copying structured ID blocks and hc read commands. | Custom pane name; ID block | Header, sidebar, tabs, menu | Copy IDs/path/URL, rename |
| [**cszhe/herdr-terminal-id-header**](https://github.com/cszhe/herdr-terminal-id-header) | 1 | Prepends each terminal's $HC_TERMINAL_ID (such as t16) before framed pane titles for hc scripting and includes a RECIPE.md rebuild brief. | Terminal ID & pane title | Each framed pane header | — |
| [**prillcode/rotom**](https://github.com/prillcode/rotom) | 1 | Adds pane headers with folder, git branch and machine badges plus pinnable agent info cards ordered by Need you, Done, Working and Idle. | Dir, branch, machine, state | Pane, cards, tab, status bar | Pin, fold, login, copy path |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-headers-terminal-ids-and-agent-labels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-pane-headers-terminal-ids-and-agent-labels)

### Herdr app closing, pinning and archiving spaces and tabs

*20 projects. Mods that confirm closes, reopen closed tabs and spaces, pin items, and add click shortcuts to open or close tabs.*

| Project | Stars | What it does | Core Actions | Trigger | Applies To |
|---|--:|---|---|---|---|
| [**werlang/herdr-space-actions**](https://github.com/werlang/herdr-space-actions) | 3 | Pins spaces with placeholder tabs, shows inline git branch and push/pull counts, and opens folders in local/SSH VS Code or file manager. | Pin / Unpin spaces | Right-click space menu | Spaces |
| [**Hariketsu/herdr-confirm-close**](https://github.com/Hariketsu/herdr-confirm-close) | 3 | Prompts Enter/Esc confirmation on cmd-w, cmd-shift-w, and cmd-q quit, reporting space/terminal counts and warning on a space's last pane/tab. | Confirm close & quit | cmd-w, cmd-shift-w, cmd-q | Panes, Tabs, App quit |
| [**mustafaTokmak/herdr-reopen-tab**](https://github.com/mustafaTokmak/herdr-reopen-tab) | 2 | Reopens closed tabs, spaces, and remote tabs via a multi-step Cmd+Shift+T, CLI, or MCP stack, resuming Claude Code and Codex in old folders. | Reopen closed tabs & spaces | Cmd+Shift+T, CLI, MCP, API | Tabs, Spaces, Panes |
| [**dmazlum/herdr-doubletap**](https://github.com/dmazlum/herdr-doubletap) | 1 | Opens a terminal, + chooser, or installed agent tab on tab-bar double-click, saving single-click or mod.open:doubletap config across restarts. | New tab on bar double-click | Double-click, click, key | Tabs |
| [**ayayaQ/herdr-quick-close**](https://github.com/ayayaQ/herdr-quick-close) | 1 | Closes tabs on middle-click over top tabs or agent rows and adds an × row button across two mods via tab.close, keeping native tab behavior. | Close via native tab.close | Middle-click & row × button | Tabs, Agent rows |
| [**werlang/herdr-tab-actions**](https://github.com/werlang/herdr-tab-actions) | 0 | Pins tabs first with cmd+w close protection, copies tab/pane references, and dims temporary editor preview tabs until pinned or double-clicked. | Pin, Close guard, Preview | Menu, cmd+w, double-click | Tabs, Panes, Toasts |
| [**markduan/herdr-close-guard**](https://github.com/markduan/herdr-close-guard) | 0 | Confirms cmd-w or cmd-shift-w only for targets with agents, showing program, title, and status while closing shell-only targets immediately. | Confirm if agent present | cmd-w, cmd-shift-w | Tabs, Panes |

**[All 20 projects →](catalog/03-herdr-app-mods.md#herdr-app-closing-pinning-and-archiving-spaces-and-tabs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-closing-pinning-and-archiving-spaces-and-tabs)

### Herdr app interface tweaks and translations

*14 projects. Mods that mask screenshots, smooth scrolling, hide or rename sidebar items, persist panel state, or translate Herdr.*

| Project | Stars | What it does | Tweak Type | Target UI | Layout Compat |
|---|--:|---|---|---|---|
| [**funny-it-worked-last-time-gsv/herdr-screenshot-mode**](https://github.com/funny-it-worked-last-time-gsv/herdr-screenshot-mode) | 1 | Hides or aliases matching spaces, machines, tabs, and branches via Cmd+Shift+H, adds tinted rows, and includes a 4-space, 7-agent Demo mode. | Hide, Rename & Color | Sidebar/tabs/headers/status | Any; Sit & Watch demo |
| [**mdrmono/herdr-ui-scroll-tweaks**](https://github.com/mdrmono/herdr-ui-scroll-tweaks) | 1 | Adds 80/150/220 ms ease-out wheel scrolling and synced scrollbar thumbs to stock panels while keeping trackpad gestures and reduced motion. | Smooth Scroll | Panels, tabs, diff, settings | ui-scroll-tweaks or clone |
| [**akhilnalliboina/herdr-sidebar-show-hide**](https://github.com/akhilnalliboina/herdr-sidebar-show-hide) | 0 | Adds eye toggles to Spaces and Agents lists to hide items, cascade to worktrees and child agents, and auto-reveal agents needing attention. | Hide | Spaces & Agents lists | Cloned layout (0.1.12) |
| [**ceilf6/herdr-spaces-rename**](https://github.com/ceilf6/herdr-spaces-rename) | 0 | Adds double-click renaming to the Spaces sidebar via the tab-bar prompt while keeping avatars, worktrees, git status, and drag reorder. | Rename | Spaces sidebar list | Cloned (replaces spaces) |
| [**AlanWanco/herdr-app-mod-tabs-panel**](https://github.com/AlanWanco/herdr-app-mod-tabs-panel) | 0 | Removes syncPanel in a cloned tabs mod so Files/Changes side-panel state persists across space switches, changing only on explicit clicks. | Tab Panel State | Tabs & Files/Changes panel | Cloned (needs tabs/) |
| [**yzj160212/herdr-zh**](https://github.com/yzj160212/herdr-zh) | 0 | Translates 25 UI modules into Simplified Chinese, adding main-zh and terminals-zh layouts, 6 keys.json bindings, and locked apply.sh patches. | i18n (zh-CN) | 25 mods (no peek/toast) | main-zh/terminals-zh 0.1.10 |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-interface-tweaks-and-translations)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-interface-tweaks-and-translations)

### Herdr app inboxes of agents waiting on you

*41 projects. Inboxes, unread marks, and reply panels inside the Herdr app for tracking waiting agents and answering questions.*

| Project | Stars | What it does | Waiting Detection | Answer / Approve | UI Placement |
|---|--:|---|---|---|---|
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 196 | Sorts agents across machines into Inbox, Working, and Settled shelves with shared status marks, Snooze, search, and cmd-p Go-to. | Attention, unread, Settle | — | Inbox/Lists sidebar + marks |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 143 | Prioritizes questions, permission asks, tasks, and bugs via /inbox with recommended quick actions for Claude Code, Codex, and omp. | Questions & permission asks | Quick & recommended actions | Beside terminal (/inbox) |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 69 | Flags waiting Claude Code, Codex, and Herdr agents alongside tickets, PRs, CI, and deploys across an app layout, TUI plugin, and 5 mods. | Flags waiting-for-answer | — | App layout inbox + sidebar |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 38 | Captures blocked Claude Code and Codex questions into a cmd-shift-a panel with option clicks, Other answers, Open terminal, and a +N badge. | Blocked status + screen read | Option click or Other box | Right panel (⌘⇧A) + badge |
| [**digitaltracer/herdr-plugins**](https://github.com/digitaltracer/herdr-plugins) | 30 | Unifies blocked agents, Slack asks, failed CI, and GitHub review requests in a ⌘⌥I Inbox with Linear links, a ⌘⌥2 Board, and usage bars. | Blocked/done + CI/PR/Slack | — | Inbox (⌘⌥I), sidebar, Board |
| [**mrolafsson/herdr-recap**](https://github.com/mrolafsson/herdr-recap) | 16 | Generates forked /recap summaries for Claude Code across machines in counted stage tabs (app and TUI) with Tab replies and Enter jumps. | Stage tab counts + blocked | Tab, type, Enter inline | App view / TUI popup + tabs |
| [**ergunozyurt/herdr-super-agent**](https://github.com/ergunozyurt/herdr-super-agent) | 13 | Nests lead-agent decision requests in the Agents sidebar with unread dots, toasts, and a threaded option/reply dialog with request IDs. | Lead request; dot + toast | Threaded options & reply box | Sidebar tree, dialog, toast |
| [**JinJieBeWater/herdr-t3-inbox**](https://github.com/JinJieBeWater/herdr-t3-inbox) | 11 | Renders newest-first attention cards in a left sidebar with cmd-shift-s settling, auto-restore on resume, snoozing, and ↑/↓ + Enter search. | Cards + Settle/Snooze labels | — | Left sidebar + Settled list |
| [**sgomez/herdr-triage**](https://github.com/sgomez/herdr-triage) | 9 | Pins blocked/failed local and remote agents with a 40-line Reply panel, ⌘⇧J jump to next, worktrees, Git history, PRs/CI, and issues. | Blocked/failed, wait, Seen | Reply box, Enter, Interrupt | Inbox sidebar + Reply panel |
| [**sachin-philip/herdr-marks-as-unread**](https://github.com/sachin-philip/herdr-marks-as-unread) | 8 | Flags agents with a red unread badge via Cmd+Shift+M, hover icon, or hc label for desktop mod and TUI plugin, clearing on focus or click. | Manual flag; clears on focus | — | Red badge in Agents sidebar |

**[All 41 projects →](catalog/03-herdr-app-mods.md#herdr-app-inboxes-of-agents-waiting-on-you)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-inboxes-of-agents-waiting-on-you)

### Herdr app desktop and phone alerts for finished agents

*10 projects. Herdr mods send desktop, Telegram, or in-app alerts when agents finish, error, or need input, with DND and click-to-focus.*

| Project | Stars | What it does | Alert Channels | Quiet / Filtering | Click-to-Focus |
|---|--:|---|---|---|---|
| [**benjaminsicard/herdr-mods**](https://github.com/benjaminsicard/herdr-mods) | 7 | Bundles 2 mods to send macOS/Linux alerts for needs-you and finished agents, plus universal-auto-tabs for tab, space, and agent-list naming. | macOS / Linux daemon | — | Yes (jumps to agent) |
| [**jankeesvw/herdr-omarchy-notifications**](https://github.com/jankeesvw/herdr-omarchy-notifications) | 3 | Routes finished, needs-you, and mod notify() alerts to Omarchy 4 with title, space/tab, icon, and status dot, plus login-command copy. | Omarchy + Herdr sounds | Omarchy DND & fullscreen | Yes (focus/launch Herdr) |
| [**adamentwistle/herdr-pageme**](https://github.com/adamentwistle/herdr-pageme) | 2 | Connects Claude Code and Codex to a Python Telegram bot with inline buttons to answer, approve, or prompt from a phone while masking secrets. | Telegram bot (phone) | Done/machine/approve toggles | — |
| [**AlekseyBeketov/herdr-app-notifier**](https://github.com/AlekseyBeketov/herdr-app-notifier) | 1 | Compiles a universal macOS Swift helper with no third-party notifiers, scanning agents() every 1s for done, blocked, and Pi idle alerts. | macOS Notification (Swift) | Defers focused; silent seed | — |
| [**0omin/herdr-agent-toast**](https://github.com/0omin/herdr-agent-toast) | 1 | Renders 8 swappable in-app toast styles (quest, HUD, retro) color-coded for Claude, Codex, and Gemini showing Needs you, Done, and Error. | In-app (8 toast styles) | toast-focus DND mode | Click or digit/Enter key |

**[All 10 projects →](catalog/03-herdr-app-mods.md#herdr-app-desktop-and-phone-alerts-for-finished-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-desktop-and-phone-alerts-for-finished-agents)

### Herdr app go-to popups and number shortcuts for spaces, tabs and agents

*13 projects. Jump between Herdr spaces, tabs, panes, agents, and marked terminals with go-to popups, boards, and number shortcuts.*

| Project | Stars | What it does | Jump Mode | Targets | Default Shortcut |
|---|--:|---|---|---|---|
| [**shihyuho/herdr-recall**](https://github.com/shihyuho/herdr-recall) | 6 | Opens a ⌘E recent-and-fzf popup for spaces, tabs, panes, and agents, jumping back on Enter and ranking agents needing input first. | Recent + fzf fuzzy popup | Spaces, tabs, panes, agents | ⌘E (Enter for previous) |
| [**Codesmith28/herdr-telescope**](https://github.com/Codesmith28/herdr-telescope) | 6 | Opens an 82%x85% Telescope overlay filtering spaces, tabs, and panes by ordered words with agent status and an hc/perl color terminal preview. | Fuzzy overlay + hc preview | Spaces, tabs, panes | cmd-p / ctrl-shift-k |
| [**ibrahimawadhamid/herdr-tab-finder**](https://github.com/ibrahimawadhamid/herdr-tab-finder) | 2 | Subsequence-searches tabs, spaces, notes, machines, and 8 coding agents, sorting blocked agents and Ctrl+S favorites first to jump or add tabs. | Searchable popup / board | Tabs, agents, spaces, notes | — |
| [**younesehb/agent-key-modifier**](https://github.com/younesehb/agent-key-modifier) | 2 | Replaces the Agents list across 2 variants with alt+1..9 jumps, alt+0 or held-Alt badges, and agents-grouped icons, aliases, and drag groups. | Digit keys on Agents list | Agents (+grouped variant) | alt+1..9; alt+0 / hold Alt |
| [**edgarsgogolevs/herdr-harpoon**](https://github.com/edgarsgogolevs/herdr-harpoon) | 1 | Marks local and remote terminals in 1-9 slots via ctrl-space h, saving marks.txt, opening sub-agents via peek, and editing marks with vim keys. | Harpoon popup + 1-9 marks | Local & remote terminals | ctrl-space h 1-9 / a / h |

**[All 13 projects →](catalog/03-herdr-app-mods.md#herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)

### Herdr app pane focus, movement and resize keys

*29 projects. Mods that control pane focus, hover targeting, Neovim splits, resizing, moving panes, and focus history.*

| Project | Stars | What it does | Key Actions | Navigation Style | Keybinding Config |
|---|--:|---|---|---|---|
| [**Tuuxic/herdr-whistle**](https://github.com/Tuuxic/herdr-whistle) | 14 | Adds a Ctrl+Space TYPE/WHISTLE mode to focus panes, spaces, tabs, and agents via hjkl, trigger splits/palette, and show whistle-ui hints. | Focus panes/lists, split | Vim modal (Ctrl+Space, hjkl) | keys.json + whistle-ui |
| [**jankeesvw/herdr-focus-to-hover**](https://github.com/jankeesvw/herdr-focus-to-hover) | 7 | Focuses the hovered pane on pointer move when Herdr is active, adding an optional delay while ignoring panes growing under a still cursor. | Focus pane under pointer | Mouse hover (opt. delay) | — |
| [**monorkin/herdr-app-hoverfocus**](https://github.com/monorkin/herdr-app-hoverfocus) | 3 | Triggers pane.focus on hover by replacing a layout's pane header slot with an invisible height-5000 overlay that passes mouse events through. | Focus pane (pane.focus) | Mouse hover (layout header) | — |
| [**TaterDoge/herdr-mods**](https://github.com/TaterDoge/herdr-mods) | 1 | Navigates and resizes Herdr panes and Neovim splits via local TCP using ctrl/alt+hjkl, with a cmd+shift+s conflict-checking keybind dialog. | Focus/resize (ctrl/alt+hjkl) | Vim directional + Neovim TCP | keys.json + GUI rebind |
| [**sebcbi1/herdr-app-edge-nav**](https://github.com/sebcbi1/herdr-app-edge-nav) | 1 | Maps ctrl-arrows in Lua to wrap focus past pane edges into tabs horizontally and spaces vertically, stepping through Neovim windows if inside. | Focus, wrap tabs/spaces | Directional arrows + Neovim | keys.json (edge-nav.*) |
| [**islee23520/herdr-move-to**](https://github.com/islee23520/herdr-move-to) | 1 | Opens a 560px filterable picker via alt-m or context menu to move a running pane or tab into an existing or new tab or space. | Move pane/tab to tab/space | Dialog filter + context menu | keys.json + terminal_menu |
| [**sahksas/herdr-pane-equalize**](https://github.com/sahksas/herdr-pane-equalize) | 1 | Equalizes widths across all panes in a row via pane.resize when double-clicking within 6px of a header gap while keeping the 30px pane header. | Equalize row widths | Double-click header gap | — |
| [**dawidope/herdr-nav-history**](https://github.com/dawidope/herdr-nav-history) | 1 | Tracks up to 50 focus steps across panes, tabs, spaces, and Files/Changes panels for mouse/key back-forward and a Ctrl+Shift+H search overlay. | Back/forward + history list | Side buttons + keys + list | keys.json + nav-history.json |

**[All 29 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-focus-movement-and-resize-keys)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-pane-focus-movement-and-resize-keys)

### Herdr app dialogs that open a repository or branch as a new space

*18 projects. Dialogs, presets, and menu mods that pick Git repositories, worktrees, or coding agents to launch new spaces.*

| Project | Stars | What it does | Repo & Worktrees | Agent & Model | Default Shortcut |
|---|--:|---|---|---|---|
| [**thomasschafer/kiosk**](https://github.com/thomasschafer/kiosk) | 4 | Fuzzy-finds local Git repos or folders via a Rust binary to open spaces, create branch worktrees on Tab/Enter, and remove checkouts on ctrl+x. | Creates branch & worktree | — | User-bound (e.g. cmd-k) |
| [**Izzy2024/More-Agent-Mod**](https://github.com/Izzy2024/More-Agent-Mod) | 3 | Adds 19 agents from a 25-agent catalog (Goose, Aider, Droid) or custom commands to programs.json via npx, with PATH checks and status bridges. | — | 25-agent catalog + custom | Alt+Shift+A (--with-key) |
| [**cgill27/project-presets**](https://github.com/cgill27/project-presets) | 1 | Scans folders 3 levels deep and .herdr/project-presets.json files to fuzzy-open checkouts or worktrees with preset agents, prompts, and tabs. | Optional (always/ask/never) | Per-project agent & prompt | ctrl-alt-p / cmd-alt-p |
| [**amster93/herdr-agent-menu**](https://github.com/amster93/herdr-agent-menu) | 1 | Replaces the tab bar + menu with agents installed on the active space's machine, adding inline pin/hide editing and dynamic ⌘1–⌘9 shortcuts. | Shipped New worktree… item | Installed only, pin & hide | ⌘1–⌘9, ⌘T, ⌘N (+ menu) |
| [**calebcauthon/herdr-quicktree**](https://github.com/calebcauthon/herdr-quicktree) | 0 | Adds per-folder Spaces sidebar buttons that open a fresh Git worktree (or folder) with a chosen agent, --model flag, and right terminal split. | Fresh worktree (or folder) | Per-button agent + --model | cmd-shift-n |
| [**viko16/herdr-git-repos**](https://github.com/viko16/herdr-git-repos) | 0 | Opens a Cmd+Shift+O overlay listing cached Git repos, worktrees, and submodules (depth-4 scan) to switch to an existing Space or create one. | Opens existing (depth 4) | — | Cmd+Shift+O |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)

### Herdr app docks, floating terminals and command launchers

*21 projects. Floating windows, icon rails, pinned panes, and launchers that run saved commands, tools, and layouts in Herdr.*

| Project | Stars | What it does | UI Form | Commands / Tools | Space Scope |
|---|--:|---|---|---|---|
| [**thuanlm215/herdr-float-space**](https://github.com/thuanlm215/herdr-float-space) | 8 | Toggles a 50%×60% floating window (Ctrl+Shift+Space) holding up to 12 persistent terminal tabs, 5 autosaved notes, and agent toast alerts. | Floating 50%×60% window | ≤12 terminals + 5 notes | Global win; shared notes |
| [**doanhthong/herdr-atd-launcher**](https://github.com/doanhthong/herdr-atd-launcher) | 8 | Opens a ⌘T command palette that fuzzy-searches running agents and launches Claude, Codex, Pi, space commands, global scripts, and folders. | Centered command palette | Agents, space cmds, scripts | Per-space + global |
| [**dendenlarin/herdr-quick-terminal**](https://github.com/dendenlarin/herdr-quick-terminal) | 4 | Toggles a centered global or per-folder herdr-core shell overlay (Ctrl+`) that keeps output, cwd, and input across hides and restarts. | Centered shell overlay | Persistent herdr-core shell | Global or per-folder |
| [**ernestjsf/herdr-pins**](https://github.com/ernestjsf/herdr-pins) | 1 | Pins lazygit, shells, custom starters, or existing terminals in a layout pane that tracks spaces by space > machine > global precedence. | Pinned pane + picker | lazygit, shell, starters | Space > machine > global |
| [**riyhs/herdr-tool-rail**](https://github.com/riyhs/herdr-tool-rail) | 1 | Adds a 40px right icon rail and 2-slot side dock toggling 9 panels, hiding disabled mods, and saving drag-and-drop slots per space. | 40px rail + 2-slot dock | 9 panel toggles | Per-space layout & slots |
| [**JinJieBeWater/herdr-t3-actions**](https://github.com/JinJieBeWater/herdr-t3-actions) | 1 | Adds a top-bar run button and dropdown editor to re-run, add, or edit sh -c commands in new tabs or right/down splits via shared.json. | Top-bar run btn + menu | Editable sh -c commands | Shared; focused or own cwd |
| [**lforato/herdr-workspaces**](https://github.com/lforato/herdr-workspaces) | 1 | Saves, edits, and launches multi-tab, split-pane layouts with per-pane startup commands as projects and profiles in a 1080×85% Cmd+O modal. | 1080×85% modal dialog | Layouts, profiles & cmds | — |

**[All 21 projects →](catalog/03-herdr-app-mods.md#herdr-app-docks-floating-terminals-and-command-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-docks-floating-terminals-and-command-launchers)

### Herdr app agent restart, resume and session restore

*26 projects. Mods and tools that restore agent sessions after restarts, suspend idle agents, or import Herdr TUI workspaces.*

| Project | Stars | What it does | Agents | Resume Mode | Idle Sleep / TUI |
|---|--:|---|---|---|---|
| [**dmazlum/herdr-revive**](https://github.com/dmazlum/herdr-revive) | 28 | Restores sessions with matching models and flags for 8 agents via hooks after restarts, and forks live conversations into adjacent panes. | Claude, Codex, pi (+5) | Auto return; manual fork | — |
| [**Heretikio/herdr-wake**](https://github.com/Heretikio/herdr-wake) | 20 | Starts herdr-core at boot on macOS and Linux to resume sessions, and adds a Sessions panel and CLI to reopen or fork closed sessions. | Claude, Codex/Pi/OpenCode* | Auto at boot + panel/CLI | — |
| [**thuanlm215/herdr-agent-resume**](https://github.com/thuanlm215/herdr-agent-resume) | 13 | Records session IDs via a hook and types resume commands into restored shells for 6 agents using Ctrl+Shift+R or --auto with toast alerts. | Claude, Codex, Pi, Grok +2 | Ctrl+Shift+R or --auto | — |
| [**sodam-ai/SoDam-Herdr-Session-Keeper**](https://github.com/sodam-ai/SoDam-Herdr-Session-Keeper) | 6 | Polls Windows panes every minute to restore Claude Code and Codex via auto-resume or a Ctrl+Shift+R picker, with rollback-safe app updates. | Claude Code, Codex | Auto + Ctrl+Shift+R picker | — |
| [**CiprianSpiridon/herdr-migration**](https://github.com/CiprianSpiridon/herdr-migration) | 4 | Imports Herdr TUI workspaces, tabs, folders, and splits into the Herdr app via a 4-step wizard with backup, verification, and a Resume step. | — | Manual wizard + Resume | TUI import + backup |
| [**plopoyop/herdr-agent-sleep**](https://github.com/plopoyop/herdr-agent-sleep) | 3 | Quits Claude Code and Codex after 5-60 min idle to free memory, lists them in a Sleeping sidebar section, and wakes them on click or 1s focus. | Claude Code, Codex | Click or 1s wake-on-focus | Auto-quit idle (5-60 min) |
| [**fakie-dev/herdr-suspender**](https://github.com/fakie-dev/herdr-suspender) | 3 | Suspends Claude Code and Codex tabs via pill or Alt+Shift+S, adds a Sessions panel showing freed memory, and preserves sleep state on restart. | Claude Code, Codex | Auto running; manual wake | Manual sleep (Alt+Shift+S) |
| [**arhen/herdr-import**](https://github.com/arhen/herdr-import) | 2 | Imports Herdr TUI workspaces from session.json via a Shift+P dialog, resuming pi, Claude Code, and Codex in place while blocking live tabs. | pi, Claude Code, Codex | Manual (Shift+P -> Import) | TUI import (session.json) |

**[All 26 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-restart-resume-and-session-restore)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-agent-restart-resume-and-session-restore)

### Herdr app past-session search and history browsers

*18 projects. Popups and panels that search, browse, and resume earlier coding-agent sessions in the Herdr app.*

| Project | Stars | What it does | Agents | Storage Source | Resume Action |
|---|--:|---|---|---|---|
| [**atuinsh/herdr-atuin-threads**](https://github.com/atuinsh/herdr-atuin-threads) | 38 | Lists Atuin-captured agent threads by repo or all spaces, syncing missing transcripts to resume in a new tab or fork on Shift-click. | Atuin-captured agents | Atuin local sync threads | New tab; Shift-click fork |
| [**inlet/herdr-sessions**](https://github.com/inlet/herdr-sessions) | 16 | Adds a side panel for closed Claude Code, Codex, Grok, OpenCode, and Pi sessions with summaries, costs, and PRs, resuming in original mode. | 5: Claude, Codex, Grok +2 | Transcripts + Claude recaps | New tab (original mode) |
| [**avgvi/herdr-hopback**](https://github.com/avgvi/herdr-hopback) | 8 | Opens a Cmd+Shift+R hopback popup to search titles, messages, and folders, pin or rename sessions, focus or resume tabs, and fork via Ctrl+F. | 6: Claude, Codex, Gemini +3 | hopback (hb) 0.2.0+ index | Focus/new tab; Ctrl+F fork |
| [**chetan/herdr-opencode-panel**](https://github.com/chetan/herdr-opencode-panel) | 2 | Docks a 360px right panel tracking OpenCode 2.x project sessions live over a Bun or Node 22+ bridge to resume in a new tab or start fresh. | OpenCode only | OpenCode 2.x HTTP bridge | New tab or start fresh |
| [**dltmdrbtjd/herdr-session-spotlight**](https://github.com/dltmdrbtjd/herdr-session-spotlight) | 1 | Opens a Cmd+K Spotlight dialog for Claude Code and Codex using SQLite FTS5 with filter chips, operators, and live-pane focus or tab resume. | Claude Code, Codex | SQLite FTS5 (trigram) | Focus pane or new tab |
| [**lucasmen9527/herdr-session-search**](https://github.com/lucasmen9527/herdr-session-search) | 1 | Opens a Cmd+Shift+H SQLite FTS5 trigram popup searching six agents with CJK matching, Tab folder scoping, and live-terminal focus or tab resume. | 6: Claude, Codex, OMP +3 | SQLite FTS5 + JSONL/DBs | Focus terminal or new tab |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-past-session-search-and-history-browsers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-past-session-search-and-history-browsers)

### Herdr app plan-usage gauges in the status bar

*30 projects. Status-bar gauges and panels tracking Claude, Codex, and other plan quotas, reset countdowns, pace, and spend.*

| Project | Stars | What it does | Providers | Metrics | Placement |
|---|--:|---|---|---|---|
| [**nozikov/herdr-usage-limits**](https://github.com/nozikov/herdr-usage-limits) | 16 | Shows 5h/weekly and per-model bars with pace ticks for Claude, Codex, Antigravity, OpenCode, and Pi, plus a context and spend hover panel. | Claude, Codex, OpenCode +2 | 5h/wk, pace, reset, context | Status bar + hover panel |
| [**dev-gvs/herdr-claude-usage**](https://github.com/dev-gvs/herdr-claude-usage) | 3 | Displays 5h and weekly Claude meters with pace fills and a reset popup, querying api.anthropic.com via local Claude credentials JSON. | Claude Code | 5h/wk, pace fill, resets | Status bar + click popup |
| [**werlang/herdr-usage-status**](https://github.com/werlang/herdr-usage-status) | 3 | Shows one 28px gauge turning yellow at 70%+ and red at 90%+ for the fullest of 5 providers, plus a panel to redeem banked Codex resets. | Claude, Codex, Copilot +2 | 5h/7d/mo, % left, resets | Bottom 28px bar + panel |
| [**goul4rt/herdr-costusage**](https://github.com/goul4rt/herdr-costusage) | 3 | Tracks multi-account quotas and $USD costs for 9 providers via a 28px bar and costusage layout with a 35d heatmap and CPU/RAM/port popover. | Claude, Codex, Cursor +6 | Quotas, $USD, 35d heatmap | 28px bar + 840x616 popover |
| [**shentry/herdr-line**](https://github.com/shentry/herdr-line) | 2 | Collects quotas, cache timers, TTFT, git, and cost passively across 7 agents from local logs and DBs, with 6 presets and a visual configurator. | Claude, Codex, Devin, Pi +3 | 5h/7d, cost, cache, context | 28-48px bar + configurator |
| [**Abrahamism/herdr-opencode-go-usage**](https://github.com/Abrahamism/herdr-opencode-go-usage) | 1 | Shows monochrome OpenCode Go and Claude 5h usage in a bottom bar, opening a 440x460 dialog with weekly/monthly windows and Claude $ spent. | OpenCode Go, Claude Code | 5h/wk/mo, $ spent, resets | Bottom bar + 440x460 dialog |
| [**illegalstudio/herdr-lazyagent**](https://github.com/illegalstudio/herdr-lazyagent) | 1 | Reads Claude, Codex, Grok, Kimi Code, and Cursor from lazyagent (>= 0.15), showing max % in a 220x28 block and pace in a 560x610 panel. | Claude, Codex, Grok +2 | Max used %, pace, resets | Right 28px + 560x610 panel |
| [**berkeatac/herdr-usage-bar**](https://github.com/berkeatac/herdr-usage-bar) | 1 | Shows Codex, Claude, and Cursor usage plus credits on the left bar, with countdown toggles and a picker that stops polling hidden providers. | Codex, Claude, Cursor | Current/wk, cycle, credits | Left bar + provider popups |

**[All 30 projects →](catalog/03-herdr-app-mods.md#herdr-app-plan-usage-gauges-in-the-status-bar)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-plan-usage-gauges-in-the-status-bar)

### Herdr app per-provider quota and rate-limit panels

*35 projects. Panels, popups, and sidebar blocks monitor per-provider quota windows, reset countdowns, and gateway limits.*

| Project | Stars | What it does | Providers | UI Placement | Data Source |
|---|--:|---|---|---|---|
| [**dorokuma/herdr-magpie**](https://github.com/dorokuma/herdr-magpie) | 4 | Visualizes Magpie LLM gateway routing, multi-account quotas, cache hit rates, and tok/s with flow themes, account masking, and an offline demo. | Via Magpie (87 icons) | Layout, panel & Routing tab | Magpie traces + offline demo |
| [**adamentwistle/limit-runway · herdr**](https://github.com/adamentwistle/limit-runway/tree/main/herdr) | 3 | Plots Claude Code and Codex limits as aircraft on a reset-horizon runway, shows first-out times, and pauses or resumes agents via runway CLI. | Claude Code, Codex | Side panel (320px+) to tab | runway CLI |
| [**Delemangi/sandglass**](https://github.com/Delemangi/sandglass) | 3 | Tracks remaining quotas, pace bars, and countdowns for Claude, Codex, Copilot, Cursor, OpenCode Go, and Antigravity using existing CLI logins. | 6 (Claude, Codex, Copilot+) | Right-side panel or dialog | Local CLI logins -> APIs |
| [**0xRowdy/herdr-cliproxy**](https://github.com/0xRowdy/herdr-cliproxy) | 2 | Monitors a CLIProxyAPI v8+ server in two floating windows showing health, throughput, Anthropic/OpenAI/xAI quotas, logs, and account actions. | Anthropic, OpenAI, xAI | 2 floating (Ctrl+Shift+X) | CLIProxyAPI /v8/management |
| [**iyk2h/herdr-remaining**](https://github.com/iyk2h/herdr-remaining) | 2 | Shows Claude Code and Codex limits, countdowns, and Codex reset tickets with Bars/Rings styles, multi-account ordering/pausing, and 5m refresh. | Claude Code, Codex | Sidebar (132px, min 112px) | CLI logins & Codex RPC (5m) |
| [**gabriel-mend/herdr-claude-plan-usage**](https://github.com/gabriel-mend/herdr-claude-plan-usage) | 2 | Displays collapsible 5h and 7d Claude Pro/Max usage bars and countdowns via a Claude Code status-line hook, pairing with herdr-claude-accounts. | Claude Pro/Max | Collapsible sidebar (42px+) | Claude status-line hook |
| [**cunderw/herdr-claude-usage**](https://github.com/cunderw/herdr-claude-usage) | 1 | Tracks 5h, weekly, and per-model Claude usage from ~/.claude JSONL logs with run-out forecasts, a 7-day cost chart, and top-spender interrupt. | Claude Code | Popup & panel (ctrl-b u/y) | ~/.claude JSONL transcripts |
| [**AlonsoSG0/herdr-opencode-usage**](https://github.com/AlonsoSG0/herdr-opencode-usage) | 1 | Monitors OpenCode Go 5h/wk/mo bars, month-end projections, 30-day spend, and Zen balance with native alerts via opencode.db credentials. | OpenCode Go, Zen | Floating window (232x236px) | opencode.db + Go endpoint |
| [**sjennings/herdr-quota**](https://github.com/sjennings/herdr-quota) | 1 | Displays quota-axi reports for 11+ providers with tightest window, burn pace, and countdown on a timer, folding expired or unconfigured lines. | 11+ (Claude, Codex, +) | Pane, tab, or 34px bar | Timer via quota-axi CLI |

**[All 35 projects →](catalog/03-herdr-app-mods.md#herdr-app-per-provider-quota-and-rate-limit-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-per-provider-quota-and-rate-limit-panels)

### Herdr app multi-account switchers and profile launchers

*9 projects. Herdr mods switch between Claude Code or Codex accounts and launch isolated sessions from panels, chips, or dialogs.*

| Project | Stars | What it does | Agents | Isolation | Quick Switch UI |
|---|--:|---|---|---|---|
| [**maskshell/herdr-provider-menu**](https://github.com/maskshell/herdr-provider-menu) | 2 | Opens Claude Code and Codex terminals using cc-switch SQLite provider IDs via a 280px panel or + menu and copies sessions to remote machines. | Claude Code, Codex | cc-switch provider ID | + submenu & 280px panel |
| [**gabriel-mend/herdr-claude-accounts**](https://github.com/gabriel-mend/herdr-claude-accounts) | 2 | Adds a Claude Code Accounts sidebar with initial avatars and top-bar badge to run claude auth login, open agents, or remove profiles. | Claude Code | CLAUDE_CONFIG_DIR folders | Sidebar & top-bar badge |
| [**hdoria/herdr-cc-accounts**](https://github.com/hdoria/herdr-cc-accounts) | 1 | Adds a tab-bar button and 360px side panel grouping Claude Code accounts by status to track panes, fork sessions, and remove Keychain logins. | Claude Code | CLAUDE_CONFIG_DIR folders | Tab-bar & 360px side panel |
| [**MrBullet/herdr-accounts**](https://github.com/MrBullet/herdr-accounts) | 0 | Opens Codex and Claude Code panes from 0700 profiles via a 560px dialog or Python CLI and polls usage limit bars and Codex reset credits. | Codex, Claude Code | 0700 profile directories | 560px dialog & sidebar row |
| [**saefty/herdr-corgi-accounts**](https://github.com/saefty/herdr-corgi-accounts) | 0 | Maps spaces and worktrees to Claude Code accounts by folder or Git remote rules, adding sidebar filter chips and shared state for Corgi mods. | Claude Code | Per-space CLAUDE_CONFIG_DIR | Sidebar filter chips |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-account-switchers-and-profile-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-multi-account-switchers-and-profile-launchers)

### Herdr app token, cost and context usage dashboards

*28 projects. Herdr app dashboards, overlays, and panels that track agent tokens, cost, prompt-cache status, and context usage.*

| Project | Stars | What it does | Agents | Metrics | UI & Visuals |
|---|--:|---|---|---|---|
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 89 | Tracks local tokens, cached counts, streaks, and model rankings for Pi, Codex, Claude Code, OpenCode, and Antigravity across Herdr machines. | Pi, Codex, Claude, AGY, +1 | Tokens, cached, streaks | Stacked chart, heatmap |
| [**coldtatooine/brutal-metrics**](https://github.com/coldtatooine/brutal-metrics) | 12 | Adds a brutalist Herdr layout with 24-segment context bars, cache hits, Codex plan use, live hc flow, pixel avatars, and /COMPACT or /CLEAR. | Claude, Codex (+subagents) | Tokens, cache, ctx %, plan | 24-seg bar, hc flow, layout |
| [**namastex888/worthit**](https://github.com/namastex888/worthit) | 3 | Prices local Claude Code, Codex, and Antigravity logs at API rates in a CLI and Herdr dialog to track weekly plan value and cost per merged PR. | Claude, Codex, Antigravity | Tokens, API USD, allowance | CLI, dialog, share card |
| [**adamentwistle/herdr-wrapped**](https://github.com/adamentwistle/herdr-wrapped) | 2 | Opens a 940x680 macOS Herdr overlay (ctrl-shift-g) turning Claude Code transcripts into a PNG of cost, busiest day, peak agents, and wait time. | Claude Code | Tokens, cost, tools, wait | 940x680 PNG overlay card |
| [**gabriel-mend/herdr-claude-context**](https://github.com/gabriel-mend/herdr-claude-context) | 2 | Adds a collapsible Context sidebar for Claude Code with 60%/85% threshold bars, space names, account profiles, click-to-focus, and /compact. | Claude Code | Tokens, context % fill | Sidebar 60%/85% ctx bars |
| [**e-kotov/herdr-cache-hit**](https://github.com/e-kotov/herdr-cache-hit) | 1 | Tracks prompt-cache alarm, active, and cold countdowns across Codex, AGY, Claude Code, and OpenCode in Herdr TUI and an experimental app mod. | Codex, AGY, Claude, OpenCode | Cache hit/expiry, tokens | TUI + app mod cache HUD |
| [**jgrecoarroyo/herdr-claude-session**](https://github.com/jgrecoarroyo/herdr-claude-session) | 1 | Adds Usage and Session sidebar sections plus a query timeline for the focused Claude Code terminal, tracking 5h/7d limits, cost, and tools. | Claude Code | Tokens, cost, ctx, 5h/7d | Sidebar, 7d bar, timeline |
| [**Gauravkalia/agent-session-health**](https://github.com/Gauravkalia/agent-session-health) | 1 | Monitors Claude Code cache warmth, TTL countdowns, burn rate, and prompts left before auto-compaction in a Herdr panel, status line, and JSON. | Claude Code | Cache TTL, cost, ctx, burn | Panel, statusline, JSON |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-token-cost-and-context-usage-dashboards)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-token-cost-and-context-usage-dashboards)

### Herdr app machine vitals and resource monitors

*18 projects. Panels, status bars, and popups tracking CPU, memory, GPU, disk, and network load across local or remote machines.*

| Project | Stars | What it does | UI Placement | Multi-Host / SSH | OS Support |
|---|--:|---|---|---|---|
| [**mrolafsson/herdr-vitals**](https://github.com/mrolafsson/herdr-vitals) | 8 | Monitors per-core CPU, memory, swap, GPU, disk, and network in Go over agentless SSH with a live equalizer, 24h graphs, and threshold alerts. | Window, pane & TUI popup | Multi-host SSH (no daemon) | macOS, Linux |
| [**riyhs/herdr-bottom-bar-stats**](https://github.com/riyhs/herdr-bottom-bar-stats) | 2 | Displays active-space host CPU, memory, disk (2s), and ping (5s) numerically in a 28px bar with fixed amber and red thresholds. | 28px bottom status bar | Active space remote hosts | macOS, Linux, Windows |
| [**ananjaemin/herdr-health-watch**](https://github.com/ananjaemin/herdr-health-watch) | 2 | Watches CPU, memory pressure, swap growth, disk, and processes via Vitals 0.3.1 in a 4-tab dialog with alerts, exclusions, and 4 UI languages. | Panel & 780x680 dialog | Selector (untested Linux) | macOS (Linux probe, no Win) |
| [**FoxCreate/herdr-vitals-windows**](https://github.com/FoxCreate/herdr-vitals-windows) | 1 | Ports herdr-vitals to Windows 10/11 using a 2s PowerShell sampler and 4s nvidia-smi GPU polling in a floating window or docked side panel. | Floating window & side panel | Win + connected macOS/Linux | Windows 10/11 (+macOS/Linux) |
| [**bryan-duarte/herdwatch**](https://github.com/bryan-duarte/herdwatch) | 1 | Runs a btop-style SSH console tracking CPU, memory, GPU, disk, Docker, ports, Git worktrees, and Claude Code/Codex agent states. | Side panel & tab pill | Multi-host SSH (no daemon) | macOS, Linux |
| [**jeffarese/herdr-stats-mod**](https://github.com/jeffarese/herdr-stats-mod) | 1 | Tracks macOS P/E cores, memory, GPU, disk, network, battery, fans, and SMC/HID temps while attributing usage to Herdr terminals and agents. | Sidebar, bar, drawer, dialog | Local machine only | macOS |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-machine-vitals-and-resource-monitors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-machine-vitals-and-resource-monitors)

### Herdr app live diagrams of agents and their helpers

*17 projects. Herdr app panels, overlays, and sidebar views that show agents, subagents, and helpers as live trees, diagrams, or lists.*

| Project | Stars | What it does | Diagram Type | Detection | Agents |
|---|--:|---|---|---|---|
| [**MarcozVD/herdr-agent-flow**](https://github.com/MarcozVD/herdr-agent-flow) | 11 | Plots space agents, in-process subagents, and sibling edges across 5 Map modes or a Timeline with lit active paths and running/finished bars. | Map (5 modes) & Timeline | hc run + in-proc subagents | Claude, opencode, Codex, omp |
| [**LeaveMyYard/herdr-panorama**](https://github.com/LeaveMyYard/herdr-panorama) | 3 | Renders Claude and Codex transcripts as an Argo-style graph in a Python/Rust TUI and Herdr sidebar/graph mods with spinners and blinking edges. | Argo graph, sidebar & TUI | Claude/Codex transcripts | Claude Code, Codex |
| [**adamentwistle/herdr-herd**](https://github.com/adamentwistle/herdr-herd) | 2 | Tracks Claude Code session workers in a Herd panel with a radial orbit map, 30-minute history rows, red alert cards, and a tab badge. | Radial orbit + 30m rows | Focused Claude Code workers | Claude Code |
| [**fedorovvvv/herdr-omp-progress**](https://github.com/fedorovvvv/herdr-omp-progress) | 2 | Displays space-grouped Agents sidebar rows with subagent counts, todo/task progress bars, and mission chips via four omp hc-label extensions. | Space-grouped sidebar list | omp extensions via hc label | Oh My Pi (omp) |
| [**sanshansss/herdr-routing-layout**](https://github.com/sanshansss/herdr-routing-layout) | 2 | Animates live Magpie agent-to-model JSONL streams and context-window breakdowns in a toggleable Routing panel while keeping Skillshare. | Routing flow + context view | Magpie routing JSONL logs | Magpie |
| [**jenthous/herdr-app-agent-map**](https://github.com/jenthous/herdr-app-agent-map) | 1 | Launches a ⌘G multi-host board overlay mapping hc sessions to sub-agents with terminal previews, wait timers, and click/Enter focus jumps. | ⌘G multi-host board + tree | hc tree + hc parent links | Herdr agents & shells (hc) |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-live-diagrams-of-agents-and-their-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-live-diagrams-of-agents-and-their-helpers)

### Herdr app chat views for agent terminals

*16 projects. Herdr app mods that turn coding-agent terminals into chat interfaces with tool cards, side panes, or reply composers.*

| Project | Stars | What it does | Agents | Input & Steering | Terminal Toggle |
|---|--:|---|---|---|---|
| [**ChmaraX/herdr-chat**](https://github.com/ChmaraX/herdr-chat) | 37 | Streams Pi, Claude, Codex, and Antigravity sessions into chat with zoomable Mermaid diagrams, diff/exit-code cards, and key-driven approvals. | Pi, Claude, Codex, Agy | Enter steer, ⌥Enter queue | /tui & Continue as chat |
| [**naruse/herdr-chat**](https://github.com/naruse/herdr-chat) | 8 | Reads Claude Code and Codex session logs into markdown chat with folded tool calls, images, side chats, and clickable permission buttons. | Claude Code, Codex | Queue, side chat, file drop | One-click or split terminal |
| [**AIPIXZ/herdr-chat-plus**](https://github.com/AIPIXZ/herdr-chat-plus) | 6 | Renders Claude, Codex, and Antigravity chat with a file/diff sidebar, zoomable images, multi-route SSH switching, and Catppuccin themes. | Claude, Codex, Antigravity | Queue, instant send, retry | Chat / TUI view switcher |
| [**tackcrypto1031/tackbear-herdr-mod**](https://github.com/tackcrypto1031/tackbear-herdr-mod) | 4 | Adds a composer-only card under terminals with per-terminal drafts, Windows 11 PowerShell file paths, and model/reasoning switching. | Claude Code, Codex, Grok | Composer, /model & /effort | Esc or Ctrl+Shift+L layout |
| [**adamentwistle/herdr-claude-chat**](https://github.com/adamentwistle/herdr-claude-chat) | 3 | Toggles a Claude Code tab into chat with user bubbles, formatted replies, expandable tool lines, copyable code cards, and permission prompts. | Claude Code | Footer box, permission cards | Tab icon or ctrl-shift-j |
| [**ryanrozich/herdr-agent-threads**](https://github.com/ryanrozich/herdr-agent-threads) | 3 | Displays transcripts for Claude, Codex, OpenCode, Pi, Cursor, and Antigravity in a side pane with bubbles, subagents, Mermaid, and Turn cards. | 6 (Claude, Codex, Pi, +3) | Read-only (q quotes reply) | Side pane (Cmd-Shift-T) |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-chat-views-for-agent-terminals)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-chat-views-for-agent-terminals)

### Herdr app prompt history, turn summaries and agent timelines

*12 projects. Panels and overlays that map agent plans, jump to sent prompts, format conversation logs, or replay past runs.*

| Project | Stars | What it does | Views | Agents | Data Source |
|---|--:|---|---|---|---|
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,084 | Maps PLAN.md tasks and Git worktrees on a read-only dot-grid canvas beside Herdr terminals with agent cards, recent files, and live statuses. | Project map & task trail | Claude Code, Cursor | PLAN.md, Git worktrees |
| [**dendenlarin/herdr-agent-plans**](https://github.com/dendenlarin/herdr-agent-plans) | 11 | Tracks approved Claude Code and Codex plan stages in a per-space panel using agent hooks, manual stage toggles, and plan clearing. | Plan stages panel | Claude Code, Codex | Hooks (per-terminal JSON) |
| [**adamentwistle/herdr-timelapse**](https://github.com/adamentwistle/herdr-timelapse) | 2 | Replays Claude Code runs at 30s, 60s, or 2m in a draggable timeline overlay with agent states, tool sparks, idle compression, and HTML export. | Replay overlay, tool sparks | Claude Code | Claude Code transcripts |
| [**doominkim/herdr-prompt-jump**](https://github.com/doominkim/herdr-prompt-jump) | 1 | Lists user prompts oldest-first in a side panel with multi-word search, reply hover previews, and click or Cmd-Shift-Up/Down terminal jumps. | Prompt list, reply preview | Claude Code, Codex, omp | Sessions + terminal screen |
| [**doanhthong/herdr-atd-convo-readmode**](https://github.com/doanhthong/herdr-atd-convo-readmode) | 1 | Renders conversations as Markdown in an overlay or docked sidebar with a click-to-jump prompt TOC, collapsed tool logs, and clipboard reflow. | Prompt TOC, Markdown, tools | Claude Code, any terminal | Session, hc read, clipboard |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-prompt-history-turn-summaries-and-agent-timelines)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-prompt-history-turn-summaries-and-agent-timelines)

### Herdr app Git sidebar for staging, stashing and branch switching

*32 projects. Sidebars and lazygit launchers for reviewing diffs, staging, committing, stashing, and switching branches in Herdr.*

| Project | Stars | What it does | VCS & Remotes | Diff Preview | UI & Engine |
|---|--:|---|---|---|---|
| [**XicuM/smart-git**](https://github.com/XicuM/smart-git) | 22 | Replaces Changes with a lazygit-style card covering files, worktrees, submodules, conflict links, interactive rebase, bisect, and reflog undo. | Stash, rebase; pull/remotes | Side/unified; line stage | Native JS (lazygit UI) |
| [**LaiqianDS/herdr-mods**](https://github.com/LaiqianDS/herdr-mods) | 11 | Adds a theme-aware VS Code-style Git sidebar with a commit graph, branch switching, diffs, and a bundled Material Icon Theme file-icons mod. | Stage, commit, branch switch | Diffs (hunk/line unspec.) | Native JS (VS Code UI) |
| [**sangit0/herdr-code-review**](https://github.com/sangit0/herdr-code-review) | 9 | Replaces Changes with a VS Code-style panel adding ↑/↓ push/pull, multibuffer diffs, and inline review comments routed to idle Herdr agents. | Stage, branch; push/pull ↑↓ | Tabbed/split; line comments | Native JS (VS Code UI) |
| [**aBER0724/herdr-git-changes**](https://github.com/aBER0724/herdr-git-changes) | 6 | Replaces Changes with a Zed-style Changes/History panel adding folder checkbox staging, amend, stash, commit graph, and push/pull/publish. | Stage/stash/amend; pull/push | 1/2-col diff in main area | Native JS (Zed UI) |
| [**JeHwanYoo/herdr-git-mods**](https://github.com/JeHwanYoo/herdr-git-mods) | 3 | Opens a ⌘G TypeScript right pane with 5 tabs, Workspaces box, Fetch/Pull/Push/Stash toolbar, interactive rebase, lane graph, and blame. | Stash/rebase+fetch/pull/push | Side-by-side Before/After | Native TS (right pane) |
| [**o101k/herdr-lazygit**](https://github.com/o101k/herdr-lazygit) | 2 | Adds a top-bar Lazygit toggle next to Files/Changes for persistent per-space and remote-space lazygit panels with saved per-space open state. | Full lazygit TUI; TUI sync | Lazygit TUI diff pane | Lazygit CLI (right panel) |
| [**arvi/herdr-mod-git-in-changes**](https://github.com/arvi/herdr-mod-git-in-changes) | 2 | Replaces Changes with a cmd-shift-g lazygit-keybound sidebar adding hunk staging, commit graph, GitHub/GitLab PRs, and L lazygit launch. | Commit, branch, push, PRs | Side-by-side; hunk staging | Native JS + lazygit (L) |
| [**wkruan/herdr-app-perforce**](https://github.com/wkruan/herdr-app-perforce) | 1 | Adds a read-only P4V-style Perforce sidebar next to Changes showing pending changelists, status flags, +/- counts, and have-revision diffs. | Read-only P4 changelists | Vs have rev; inline/wide | Native JS (p4 CLI, r/o) |

**[All 32 projects →](catalog/03-herdr-app-mods.md#herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)

### Herdr app branch-graph overlays with merge and rebase actions

*9 projects. Herdr panels and overlays for commit or change graphs, diff inspection, and merge, rebase, or history actions.*

| Project | Stars | What it does | History Actions | Diff Inspection | UI Surface |
|---|--:|---|---|---|---|
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 56 | Draws colored branch lanes, a HEAD ring, and a WIP row with revert/reset menus, remote/branch toggles, and Manygit multi-repo switching. | Merge, rebase, cherry-pick | Details drawer & file diff | Focused side panel |
| [**TomiXRM/git-grapher**](https://github.com/TomiXRM/git-grapher) | 4 | Plots colored commit lanes with worktree WIP and stash rows, toolbar staging, and commit-message generation for Herdr, Claude Code, and Codex. | Pull, push, stash, commit | Split diff & file history | Tab or split pane |
| [**kaishin/herdr-git-mod**](https://github.com/kaishin/herdr-git-mod) | 0 | Draws commit lanes and GitHub PRs with CI checks, review verdicts, and read-only threads, confirming switches, FF pulls, and gh PR checkouts. | FF pull, push, PR checkout | Summary; Codewalker diff | Native panel or window |
| [**dhoaibao/herdr-mods · git-panel**](https://github.com/dhoaibao/herdr-mods/tree/main/git-panel) | 0 | Launches a ctrl-shift-g graph overlay with reflog and stash views, commit search, PR/ref filters, ahead/behind pills, and detached checkout. | Cherry-pick, PR merge, abort | Commit diff & PR files | 1200x900 modal overlay |
| [**andreabedini/herdr-jj**](https://github.com/andreabedini/herdr-jj) | 0 | Renders a Jujutsu change graph with working-copy/conflict indicators, bookmarks, workspace tabs, revsets.log filters, and jj git fetch/push. | Commit, drag-reshape, undo | Inline diff & +/- files | Pane, tab, or dialog |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)

### Herdr app code-review panes with inline comments and threads

*33 projects. Herdr panes show agent diffs, walkthroughs, or outputs with inline comments and threads, then send feedback to agents.*

| Project | Stars | What it does | Review UX | Diff & Scope | Send-Back Flow |
|---|--:|---|---|---|---|
| [**iampedii/herdr-redline**](https://github.com/iampedii/herdr-redline) | 40 | Checks out GitHub PRs and GitLab MRs into worktrees beside an agent pane with pipeline dots, inline comments, PR/MR threads, and AI findings. | Comments, threads, findings | PR/MR diffs (worktree) | Side-by-side pane; Ask AI |
| [**vytasgavelis/herdr-reviewer**](https://github.com/vytasgavelis/herdr-reviewer) | 17 | Replaces Herdr's Changes panel with syntax-colored diffs, folded context, full-file toggle, and four scopes, sending inline drafts to agents. | Line/range/hunk/file drafts | Hunk/full-file; 4 scopes | Builds msg -> send dialog |
| [**jakub-tucek/herdr-annotator**](https://github.com/jakub-tucek/herdr-annotator) | 11 | Reviews local and SSH worktrees in unified or split diffs, sending inline comments, questions, and GitHub PR threads to the source agent. | Comments, GitHub PR threads | Unified & Split; 3 scopes | Review/ask to source agent |
| [**dmazlum/herdr-walkthrough**](https://github.com/dmazlum/herdr-walkthrough) | 11 | Generates ordered diff walkthroughs, Recap blueprints, and Contracts pages via Claude Code or pi CLI, with Codex and OpenCode turn support. | Walkthrough (no comments) | Step-grouped; Last turn | — |
| [**jobace78/herdr-hunk-pane**](https://github.com/jobace78/herdr-hunk-pane) | 4 | Opens an auto-reloading hunk.dev pane for uncommitted multi-repo diffs, sending notes via hunk-pane to Claude Code/Codex for threaded replies. | Hunk pane notes & threads | Uncommitted (hunk.dev) | Notes to repo-adding agent |
| [**Mantiq-com/herdr-commit-review**](https://github.com/Mantiq-com/herdr-commit-review) | 3 | Opens a wide reader pane with Viewed ticks and line threads preserved across rebases, plus a bundled herdr-review CLI for agent replies. | Line threads, Viewed ticks | Branch, commits, working | Batch msg + herdr-review CLI |
| [**rgonek/Juhas**](https://github.com/rgonek/Juhas) | 3 | Switches across local and VS Code workspace repos in unified or split view, batching multi-commit line/range/file comments for a selected agent. | Line, range & file drafts | Unified & Split; 3 scopes | Editable/copyable batch msg |
| [**yycholla/herdr-easel-mod**](https://github.com/yycholla/herdr-easel-mod) | 2 | Renders GPUI artifact previews with versions, source view, element marks, drawing, and chat via a Rust helper and gpui-artifacts-mcp server. | Element marks, draw, chat | Artifact versions & source | In-pane chat & MCP socket |
| [**chandrasekharan98/herdr-ez-annotate**](https://github.com/chandrasekharan98/herdr-ez-annotate) | 2 | Shows a pointer bar on terminal output to mark lines as looks good, comment, or delete, saving Annotate sidebar cards to send or copy. | Terminal line tags & cards | — | Compact msg to pane or copy |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-code-review-panes-with-inline-comments-and-threads)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-code-review-panes-with-inline-comments-and-threads)

### Herdr app Plannotator, Roborev and plan-review panes

*7 projects. Herdr mods that surface Plannotator reviews, inbox threads, and Roborev job queues in panes beside your agent.*

| Project | Stars | What it does | Bridged Tool | Reviewed Items | Agent Roundtrip |
|---|--:|---|---|---|---|
| [**iuliansafta/herdr-plannotator**](https://github.com/iuliansafta/herdr-plannotator) | 1 | Redirects PLANNOTATOR_BROWSER sessions into a right, down, or tab pane to annotate plans, Markdown, and diffs and send HTTP feedback. | Plannotator CLI & HTTP API | Plans, Markdown, code diffs | HTTP API approve & feedback |
| [**atayarani/herdr-plannotator-inbox**](https://github.com/atayarani/herdr-plannotator-inbox) | 0 | Polls Plannotator Inbox on 127.0.0.1 every 3s into a side panel (⌘⇧I) with status-bar counts to answer choice/text cards and reply. | Plannotator Inbox 127.0.0.1 | Threads & question cards | Card choices & Inbox reply |
| [**gadenbuie/herdr-mod-plannotator**](https://github.com/gadenbuie/herdr-mod-plannotator) | 0 | Adds a tab beside Files & Changes to answer Inbox threads, mark todos, inspect attachments, and paste annotation feedback into the terminal. | Plannotator Inbox & CLI | Threads, todos, attachments | Replies, todos, copy/paste |
| [**gadenbuie/herdr-mod-roborev**](https://github.com/gadenbuie/herdr-mod-roborev) | 0 | Tracks roborev job trees and findings for git worktrees in a tab-host tab beside Files & Changes, polling every 10s with cancel/rerun. | roborev CLI & daemon | Review job queue & findings | Cancel / rerun review jobs |

**[All 7 projects →](catalog/03-herdr-app-mods.md#herdr-app-plannotator-roborev-and-plan-review-panes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-plannotator-roborev-and-plan-review-panes)

### Herdr app GitHub and GitLab pull request panels

*38 projects. Panels, status strips, and tabs that track GitHub pull requests and GitLab merge requests with CI, diffs, and actions.*

| Project | Stars | What it does | CI & Checks | Reviews & Diffs | Quick Actions |
|---|--:|---|---|---|---|
| [**jjangsky/herdr-pr-flow**](https://github.com/jjangsky/herdr-pr-flow) | 11 | Tracks GitHub PRs for active Herdr agent and worktree branches via gh with CI, post-merge Actions steps, linked issues, and diff-line comments. | CI + post-merge Actions | Review state, diff comments | Opt. merge, open diff/issue |
| [**ashrodan/ship-it**](https://github.com/ashrodan/ship-it) | 4 | Pins a GitHub status strip under the tab bar with uncommitted and main diffs, commits, review threads, PR filters, and worktree checkout. | Pass/fail/running + detail | Threads, branch/HEAD diffs | Create/merge PR, worktree |
| [**noah4520/herdr-pr-list**](https://github.com/noah4520/herdr-pr-list) | 4 | Adds a read-only GitHub PR panel and tab-bar button via gh CLI for the focused branch PR, 20 open or review PRs, and 2-30 min auto-refresh. | Per-PR checks + conflicts | Review state (read-only) | Open in browser (read-only) |
| [**rafael-adcp/herdr-personal-cockpit**](https://github.com/rafael-adcp/herdr-personal-cockpit) | 3 | Splits cross-repo GitHub PRs into collapsible left and right sidebars with status groups, optional Jira, Kraken Tasks, and Routines. | Build state + CI checks | Unresolved threads, PR size | — |
| [**lw396/herdr-plugin-github**](https://github.com/lw396/herdr-plugin-github) | 2 | Opens current-repo GitHub issues and PRs from a side panel into native tabs via per-host gh CLI with file trees, unified diffs, and discussions. | Checks & commit statuses | Discussions, unified diffs | Comment, close, ready, merge |
| [**rem-aster/herdr-gitlab**](https://github.com/rem-aster/herdr-gitlab) | 2 | Connects GitLab MRs, issues, and pipelines in a side panel via glab CLI with job logs, inline approve/merge, diffs, and worktree agent launch. | Pipelines, job logs, retry | Reply/resolve threads, diffs | Worktree+agent, merge, open |
| [**NikosTsompanides/herdr-pr-reviews**](https://github.com/NikosTsompanides/herdr-pr-reviews) | 2 | Lists GitHub review-requested PRs with a BOTS section, checks PRs and forks into worktrees, and runs Claude Code with custom prompts. | — | +/− line counts only | Worktree+agent, open GitHub |
| [**jeffarese/herdr-prs**](https://github.com/jeffarese/herdr-prs) | 2 | Groups cross-repo GitHub PRs in a right sidebar by CI state with repo tabs, search, status filters, size badges, avatars, and check squares. | CI groups + check squares | Review status + size badges | — |
| [**NazzarenoGiannelli/herdr-roundup**](https://github.com/NazzarenoGiannelli/herdr-roundup) | 1 | Aggregates GitHub PRs and issues for picked users and orgs via gh CLI with 5 status groups, threads, blocking checks, and two-click merge. | Check list + blocker names | Conversation + post comment | Copy, open, update, merge |

**[All 38 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-and-gitlab-pull-request-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-github-and-gitlab-pull-request-panels)

### Herdr app worktree setup and per-worktree helpers

*16 projects. Herdr mods to create and track Git worktrees, copy ignored files, run setup scripts, and launch spaces or agents.*

| Project | Stars | What it does | Worktree UX | Copy & Setup | Launch & Cleanup |
|---|--:|---|---|---|---|
| [**BowgartField/herdr-layout-worktree-bootstrap**](https://github.com/BowgartField/herdr-layout-worktree-bootstrap) | 2 | Copies ignored files via .herdr/worktree-copy.list, runs POSIX sh setup and teardown hooks, and gates the first tab with sidebar progress. | Sidebar spinner & progress | .herdr/ copy + setup JSON | Gates tab; teardown hooks |
| [**saefty/herdr-corgi-worktrees**](https://github.com/saefty/herdr-corgi-worktrees) | 1 | Monitors worktrees in a read-only panel with branch-lane trees, merged-branch flags, and links to spaces, VS Code, Cursor, Zed, or IntelliJ. | Read-only panel (no create) | — | Space/IDE; flags merged |
| [**SentioLabs/herdr-wt**](https://github.com/SentioLabs/herdr-wt) | 1 | Wraps worktrunk in a ⌘⇧G dialog to create, open, and batch-remove local or remote worktrees with path templates and --yes hooks. | ⌘⇧G worktrunk (wt) dialog | wt hooks (auto --yes) | Local/remote; batch remove |
| [**radiosilence/grove**](https://github.com/radiosilence/grove) | 0 | Searches worktrees, PRs, issues, and zoxide folders to open spaces preserving mise/direnv config, start issue agents, and remove via double ⌃X. | 4-tab WT/PR/Issue/Folder | — | Space+agent; ⌃X x2 removes |
| [**geooff/herdr-one-agent-one-worktree**](https://github.com/geooff/herdr-one-agent-one-worktree) | 0 | Launches Claude Code, Codex, or Gemini in a new worktree space via cmd-shift-n, with image/PDF attachments, .superset setup, and PR renaming. | cmd-shift-n agent dialog | Attachments + .superset | New space + agent; — |
| [**madwire/herdr-worktreeinclude**](https://github.com/madwire/herdr-worktreeinclude) | 0 | Installs a post-checkout hook and cmd-alt-i window to copy .worktreeinclude ignored files without overwrites for Herdr, Claude Code, or git. | Hook + cmd-alt-i window | .worktreeinclude copy hook | — |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-worktree-setup-and-per-worktree-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-worktree-setup-and-per-worktree-helpers)

### Herdr app file explorers and Files panel upgrades

*31 projects. Replace or extend the Herdr Files panel with trees, tabs, previews, git marks, SSH transfers, line wrap, and context menus.*

| Project | Stars | What it does | Views & Previews | Git & Context Menu | File Ops & Remote |
|---|--:|---|---|---|---|
| [**Srv-02/herdr-filerpro**](https://github.com/Srv-02/herdr-filerpro) | 13 | Follows local or SSH folders in dual trees with FS events, in-place editing, Mac-SSH file transfers, and Markdown/Mermaid/PDF/HTML previews. | 2 trees; MD/Mermaid/PDF/img | M/A/U/D; row & folder menus | Local/SSH transfer & rename |
| [**werlang/herdr-file-editor**](https://github.com/werlang/herdr-file-editor) | 6 | Replaces the Files panel with a tabbed code editor adding minimap, repo search, split panes, and MD/CSV/Excel/SVG/zoomable image previews. | Tabs, split; MD/CSV/XLS/SVG | A/M/D/U; open/pane/ren/del | Rename & delete (no upload) |
| [**vladimiryakimenko/herdr-files-transfer**](https://github.com/vladimiryakimenko/herdr-files-transfer) | 3 | Replaces the Files panel with 1,184 Material icons, scp downloads, Finder drag/Cmd+V uploads, MD/image previews, and Trash/SSH delete menus. | In-panel MD & img previews | No git; file/transfer menu | SSH scp dl, drag/Cmd+V up |
| [**chenweil/herdr-along**](https://github.com/chenweil/herdr-along) | 2 | Adds abs/rel/bare path-copy menus to Files/Changes and a herdr-core Machines dialog, as standalone mods or a layout with floating controls. | Float split/zoom (layout) | Copy abs/rel/bare name menu | Path copy; Machines toggle |
| [**jjongkwann/herdr-files-plus**](https://github.com/jjongkwann/herdr-files-plus) | 1 | Upgrades the Files panel with line wrap, live disk reload, extra syntax mappings, Markdown/HTML previews, and cached native Mermaid diagrams. | Wrap; MD, HTML & Mermaid | Shipped git marks; no menu | — |
| [**mchlkim/herdr-file-explorer**](https://github.com/mchlkim/herdr-file-explorer) | 1 | Shows a lazy local/remote tree (500/dir, 5k cap) with git letters, dotfile hiding, reused edit/preview tabs, and a Finder/copy/terminal menu. | Reused tab; edit & preview | Git letters; open/copy/term | Local/remote; saves local |
| [**vampik33/herdr-file-tabs**](https://github.com/vampik33/herdr-file-tabs) | 1 | Opens text files on Linux in read-only Markdown/code tabs with line numbers, disk reload, a GUI $EDITOR button, and xdg-open for other files. | Read-only MD/code viewer tab | — | — |
| [**bersimao/herdr-agent-files**](https://github.com/bersimao/herdr-agent-files) | 1 | Lists files touched by Claude Code or Codex sessions in a split pane (ctrl-shift-m), with live filtering and Finder/Explorer/WSL/Linux reveal. | Split pane (ctrl-shift-m) | — | Finder/Explorer/WSL reveal |

**[All 31 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-explorers-and-files-panel-upgrades)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-file-explorers-and-files-panel-upgrades)

### Herdr app Markdown readers and file previewers

*33 projects. Panes, panels, and overlays that render Markdown, PDFs, images, HTML, and agent artifacts in Herdr.*

| Project | Stars | What it does | File Types | Live Reload | Open & Links |
|---|--:|---|---|---|---|
| [**ryanthedev/herdr-md**](https://github.com/ryanthedev/herdr-md) | 19 | Displays Markdown in a Herdr pane with MathJax, Mermaid diagrams, gutter change marks, vim navigation, and a Telescope-style file picker. | MD, inline images | Yes (glides to edit) | .md links open in place |
| [**jgrecoarroyo/herdr-markdown**](https://github.com/jgrecoarroyo/herdr-markdown) | 7 | Routes Cmd-clicked .md paths into a split viewer pane with a local/remote terminal path picker, code copy buttons, and Source/Preview toggle. | MD, images | Yes (reloads on edit) | Cmd-click .md; web->browser |
| [**gsydler/herdr-cria · file-preview**](https://github.com/gsydler/herdr-cria/tree/main/file-preview) | 6 | Previews Markdown, PDFs, SVGs, images, CSV/TSV tables, JSON trees, and code read-only in a tab or split with Back history and $EDITOR handoff. | MD, PDF, Img/SVG, CSV, JSON | Yes (on disk change) | Local in-pane; web->browser |
| [**ohneda/herdr-markdown-browser**](https://github.com/ohneda/herdr-markdown-browser) | 1 | Browses repo .md/.mdx files in a docked or top-bar panel across local and remote Herdr machines, stripping front matter and MDX imports. | MD (.md/.mdx/.markdown) | Yes (reloads on change) | Panel click -> preview pane |
| [**kissmikijr/herdr-markdown-reader**](https://github.com/kissmikijr/herdr-markdown-reader) | 1 | Launches Markdown in a 920 px dialog, tab, or split pane via 2 mods with a file tree, 50-result search, and drag-or-paste loading. | MD | Yes (live refresh) | Drop/paste path; tree/search |
| [**jmoyers/herdr-artifacts**](https://github.com/jmoyers/herdr-artifacts) | 1 | Lists claude.ai artifacts and agent links from Claude Code conversations or spaces in a searchable Artifacts panel beside Files and Changes. | — | — | Click row -> artifact/link |
| [**giacolees/herdr-reader**](https://github.com/giacolees/herdr-reader) | 1 | Opens selectable Markdown in a TextView split pane, rendering images and Mermaid via Node.js 22+ with source editing and explicit save. | MD (.md/.markdown), Img | Yes (3s auto + manual) | Drop/path; optional Files |
| [**sahksas/herdr-image-view**](https://github.com/sahksas/herdr-image-view) | 1 | Shows clicked or Ctrl+clicked local and SSH images (via hc exec) in a dimmed overlay with claude-show-image Open links for Claude Code. | Images | — | Click/Ctrl+click -> overlay |
| [**TanviirDev/herdr-preview**](https://github.com/TanviirDev/herdr-preview) | 1 | Adds a Preview panel beside Files and Changes for cross-platform Markdown and interactive HTML or localhost pages in a macOS WebKit view. | MD, HTML, localhost web | Yes (MD reloads on save) | Panel; Cmd-click .md (macOS) |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-markdown-readers-and-file-previewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-markdown-readers-and-file-previewers)

### Herdr app file and content search dialogs

*7 projects. Fuzzy and ripgrep dialogs that search the active terminal folder, preview hits, and open matches in editors or panes.*

| Project | Stars | What it does | Search Modes | Fuzzy & Preview | Open Target |
|---|--:|---|---|---|---|
| [**napalmpapalam/herdr-find-in-files**](https://github.com/napalmpapalam/herdr-find-in-files) | 2 | Queries the active git root or folder with ripgrep, regex/glob toggles, and VS Code ±5-line previews, opening $EDITOR in a right split. | Ripgrep: literal/regex/glob | No fuzzy; colored ±5 lines | $EDITOR in right split |
| [**Mantiq-com/herdr-telescope**](https://github.com/Mantiq-com/herdr-telescope) | 2 | Searches filenames and ripgrep hits via fzf, exact, or regex, previews code, PDF, media, and hex, and opens 6 CLI editors, Zed, or VS Code. | Filename & ripgrep content | Fuzzy; code/media/PDF/hex | CLI pane or Zed / VS Code |
| [**arjunmahishi/herdr-file-picker**](https://github.com/arjunmahishi/herdr-file-picker) | 1 | Invokes fzf on Cmd+O in the active folder with your config and runs file-picker.json {file} key maps in an auto-closing split or popup. | Filename search via fzf | User fzf fuzzy & previews | Command in split or popup |
| [**andre0xFF/herdr-mods**](https://github.com/andre0xFF/herdr-mods) | 0 | Streams file-grouped ripgrep on Ctrl+Shift+F with history, glob toggles, diff previews, and $1/${name} replace/undo, opening a viewer pane. | Ripgrep search & replace | No fuzzy; grouped live/diff | Viewer pane beside shell |

**[All 7 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-and-content-search-dialogs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-file-and-content-search-dialogs)

### Herdr app editors and open-in-editor actions

*15 projects. Herdr mods that embed an editor pane, target Neovim panes, or open folders and files in external editors and apps.*

| Project | Stars | What it does | Mode | Editors | Trigger |
|---|--:|---|---|---|---|
| [**CacaoRick/herdr-open-vscode**](https://github.com/CacaoRick/herdr-open-vscode) | 7 | Opens the focused terminal folder in VS Code (local, Remote-SSH, SSH WSL) via cmd-g/ctrl-shift-g, + menu, or CLI with no persistent panel. | Open-In External | VS Code (local, SSH, WSL) | Shortcut, + menu, CLI |
| [**ReidenXerx/herdr-editor**](https://github.com/ReidenXerx/herdr-editor) | 3 | Adds editor and files-editor mods for tabbed editing with conflict-safe saves, syntax highlight, formatters, Markdown preview, and open-in. | Embedded + Open-In | Built-in, VS Code/Zed/etc. | Files click, ⌘Enter, ⌃G |
| [**tomislavpet/herdr-files-open-with**](https://github.com/tomislavpet/herdr-files-open-with) | 2 | Extends the macOS Files panel with a right-click Open With menu (VS Code, Preview, Quick Look, Finder, Copy path) and items.js custom apps. | Open-In External | VS Code, Preview, custom | Files right-click menu |
| [**XEric7/herdr-vscode-bridge**](https://github.com/XEric7/herdr-vscode-bridge) | 1 | Opens terminal folders or clicked file:line:col links in VS Code (Windows, WSL2 wsl+, Remote-SSH) via status button, Ctrl+Shift+G, or palette. | Open-In External | VS Code (local, WSL2, SSH) | Button, Ctrl+Shift+G, link |
| [**edalicioh/herdr-lazyvim-files**](https://github.com/edalicioh/herdr-lazyvim-files) | 0 | Adds an Open in LazyVim preview button that routes files to an active, chosen, or new nvim pane, plus a Material Icon Theme variant. | In-Pane Terminal | Neovim / LazyVim (nvim) | Files preview header button |
| [**atleugim/herdr-open-with-zed**](https://github.com/atleugim/herdr-open-with-zed) | 0 | Replaces the + new-menu with an Open with Zed row for local folders on macOS, Windows, and Linux via zed, zeditor, Flatpak, or open -a Zed. | Open-In External | Zed (macOS, Windows, Linux) | + menu row (Open with Zed) |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-editors-and-open-in-editor-actions)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-editors-and-open-in-editor-actions)

### Herdr app note-taking panes and scratchpads

*15 projects. Note-taking mods add Obsidian vaults, Markdown folder editors, scoped scratchpads, and agent reading lists to Herdr.*

| Project | Stars | What it does | Scope & Storage | Key Features | Send to Agent |
|---|--:|---|---|---|---|
| [**anderssonq/herdsidian**](https://github.com/anderssonq/herdsidian) | 5 | Browses and edits Obsidian Markdown in a glass Notes sidebar with a local graph, linked notes, and @path prompt insertion (Claude Code, Codex). | Obsidian vault | Local graph, linked notes | Yes (@paths to prompt) |
| [**cunderw/herdr-obsidian**](https://github.com/cunderw/herdr-obsidian) | 1 | Opens an Obsidian vault with popup search (/words, #tag), +text daily notes, [[links]], backlinks, prompt pasting, and Claude Code reply saving. | Vault (obsidian.json) | Search, tags, daily notes | Yes (paste, save replies) |
| [**rgonek/Sakwa**](https://github.com/rgonek/Sakwa) | 1 | Saves Markdown notes per tab, per space, and globally as you type, with checklists, detached tabs or panes, All notes search, and Send to agent. | Per-tab, space, global | Checklists, All notes search | Yes (Send to agent) |
| [**pbleisch/herdr-reading-list**](https://github.com/pbleisch/herdr-reading-list) | 1 | Collects agent-submitted files and URLs with notes via rl add, previewing Markdown, HTML, PDF, media, glTF, and code with search and Quick Look. | — | In-file search, Quick Look | No (agent adds via rl) |
| [**Artunn/notepad**](https://github.com/Artunn/notepad) | 1 | Edits ~/Notes .md files in Apple Notes-style folders with .Trash, checklists, and live reload, running selections or full notes in Claude Code. | Global (~/Notes tree) | Folders, checklists, trash | Yes (selection / full note) |
| [**mattsandovalb/herdr-markdown-notes**](https://github.com/mattsandovalb/herdr-markdown-notes) | 0 | Edits any .md folder or Obsidian vault with full-text search, Visual/source/Split views, wiki links, 0.8s autosave, conflict checks, and .trash. | Folder or Obsidian vault | Visual/split, wiki, search | — |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-note-taking-panes-and-scratchpads)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-note-taking-panes-and-scratchpads)

### Herdr app embedded browsers and window viewers

*14 projects. Mods that embed Chromium, terminal browsers, or live agent-browser sessions inside Herdr panes, tabs, and overlays.*

| Project | Stars | What it does | Browser / Target | Placement & UI | Agent Integration |
|---|--:|---|---|---|---|
| [**Abrahamism/herdr-browser**](https://github.com/Abrahamism/herdr-browser) | 7 | Launches an isolated Chromium window (Brave default) for CDP automation, screenshots, and HAR 1.2, plus a read-only browser-tabs Herdr panel. | Chromium / Brave (CDP) | Own window; tab list panel | CDP clicks/typing/shots |
| [**DeevsDeevs/deevs-herdr-kit**](https://github.com/DeevsDeevs/deevs-herdr-kit) | 7 | Bundles 4 Herdr mods (agent-browser, agent-files, agent-images, agent-tower) to watch/take over local/remote sessions and copy zoomed images. | Live agent-browser views | 1 multi-host window; zoom | Watch/take over sessions |
| [**vedovato/terminal-browser-qa-walk**](https://github.com/vedovato/terminal-browser-qa-walk) | 2 | Opens terminal-browser in a right/bottom split, tab, or float via a saved-state URL popup, exposing herdr-app do and CLI snapshot commands. | terminal-browser | Popup URL; split/tab/float | herdr-app do + CLI snapshot |
| [**Stormxftw/herdr-webtab**](https://github.com/Stormxftw/herdr-webtab) | 2 | Renders Chromium/Chrome/Brave/Edge in a GPUI tab with console/HTTP strip, observe-only toggle, and CDP/MCP for Claude Code, Codex, and Pi. | Chromium/Chrome/Brave/Edge | GPUI tab; tab + URL/nav bar | CDP + MCP (Claude/Codex/Pi) |
| [**jeffarese/chrome-pane**](https://github.com/jeffarese/chrome-pane) | 1 | Bridges signed-in macOS Chrome into a Herdr, Rex, Tern, Ghostty, or kitty pane via remote debugging with URL/nav bar, CLI, and an agent skill. | Signed-in macOS Chrome | Pane embed; URL + tab count | CLI commands + agent skill |
| [**JohnWom/herdr-link-peek**](https://github.com/JohnWom/herdr-link-peek) | 1 | Displays double-clicked terminal URLs in a 70%x75% terminal-browser float or curl card without stealing focus, plus keep-as-tab and a Peek chip. | terminal-browser + curl | 70%x75% float + keep-as-tab | — |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-embedded-browsers-and-window-viewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-embedded-browsers-and-window-viewers)

### Herdr app diagram, drawing and generated-UI panes

*15 projects. Render Mermaid flowcharts, codebase maps, shared whiteboards, and agent-built UI inside Herdr app panes.*

| Project | Stars | What it does | Visual Type | Editing & Export | Agents |
|---|--:|---|---|---|---|
| [**chappse6/herdr-blueprint-app**](https://github.com/chappse6/herdr-blueprint-app) | 27 | Draws agent Mermaid flowcharts linked to file lines with yellow/check step states, sending clicked-box notes back via the E key. | Mermaid flowcharts | Read-only; E-notes to agent | Claude, Codex, Gemini, +2 |
| [**lukachi/openGPUI**](https://github.com/lukachi/openGPUI) | 3 | Renders 86 native gpui-kit components and 6 diagram types from streaming OpenUI Lang files, sending JSON form/button events via hc or CLI. | OpenUI UI, charts, diagrams | Forms/clicks -> JSON events | Codex, omp |
| [**MarcozVD/herdr-pizarra**](https://github.com/MarcozVD/herdr-pizarra) | 1 | Adds a shared whiteboard across Herdr app, TUI, and Claude Code that syncs ~1s agent drawings and sends PNG, scene JSON, and edit diffs. | Shared whiteboard | Full draw; PNG, JSON & diff | Claude Code, Herdr agents |
| [**petertornstrand/herdr-app-diagrams**](https://github.com/petertornstrand/herdr-app-diagrams) | 1 | Draws Mermaid flowcharts prompted via + with pan, zoom, and macOS PNG export, routing edit-mode (e) box notes to update code or plans. | Mermaid flowcharts (subset) | Read-only; notes, macOS PNG | Claude Code |
| [**zengjie/herdr-floorplan**](https://github.com/zengjie/herdr-floorplan) | 1 | Generates and explores native GPUI codebase maps in floorplan/graph.json via Codex CLI with endpoint cards, call paths, and HTML export. | Codebase architecture maps | Explore/edit; HTML & Codex | Codex |
| [**PieterLuypaert/chartroom**](https://github.com/PieterLuypaert/chartroom) | 0 | Maps codebase parts and files in 3 bands with local Impact (i) and Uses chains, plus Claude to name parts, describe files, and answer Q&A. | Codebase parts & file maps | Explore/impact; ask Claude | Claude Code |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-diagram-drawing-and-generated-ui-panes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-diagram-drawing-and-generated-ui-panes)

### Herdr app copy, quote, selection and dictation helpers

*28 projects. Herdr mods that copy terminal text, edit multi-line prompts, sync pane typing, dictate speech, or read agent replies.*

| Project | Stars | What it does | Mode & Engine | Default Shortcut | OS & Privacy |
|---|--:|---|---|---|---|
| [**korolr/herdr-prompt-editor**](https://github.com/korolr/herdr-prompt-editor) | 3 | Replaces the external $VISUAL editor for Claude Code, Codex, and Pi with a docked multi-line pane editor keeping unsent drafts and undo/redo. | Multi-line prompt editor | Ctrl+G / Enter / Esc | Local only (no network) |
| [**jspoynor/herdr-copy-on-select**](https://github.com/jspoynor/herdr-copy-on-select) | 2 | Copies terminal text to the clipboard on mouse release with double-click word, triple-click line selection, and a Copied notification. | Copy on select | Mouse release (2x/3x click) | — |
| [**zamonia500/herdr-copy-mode**](https://github.com/zamonia500/herdr-copy-mode) | 2 | Opens the active terminal screen and scrollback read-only in a new nvim tab for vim search, v/V visual selection, and system clipboard yanking. | Keyboard copy mode (nvim) | ctrl-shift-x open, q close | — |
| [**ohneda/herdr-sync-panes**](https://github.com/ohneda/herdr-sync-panes) | 1 | Broadcasts keystrokes and Cmd-V paste across all tab terminals via a Sync pill that pauses on pane click or stops on tab switch. | Tab broadcast (Python 3) | ctrl-t e (toggle), ctrl-t a | Tried macOS (Win/Lin); local |
| [**saefty/herdr-corgi-dictate**](https://github.com/saefty/herdr-corgi-dictate) | 1 | Records speech with ffmpeg, transcribes locally via parakeet-mlx, pastes single-line text without Enter, and restores previous clipboard. | Dictation: parakeet-mlx | Cmd+Shift+M (toggle) | macOS only; 100% local |
| [**georgeaf18/herdr-dictate**](https://github.com/georgeaf18/herdr-dictate) | 1 | Transcribes live speech via Parakeet TDT v3 and Silero VAD on Apple Silicon GPU, pasting via pbcopy without Enter from Cmd+M or a floating mic. | Parakeet TDT v3 + Silero VAD | Cmd+M / optional mic button | macOS Apple Silicon; local |
| [**RoverWillemars/Herdr-Voice-Agent**](https://github.com/RoverWillemars/Herdr-Voice-Agent) | 0 | Reads Claude Code replies aloud in a floating banner with Piper TTS, optionally summarizes via Claude Haiku, and dictates prompts locally. | Piper TTS + STT (+Haiku) | Talk / Send / Read selection | Linux; local except Haiku |
| [**Theyisuskill/herdr-voice**](https://github.com/Theyisuskill/herdr-voice) | 0 | Adds a 350 px status-row dictation control using Voxtype Whisper and Silero VAD under a 5-minute cap, delivering via herdr-core or clipboard. | Voxtype Whisper + Silero VAD | Status row Dictate / Stop | Linux/Wayland; local only |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-copy-quote-selection-and-dictation-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-copy-quote-selection-and-dictation-helpers)

### Herdr app Linear issue panels

*9 projects. Herdr panels, boards, and overlays to browse, filter, and edit Linear issues and launch coding agents on them.*

| Project | Stars | What it does | Issue Actions | Agent & Worktree | UI Placement |
|---|--:|---|---|---|---|
| [**dantech99/herdr-linear**](https://github.com/dantech99/herdr-linear) | 3 | Ships 2 mods to filter assigned Linear issues by state or ID via personal API key and run Claude Code, Codex, OpenCode, or Pi in worktrees. | List, filter, open URL | 4 agents + git worktree | Popup/panel (ctrl-shift-y) |
| [**jenthous/herdr-app-linear**](https://github.com/jenthous/herdr-app-linear) | 1 | Displays Linear issues via API key with token search, filter presets, GitHub PR status, images, threaded comments, and 1-key tab launch. | List, search, comment/react | 1-key new-tab launch | 980px overlay (cmd-i) |
| [**nu0ma/herdr-linear-board**](https://github.com/nu0ma/herdr-linear-board) | 1 | Fetches Linear issues via claude -p and Linear MCP without an API key into a cached Kanban board with project filters and live agent status. | Kanban board, filter, open | Claude Code + git worktree | 94%x90% popup (ctrl-shift-y) |
| [**benbugraer/lineardr**](https://github.com/benbugraer/lineardr) | 0 | Connects to Linear GraphQL via TypeScript/Effect TS and an API key to search, create, edit, and comment on issues with 1-minute refresh. | List, create, edit, comment | Via linear-agent + worktree | 640x760 overlay / panel |
| [**lucasprag/herdr-linear-panel**](https://github.com/lucasprag/herdr-linear-panel) | 0 | Groups Linear issues via schpet/linear-cli by status with query view tabs (@me, #ENG, s:triage, pri:) and status/priority/assignee edits. | Query views, edit fields | — | Side panel (panel-body) |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-linear-issue-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-linear-issue-panels)

### Herdr app GitHub, Jira and self-hosted issue panels

*22 projects. Panels that surface GitHub, GitLab, Jira, Fizzy, Codebase HQ, and Tuix issues in Herdr and start agents on tickets.*

| Project | Stars | What it does | Trackers | Ticket Actions | Start Agent |
|---|--:|---|---|---|---|
| [**jankeesvw/herdr-issues**](https://github.com/jankeesvw/herdr-issues) | 18 | Adds a gh CLI side panel pinning terminal-mentioned GitHub issues first, with a timeline to comment, label, self-assign, and close. | GitHub | Comment, assign, close | — |
| [**greenflagged/herdr-forge**](https://github.com/greenflagged/herdr-forge) | 13 | Displays GitHub and self-hosted GitLab issues, PRs/MRs, pipelines, and charts via ctrl-shift-f or pane, with merge and triage-agent buttons. | GitHub, self-hosted GitLab | Edit issues, merge PRs/MRs | Issue/PR/MR + triage agent |
| [**demirelio/herdr-fizzy**](https://github.com/demirelio/herdr-fizzy) | 2 | Embeds Fizzy Board, Mine, Inbox, and Pins views via fizzy CLI to create, move, and comment on cards and insert card refs into Claude Code. | Fizzy | Create, move, tag, comment | Inserts card ref (manual) |
| [**sockiplastsmurfen/herdr-codebasehq**](https://github.com/sockiplastsmurfen/herdr-codebasehq) | 2 | Connects Codebase HQ via git remote to list tickets, drag Kanban cards, view linked commits, create or edit tickets, and launch agents. | Codebase HQ | Create, reply, edit, Kanban | Starts coding agent |
| [**hilmimuktitama/herdr-app-jira-peek**](https://github.com/hilmimuktitama/herdr-app-jira-peek) | 1 | Watches the focused terminal for allowlisted Jira keys and displays strictly read-only issue details in a Rust-backed JS/GPUI panel. | Jira | Read-only | No (read-only) |
| [**mbaljeetsingh/herdr-tasks**](https://github.com/mbaljeetsingh/herdr-tasks) | 0 | Lists GitHub Projects cards via gh CLI, moves cards, spawns git worktrees for Claude Code or Codex, and runs a What's next? planning agent. | GitHub Projects | Move to Todo / In Progress | Worktree + Claude/Codex |
| [**tuix-app/tuix · packages/herdr**](https://github.com/tuix-app/tuix/tree/main/packages/herdr) | 0 | Adds a Tuix OAuth tab-bar button with waiting counts and an issue panel grouped by status and turn, with MCP replies and Fix agent launch. | Tuix | Read, MCP reply, Fix/ready | Fix dispatches coding agent |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-jira-and-self-hosted-issue-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-github-jira-and-self-hosted-issue-panels)

### Herdr app spec, plan-file and ticket-file panels

*18 projects. Herdr panels display and act on repo specs, plans, and file-based tickets such as OpenSpec, Concord, kata, and Wayfinder.*

| Project | Stars | What it does | Spec Format | Read / Edit | Agent Handoff |
|---|--:|---|---|---|---|
| [**MomoChenisMe/speclink**](https://github.com/MomoChenisMe/speclink) | 32 | Adds Rust Speclink mods to track MD/YAML specs, discussions, and review stamps, launch agents in worktrees, and run 1-click verify or archive. | Speclink (MD + YAML) | Track + verify/archive | Worktree launch (5 agents) |
| [**yacoubb/herdr-app-mods**](https://github.com/yacoubb/herdr-app-mods) | 6 | Graphs read-only Wayfinder Markdown maps and tickets from a fixed ROOT dir, starting them in Claude Code tabs or opening notes in Obsidian. | Wayfinder Markdown | Read-only (skill edits) | 1-click Claude Code tab |
| [**AshMcConnell/herdr-openspec**](https://github.com/AshMcConnell/herdr-openspec) | 5 | Lists OpenSpec changes across repos and worktrees with a Tokyo Night viewer, clickable tasks.md checkboxes, archiving, and 5 AI commands. | OpenSpec Markdown | Tick tasks.md + archive | 5 AI cmds + /opsx-propose |
| [**CorrectRoadH/Concord · concord**](https://github.com/CorrectRoadH/Concord/tree/master/concord) | 0 | Displays Concord spec groups with linked tests and code across local or remote hosts, plus inline edits, concord check, and prompt copying. | Concord spec groups | Inline edit + concord check | Copy-to-clipboard prompts |
| [**gadenbuie/herdr-mod-kata**](https://github.com/gadenbuie/herdr-mod-kata) | 0 | Shows kata CLI issues as a read-only folding tree refreshing every 15s, with status, branch, and text/semantic filters plus a tab-host button. | kata issue CLI | Read-only tree + detail | — |
| [**josedugu/sdd-focused**](https://github.com/josedugu/sdd-focused) | 0 | Groups `docs/specs/<status>/*.md` files into status lists with pinning, rendered panes, 1-click Claude Code launch, and live agent state. | `docs/specs/<status>/*.md` | Rendered + pin/mark status | 1-click Claude Code + state |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-spec-plan-file-and-ticket-file-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-spec-plan-file-and-ticket-file-panels)

### Herdr app project task boards and to-do lists

*34 projects. Manage project tasks in Kanban boards, Markdown to-do lists, and agent panels with status tracking and agent handoffs.*

| Project | Stars | What it does | Board Type | Storage | Agent Handoff |
|---|--:|---|---|---|---|
| [**mjanjic01/herdr-kelpie**](https://github.com/mjanjic01/herdr-kelpie) | 6 | Tracks 5-column repo/worktree Kanban boards with dependencies, handing tasks to agent teams via a local Mac engine that outlives Herdr. | Kanban (5-col, per-repo) | Task folders (local files) | Yes (team agent handoffs) |
| [**softspike-io/kanbaa**](https://github.com/softspike-io/kanbaa) | 5 | Renders a 5-status Kanban board in a layout column from repo to-do/*.md files, with Agent/Model fields and new-tab agent launch. | Kanban / To-Do (5-status) | Repo Markdown (to-do/*.md) | Yes (launch in new tab) |
| [**imaknas/brunna · integrations/herdr**](https://github.com/imaknas/brunna/tree/main/integrations/herdr) | 2 | Surfaces cross-project owner questions, to-dos, agent mail counts, and brunna scheduler health in a 320px panel with toast alerts. | Cross-project To-Do panel | Local brunna state | — |
| [**duartecaldascardoso/caldas-stack**](https://github.com/duartecaldascardoso/caldas-stack) | 1 | Runs a keyboard-driven 5-column Markdown Kanban tab (⌘⇧K) to spawn worktree agents, link PRs, and send snappy-diff review comments. | Kanban (5-col, per-project) | Repo Markdown file | Yes (worktree + diff review) |
| [**anakafeel/herdr-nightshift**](https://github.com/anakafeel/herdr-nightshift) | 1 | Queues Kanban cards to run N chained tasks concurrently in git worktrees with herdr-core templates for Claude, Gemini, Copilot, or OpenCode. | Kanban queue (per-repo) | — | Yes (queued hc templates) |
| [**domasHka-mods/kanban**](https://github.com/domasHka-mods/kanban) | 1 | Watches backlog/*.md for Epic and TASK-* Kanban views in tabs, splits, or overlays, with P0–P3 priority, checklists, and agent launch. | Kanban (Epics & Tasks) | Repo Markdown (backlog/*.md) | Yes (new tab or hc send) |
| [**lealdacunha/herdr-md-tasks**](https://github.com/lealdacunha/herdr-md-tasks) | 1 | Scans a Markdown vault with ripgrep into an 820px vim dialog by due date to toggle, schedule, add p0–p4 tasks, and open lines in Neovim. | To-Do list (date-grouped) | Local Markdown vault | No (opens line in Neovim) |
| [**Srv-02/herdr-hermeskanban**](https://github.com/Srv-02/herdr-hermeskanban) | 1 | Follows the focused pane's machine in a live Hermes Kanban right panel and overlay to filter, create, assign, comment, and unblock tasks. | Per-agent Kanban (Hermes) | Remote Hermes board state | Yes (assign/create Hermes) |
| [**alex-roc/herdr-taskr**](https://github.com/alex-roc/herdr-taskr) | 0 | Groups projects, tasks, and agent tabs in a Now sidebar and stage board, saving state in local JSON with optional GitHub or Linear import. | To-Do list + Stage board | Local JSON (+ GH/Linear) | Yes (tabs + agent messaging) |

**[All 34 projects →](catalog/03-herdr-app-mods.md#herdr-app-project-task-boards-and-to-do-lists)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-project-task-boards-and-to-do-lists)

### Herdr app deployment, CI and monitoring panels

*10 projects. Panels and alerts tracking cloud deploys, CI pipelines, n8n workflows, databases, and Sentry issues.*

| Project | Stars | What it does | Services | Actions & Agent | UI Placement |
|---|--:|---|---|---|---|
| [**SaifHarding/herdr-cloudflare**](https://github.com/SaifHarding/herdr-cloudflare) | 36 | Monitors Cloudflare Pages and Workers via wrangler configs and Pages repos, showing header status dots, a deploys popup, and failure alerts. | Cloudflare Pages & Workers | Read-only (no redeploy) | Header icon + popup |
| [**SaifHarding/herdr-flowdeck**](https://github.com/SaifHarding/herdr-flowdeck) | 4 | Draws n8n workflows as zoomable live graphs with run replay, grouped failure toasts, and streaming Claude Code debugging across blamed nodes. | n8n workflows | Read-only; Ask Claude | Full pane/tab + Claude dock |
| [**Applelo/herdr-pipelines**](https://github.com/Applelo/herdr-pipelines) | 0 | Tracks GitLab, Bitbucket, and GitHub CI per space in a status bar button, grouping deployments, branch status, and opt-in completion toasts. | GitLab, Bitbucket & GitHub | — | Status bar, popup, or block |
| [**shoobah/herdr-sentry**](https://github.com/shoobah/herdr-sentry) | 0 | Lists unresolved Sentry issues in a ⌘S popup with stack traces, tags, and event counts to resolve, archive, claim, or launch a coding agent. | Sentry | Resolve/take; start agent | Overlay popup (⌘S) |
| [**antonyjaen/herdr-supabase-vercel-insights**](https://github.com/antonyjaen/herdr-supabase-vercel-insights) | 0 | Monitors Supabase DBs, the last 8 Vercel deploys, and Docker hosts with Grafana-style metric charts, Docker logs, restarts, and alerts. | Supabase, Vercel & Docker | Docker restart only | Side panel, popup, or tab |

**[All 10 projects →](catalog/03-herdr-app-mods.md#herdr-app-deployment-ci-and-monitoring-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-deployment-ci-and-monitoring-panels)

### Herdr app container, database and cloud browsers

*17 projects. Panels and mods to inspect and control Docker containers, sandboxes, Orbit runtimes, Postgres, and ClickHouse.*

| Project | Stars | What it does | Targets | Controls | Access Mode |
|---|--:|---|---|---|---|
| [**iankressin/herdr-postgres-notebook**](https://github.com/iankressin/herdr-postgres-notebook) | 3 | Adds foldered PostgreSQL notebooks with table, column summary, and 15 chart views, using Claude Code or Codex to write or fix SQL. | PostgreSQL | Run SQL, AI edit, CSV | Starts read-only/session |
| [**iml885203/orbit · integrations/herdr-app**](https://github.com/iml885203/orbit/tree/main/integrations/herdr-app) | 2 | Inspects and controls local Orbit runtimes across resource, live log, trace waterfall, and SQL Server sync tabs, forwarding logs to Claude. | Orbit runtimes, SQL sync | Stop/restart svcs & daemon | Read-write (daemon/svcs) |
| [**tedeling/herdr-postgres**](https://github.com/tedeling/herdr-postgres) | 2 | Adds a read-only PostgreSQL tab and sidebar list to browse schemas, tables, and 50 rows with row search via ~/.pgpass or remote hubs. | PostgreSQL (local/hub) | Browse, row search, copy | Read-only |
| [**aviv-baruch/herdr-containers**](https://github.com/aviv-baruch/herdr-containers) | 1 | Lists Docker, Podman, and dev containers in Dev, Other, and Gone sidebar groups, opening them as Herdr spaces with Start, Repair, and Forget. | Docker, Podman, dev | Open, Start, Repair, Forget | Read-write (lifecycle/exec) |
| [**gaspb/furet**](https://github.com/gaspb/furet) | 1 | Explores Postgres and ClickHouse schemas, FK links, and drift in Herdr, standalone GPUI, or CLI with Docker DB discovery and kubectl tunnels. | Postgres, ClickHouse, Docker | Run SQL, client, tunnels | RO remote; prod write gate |
| [**matthisk/herdr-sbx**](https://github.com/matthisk/herdr-sbx) | 1 | Adds two Docker Sandboxes mods: a sidebar panel with live CPU, memory, and disk usage plus session controls, and Agents panel badges. | Docker Sandboxes (sbx) | Start, stop, shell, session | Read-write (start/stop/sh) |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-container-database-and-cloud-browsers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-container-database-and-cloud-browsers)

### Herdr app task runners, simulators and device launchers

*9 projects. Herdr mods for running build tasks, launch configs, mobile simulators, emulators, and device flows.*

| Project | Stars | What it does | Targets | Controls | OS Support |
|---|--:|---|---|---|---|
| [**wobsoriano/herdr-sim**](https://github.com/wobsoriano/herdr-sim) | 43 | Streams ~30 fps iOS simulators and Android emulators in Herdr tabs or split panes with click, drag, keyboard, Home/Lock, and rotation controls. | iOS Sim & Android Emulator | Tap/swipe/type, Home/Rotate | macOS only |
| [**ernestjsf/herdr-devices**](https://github.com/ernestjsf/herdr-devices) | 8 | Manages iOS simulators, Android emulators, and USB/Wi-Fi phones in a Herdr panel with live screens, Boot/Erase/URL actions, and .maestro runs. | iOS Sim, Android Emu, phones | Boot/Erase/URL/Tap/Maestro | macOS (Xcode / Android SDK) |
| [**zayser99/herdr-mods · launch**](https://github.com/zayser99/herdr-mods/tree/main/launch) | 2 | Polls .vscode/launch.json and tasks.json every 2.5s in a Spanish-UI sidebar, running entries in tabs and compounds in split panes (no debugger). | VS Code launch & tasks | Play, restart, stop, edit | Unix (sh) & Windows (pwsh) |
| [**dev-gvs/herdr-android-run**](https://github.com/dev-gvs/herdr-android-run) | 0 | Triggers Android Gradle build, delta install, and launch on Shift+F10 with status-bar progress, log popup, and QR Wi-Fi or emulator fallback. | Android Gradle phone & emu | Shift+F10, Stop, QR Wi-Fi | Linux only (timeout/setsid) |
| [**rgonek/Ciupaga**](https://github.com/rgonek/Ciupaga) | 0 | Detects Make, Just, Task, Mise, package.json, Composer, and Deno tasks for herdr-core background runs, console output, and Just argument forms. | Make, Just, Task, Mise +3 | Search, star, Just arg forms | macOS, Linux & Windows |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-task-runners-simulators-and-device-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-task-runners-simulators-and-device-launchers)

### Herdr app dialogs for connecting spaces to other machines

*22 projects. Dialogs and sidebars connect Herdr spaces to other machines via SSH, SFTP, Wake-on-LAN, microVMs, and live migration.*

| Project | Stars | What it does | Protocols | Host Discovery | Remote Space |
|---|--:|---|---|---|---|
| [**thebends2k/herdr-ssh-hosts**](https://github.com/thebends2k/herdr-ssh-hosts) | 5 | Opens split tabs pairing an SSH terminal above a two-pane SFTP browser and queue from a searchable ~/.ssh/config picker with pins and recents. | SSH, SFTP (OpenSSH) | ~/.ssh/config alias groups | — |
| [**bugrax/herdr-roam**](https://github.com/bugrax/herdr-roam) | 2 | Moves a live space, tabs, and folders via ⌘⇧M across machines, pausing Claude Code and Antigravity CLI turns and rewriting transcript paths. | — | Connected Herdr machines | Migrates live space (⌘⇧M) |
| [**plopoyop/herdr-wake-on-lan**](https://github.com/plopoyop/herdr-wake-on-lan) | 1 | Tracks hc machine ls hosts below Spaces, learns MACs via arp or ip, and sends Wake-on-LAN packets every 20s from a Wake button or toast. | Wake-on-LAN (broadcast) | hc machine ls + ARP MACs | — |
| [**MayouiY/herdr-ssh-sidebar**](https://github.com/MayouiY/herdr-ssh-sidebar) | 1 | Shows open ssh, autossh, and wrapper sessions in a sidebar with click focus, right-click copy, and a read-only herdr-ssh CLI for agents. | SSH, autossh, wrappers | Live terminal scan | — |
| [**brig-sh/herdr-brig-mod**](https://github.com/brig-sh/herdr-brig-mod) | 1 | Boots and removes Brig microVMs on Apple Silicon or Linux KVM via two dialogs, registering hc machines and mounting folders over brig exec. | brig exec (no SSH/ports) | brig ls & brig agent ls | Boots microVM + opens space |
| [**ecylmz/herdr-hosts**](https://github.com/ecylmz/herdr-hosts) | 1 | Parses ~/.ssh/config into a fuzzy-searchable host tree with notes, opening SSH tabs on Enter or hc machine ls spaces on Shift+Enter. | SSH (OpenSSH) | ~/.ssh/config tree + hc | Shift+Enter on herdr hosts |
| [**mrolafsson/herdr-teleport**](https://github.com/mrolafsson/herdr-teleport) | 0 | Teleports Claude Code across machines, syncing conversation, subagents, checkpoints, active branch, and uncommitted edits to a Herdr worktree. | — | Connected Herdr machines | Moves agent to worktree |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-for-connecting-spaces-to-other-machines)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-dialogs-for-connecting-spaces-to-other-machines)

### Herdr app panels for design, API and developer tools

*14 projects. Herdr app panels for Figma designs, dependency trees, security scans, scheduled automations, and LaTeX builds.*

| Project | Stars | What it does | Tool Type | Agent Interop | Prerequisites |
|---|--:|---|---|---|---|
| [**runkids/figlens · herdr**](https://github.com/runkids/figlens/tree/main/herdr) | 31 | Opens local .fig files in a Herdr panel, searches layers, shows Quick Look previews, and hands screens off to Claude Code, Codex, or Pi. | Local Figma viewer | Handoff: Claude, Codex, Pi | Herdr; auto-fetches figlens |
| [**greenflagged/herdr-greenflagged**](https://github.com/greenflagged/herdr-greenflagged) | 10 | Follows the focused terminal to show dependency trees for npm, Python, Rust, Go, Java, and Kotlin with Greenflagged cloud npm verdicts. | Dependency tree & npm check | Follows focused terminal | None (Greenflagged for npm) |
| [**boraeresici/security-audit-kit**](https://github.com/boraeresici/security-audit-kit) | 2 | Runs pinned local scans for secrets, SAST, CVEs, IaC, and containers in a side panel and sends findings to agents like Claude Code for triage. | Local security scanner | Triage: Claude, Codex, +3 | Vendored kit (+Docker) |
| [**Squantomas/herdr-macos-automation**](https://github.com/Squantomas/herdr-macos-automation) | 2 | Controls local macOS launchd jobs via launchctl in the Herdr sidebar and uses Claude Code to explain or generate scripts and plists. | macOS launchd job manager | Claude edits/creates jobs | Herdr 0.1.16+, jq, Claude |
| [**lucasprag/herdr-automate-everything · app**](https://github.com/lucasprag/herdr-automate-everything/tree/main/app) | 1 | Manages cron-scheduled shell and agent jobs in a side panel via a launchd daemon, running agents in new Herdr spaces with run history. | Cron script & agent runner | Runs agents in new spaces | automate-everything daemon |
| [**paperbenni/herdr-latex**](https://github.com/paperbenni/herdr-latex) | 1 | Compiles LaTeX projects via latexmk on local or remote Herdr hosts, opening local PDF previews that auto-refresh on tool or agent rebuilds. | LaTeX compiler & PDF preview | PDF reloads on agent build | Python 3.11+, hc, latexmk |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-panels-for-design-api-and-developer-tools)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-panels-for-design-api-and-developer-tools)

### Herdr app skills, MCP and agent config panels

*11 projects. Herdr panels and modals for browsing, editing, auditing, and syncing agent skills, MCP servers, hooks, and templates.*

| Project | Stars | What it does | Artifacts | Agents | Remote / SSH |
|---|--:|---|---|---|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,516 | Audits URL installs before writing and two-way syncs skills, agents, MCP configs, plugins, and hooks in a Herdr panel or full layout. | Skills, MCP, hooks, agents+ | Claude, Codex, Gemini+ | Herdr Machines 2-way sync |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,464 | Searches, edits, and one-click installs skills.sh skills across 25 local and SSH agents from a Herdr toggle and side panel. | skills.sh agent skills | 25 agents (Claude, Codex+) | Local + SSH Herdr machines |
| [**yourconscience/tackroom**](https://github.com/yourconscience/tackroom) | 9 | Syncs skills, rules, MCP, hooks, and roles across 16 harnesses in a Herdr panel with commit pinning, security audits, and 72h cooldowns. | Skills, rules, MCP, hooks+ | 16 harnesses (Claude, Pi+) | Git bootstrap + crons.hosts |
| [**o101k/herdr-hc-templates**](https://github.com/o101k/herdr-hc-templates) | 1 | Creates, edits, duplicates, and launches local herdr-core (hc) templates from a tab-bar panel using Markdown, $EDITOR, and hc run. | herdr-core (hc) templates | herdr-core (hc) agents | Local only (Run disabled) |
| [**AlexJoom/herdr-skills-manager**](https://github.com/AlexJoom/herdr-skills-manager) | 0 | Opens a 640x640 modal to browse installed skills, pin routine skills, check Claude transcript runs, and send missing ones in one click. | Installed & plugin skills | Claude Code (+plain prompt) | — |

**[All 11 projects →](catalog/03-herdr-app-mods.md#herdr-app-skills-mcp-and-agent-config-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-skills-mcp-and-agent-config-panels)

### Herdr app listening-port viewers

*9 projects. Sidebar chips, panels, and windows that list listening ports so you can open, SSH-forward, or stop them.*

| Project | Stars | What it does | UI Placement | Port Info | Port Actions |
|---|--:|---|---|---|---|
| [**sherlockliu/herdr-berth**](https://github.com/sherlockliu/herdr-berth) | 2 | Opens a cmd-shift-o window grouping TCP ports by space, Docker, and daemons, with HTTP status pills and Start buttons for down repo services. | Floating window | PID, cmd, Space, Docker | Open, copy, SIGTERM, Start |
| [**teknologist/herdr-space-ports**](https://github.com/teknologist/herdr-space-ports) | 1 | Replaces the Spaces sidebar mod to show space TCP ports and a +N terminal popup (<32768), opening local URLs or ssh -L forwards on click. | Spaces chips, +N popup | Space & terminal ports | Open, ssh -L, stop forward |
| [**unickhow/herdr-port-manager**](https://github.com/unickhow/herdr-port-manager) | 1 | Docks a macOS Python port panel with search, UDP/System filters, externally bound highlights, tunnel URL/QR, and multi-select SIGTERM/SIGKILL. | Right-side docked panel | PID, cmd, folder, UDP/System | Tunnel QR, SIGTERM, SIGKILL |
| [**djf1982/herdr-port-chips**](https://github.com/djf1982/herdr-port-chips) | 0 | Renders sorted :port chips on a second line under each sidebar space and agent, opening localhost:<port> on click for multi-worktree testing. | Spaces/Agents sidebar chips | TCP ports per Space & Agent | Open localhost URL |
| [**liltom-eth/herdr-port-forward**](https://github.com/liltom-eth/herdr-port-forward) | 0 | Forwards SSH terminal ports to localhost automatically, adding a status-row Ports popup with origin, process, Add Port, and close controls. | Status-row + Ports popup | Fwd addr, process, origin | SSH auto-fwd, Add, Close |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-listening-port-viewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-listening-port-viewers)

### Herdr app now-playing bars and media players

*9 projects. Embed now-playing bars, OS media remotes, skinned players, and LED visualizers inside the Herdr app window.*

| Project | Stars | What it does | Sources | Placement | OS & Auth |
|---|--:|---|---|---|---|
| [**craigday/retrowave-herdr**](https://github.com/craigday/retrowave-herdr) | 1 | Streams live 20x20 LED spectrum frames from RetroWave over 127.0.0.1:47613 with peak hold, beat flash, and click-to-cycle colour modes. | Mac audio via RetroWave | Sidebar or 360x150 float | macOS; RetroWave app |
| [**alfonsoHR98/herdr-apple-music**](https://github.com/alfonsoHR98/herdr-apple-music) | 0 | Controls macOS Music via osascript JXA with no API keys, adding cover art, ±10s seek, local/catalog search, and ctrl-s playlist adds. | Apple Music (lib & catalog) | Sidebar footer (92px/0px) | macOS; Automation (no auth) |
| [**dogebonker/herdr-player**](https://github.com/dogebonker/herdr-player) | 0 | Plays YouTube via yt-dlp/mpv with 14-day cache, Spotify via YouTube or spotify_player, and local/.m3u audio with EQ and Winamp .wsz skins. | YouTube, Spotify, local/.m3u | Floating (folds to 1 line) | macOS; none (Prem. opt.) |
| [**slashpot/herdr-mods**](https://github.com/slashpot/herdr-mods) | 0 | Bridges macOS MediaRemote (clang) and Windows 11 PowerShell to control and hotkey-switch Apple Music, Spotify, Podcasts, and browser tabs. | OS media & browser tabs | Sidebar bottom block | macOS 15.4+ / Win 11; perm |
| [**a88as/herdify**](https://github.com/a88as/herdify) | 0 | Controls macOS Spotify via AppleScript with curl artwork, seek/volume bars, shuffle/repeat, an in-UI move button, and folded-sidebar collapse. | Spotify (desktop app) | Sidebar, bar, or floating | macOS; Spotify app + perm |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-now-playing-bars-and-media-players)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-now-playing-bars-and-media-players)

### Herdr app games, timers and break-time extras

*15 projects. In-window games, chess, timers, reminders, and tech feeds built into Herdr for use while coding agents run.*

| Project | Stars | What it does | Category | Placement | Agent Integration |
|---|--:|---|---|---|---|
| [**Ghamza-Jd/herdr-lichess**](https://github.com/Ghamza-Jd/herdr-lichess) | 3 | Docks a 380px Lichess chess panel for 20-theme puzzles, live TV, AI levels 1-8, quick-pairing, premoves, chat, and last-10-game review. | Chess (Lichess) | Right panel (380px) | None (manual panel) |
| [**adamentwistle/herdr-crawlspace**](https://github.com/adamentwistle/herdr-crawlspace) | 2 | Launches a 3-level grid FPS ending at the Brood Queen boss, with agent-turn crates, G-key blocked banners, and auto-pause on terminal focus. | 3-level FPS game | Overlay dialog (92%×92%) | Turn crates, G-key banner |
| [**adamentwistle/herdr-jumpy-critter**](https://github.com/adamentwistle/herdr-jumpy-critter) | 2 | Runs a one-button pixel flappy game past terminal-card stacks with up to 3 turn shields, G-key jumps, focus pause, and shared best scores. | Flappy arcade game | Overlay dialog (62%×94%) | Turn shields, G-key jump |
| [**jsainthilaire/herdr-pomodoro**](https://github.com/jsainthilaire/herdr-pomodoro) | 2 | Tracks Classic, Deep work, and 52/17 pomodoros with daily tomato stats and click-to-jump break alerts for Claude Code, Codex, and pi. | Pomodoro timer | Tab-bar chip + side panel | Break alerts, click-to-jump |
| [**ryanthedev/herdr-time**](https://github.com/ryanthedev/herdr-time) | 2 | Displays a strftime clock, stopwatches, countdowns, and one-off, daily, or weekday reminders with animated icons and red focus-border alerts. | Clock, timers & reminders | Status bar + popover/card | Manual or agent-requested |
| [**dmazlum/herdr-feed**](https://github.com/dmazlum/herdr-feed) | 1 | Rotates cached tech news, tips, and kitty-graphics clips in a Rust 38% split pane that auto-opens while agents work and closes when idle. | Tech cards & video feed | 38% split + switch window | Auto-opens while agent works |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-games-timers-and-break-time-extras)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-games-timers-and-break-time-extras)

### Herdr app mail, calendar, chat and watchlist panels

*13 projects. Herdr panels beside terminals for stock and crypto watchlists, paper trading, Mattermost chat, and project tasks.*

| Project | Stars | What it does | Services | Auth / Privacy | UI Placement |
|---|--:|---|---|---|---|
| [**fatwang2/Pulse · herdr**](https://github.com/fatwang2/Pulse/tree/main/herdr) | 127 | Tracks Yahoo stocks and Binance crypto with intraday sparklines, open/high/low views, ticker add/remove controls, and refresh/pause hotkeys. | Yahoo Finance, Binance Spot | No auth; local state | Right dock or short strip |
| [**jordan13p/wickline**](https://github.com/jordan13p/wickline) | 3 | Shows Yahoo, Binance, Finnhub (15-30s), and TWSE quotes with price-age labels, reordering, and source/key toggles across responsive layouts. | Yahoo/Binance/Finnhub/TWSE | No auth; opt. Finnhub key | Pane, table, or 72px band |
| [**dotoridot/paper-trade**](https://github.com/dotoridot/paper-trade) | 3 | Simulates KRW KOSPI/KOSDAQ trades in Python via Naver Finance with candle charts, order books, flows, and manual or Claude Code execution. | Naver Finance, Claude Code | No market key; Claude CLI | Full Herdr tab panel |
| [**dev-gvs/herdr-mattermost**](https://github.com/dev-gvs/herdr-mattermost) | 1 | Streams Mattermost channels, threads, and drafts over WebSocket with search, posting, editing, reactions, uploads, and an optional Jira inbox. | Mattermost, Jira (optional) | Server + token; Jira conf | Side panel, pane, or window |
| [**blastin-dev/clocktopus-cli · apps/cli/herdr**](https://github.com/blastin-dev/clocktopus-cli/tree/main/apps/cli/herdr) | 1 | Displays Clocktopus tasks by status in a repo, worktree, and tab tree, letting you open branch worktrees or focus and resume agent sessions. | Clocktopus CLI | CLI login; no panel creds | Sidebar tree + task panel |

**[All 13 projects →](catalog/03-herdr-app-mods.md#herdr-app-mail-calendar-chat-and-watchlist-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-mail-calendar-chat-and-watchlist-panels)

### Herdr app mod managers, updaters and launchers

*17 projects. Tools that list, install, update, toggle, configure, and launch Herdr app mods and layouts.*

| Project | Stars | What it does | Capabilities | Source | UI Placement |
|---|--:|---|---|---|---|
| [**wapenshaw/herdr-customize**](https://github.com/wapenshaw/herdr-customize) | 10 | Opens a Rust Customize screen (Ctrl/Cmd+Shift+Y) to edit themes, keybindings, and layouts, browse GitHub mods, and check herdr-core updates. | List, browse, core updates | GitHub, bundled, local | Customize (Ctrl/Cmd+Shift+Y) |
| [**jslowack/herdr-ranch**](https://github.com/jslowack/herdr-ranch) | 3 | Renders tab-bar buttons via the mod-buttons layout and bundles issues, PR, and ranch-review mods for worktree agents and Claude Code review. | Tab-bar launch, install.sh | GitHub, local | Tab bar (mod-buttons) |
| [**s16777216/herdr-mod-manager**](https://github.com/s16777216/herdr-mod-manager) | 3 | Opens a 740x620 window (Alt+M) or mods-nav-btn to search, duplicate shipped mods, hot-swap slots, and toggle mods via mods-disabled. | Enable, hot-swap, duplicate | Local, disabled & shipped | Window (Alt+M) + sidebar |
| [**adamentwistle/herdr-mod-toggles**](https://github.com/adamentwistle/herdr-mod-toggles) | 2 | Lists local mods offline via ls and herdr-app status in a 280px top-bar popup (ctrl-shift-o), marking open mods to open or close on click. | List, open/close mods | Local (ls, status, offline) | Top-bar popup (ctrl-shift-o) |
| [**gadenbuie/herdr-mod-tab-host**](https://github.com/gadenbuie/herdr-mod-tab-host) | 2 | Adds tab-bar buttons beside Files and Changes from mod.json, reconciles the side panel via layout.set, and backs up layouts via wire.py. | Auto-discover, tab launch | Local mod.json in mods/ | Tab bar + side panel stack |
| [**manastalukdar/herdr-pkg**](https://github.com/manastalukdar/herdr-pkg) | 2 | Installs, updates, adopts, and removes mods and layouts via UI or pkg.py, browsing herdr.dev, flagging key conflicts, and keeping local edits. | List, install, update, adopt | GitHub, herdr.dev, local | Overlay (Alt+Shift+P) + bar |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-mod-managers-updaters-and-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-mod-managers-updaters-and-launchers)

---

## 4. Agent status, MCP and notifications

*62 projects in 6 subcategories. Status reporters, MCP servers, chat bridges and alerts that connect agents to herdr-core.* Full list: [catalog/04-status-mcp-and-notifications.md](catalog/04-status-mcp-and-notifications.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4).

**Top 12 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Links a 340px Herdr panel and TestFlight iPhone app via a Go orchestrator to speak updates and steer Claude Code, Codex, or DeepSeek by voice. |
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 24 | Tails DeepSeek Harness v4 zstd JSONL journals read-only, emitting OSC 7501 to herdr-core and writing agents.json for herdr-app. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Provides the bub-herdr Python monorepo plugin to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Exposes 18 FS, patch, Git, and test tools over an OAuth Cloudflare Worker endpoint to manage local Herdr workspaces and dispatch coding agents. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks offline Spanish TTS alerts on CPU via a Herdr TUI plugin, status-bar mod, Pi extension, and OpenCode plugin, plus remote audio over SSH. |
| [**decocms/chat**](https://github.com/decocms/chat) | 10 | Pairs Herdr workspaces with deco.chat rooms via TypeScript CLI and MCP, opening Claude Code or Codex per room and polling unread messages. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Registers DSH Desktop and web sessions as hc terminals in herdr-core with live status updates and two-way approval prompt sync. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Wraps ~35 herdr CLI commands in 7 stdio tools to manage local or remote herdr TUI and hc agents, plus 5 read-only transcript search tools. |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 4 | Mounts in running dsh web processes to emit OSC 7501 root and child records and accept terminal steering, /approve, and /reject. |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 3 | Connects MCP clients to Herdr and hc agents via a hosted outbound WebSocket relay with zero inbound ports to stream status and message them. |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo CLI and Rovo Dev CLI on macOS and Linux using event hooks and state scans, reporting via pane report-agent and OSC 7501. |
| [**gillesdandrea/bob-shim**](https://github.com/gillesdandrea/bob-shim) | 3 | Wraps the IBM Bob binary with a shell shim and hooks to emit OSC 7501 states to herdr-core and Rex, plus Herdr launch and resume. |

### MCP and ACP bridges for AI clients

*8 projects. Expose local or remote Herdr panes, workspaces, and coding agents to ChatGPT, Claude, Grok, and other MCP clients.*

| Project | Stars | What it does | AI Clients | MCP Tools | Runtime / Install |
|---|--:|---|---|---|---|
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Exposes 18 FS, patch, Git, and test tools over an OAuth Cloudflare Worker endpoint to manage local Herdr workspaces and dispatch coding agents. | ChatGPT, Claude, Grok | 18 (FS, Patch, Git, test) | Rust + CF Worker (Release) |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Wraps ~35 herdr CLI commands in 7 stdio tools to manage local or remote herdr TUI and hc agents, plus 5 read-only transcript search tools. | Claude Code | 7 `herdr_*`, 5 `necromancy_*` | TS / Bun (Claude plugin) |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 3 | Connects MCP clients to Herdr and hc agents via a hosted outbound WebSocket relay with zero inbound ports to stream status and message them. | ChatGPT, Claude, Claude Code | List/msg, wait_for_agent | Node ≥22.13 (npm: peerband) |
| [**nytafar/herdr-spawn**](https://github.com/nytafar/herdr-spawn) | 1 | Starts coding agents in hc spaces or herdr panes via MCP with an optional web UI, returning Claude Code Remote Control links or live terminals. | — | spawn_agent, agent_session… | Python / uv (pyproject.toml) |

**[All 8 projects →](catalog/04-status-mcp-and-notifications.md#mcp-and-acp-bridges-for-ai-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=mcp-and-acp-bridges-for-ai-clients)

### Bridges to other terminals and agent platforms

*14 projects. Connect Herdr workspaces and herdr-core terminals to Tern, Rex, deco.chat, Mux-Swarm, and external agents.*

| Project | Stars | What it does | Bridged Platform | Synced Entities | Transport |
|---|--:|---|---|---|---|
| [**decocms/chat**](https://github.com/decocms/chat) | 10 | Pairs Herdr workspaces with deco.chat rooms via TypeScript CLI and MCP, opening Claude Code or Codex per room and polling unread messages. | deco.chat rooms | Rooms, workspaces, messages | CLI & MCP (HTTP/OAuth) |
| [**DarkoKuzmanovic/tern-herd**](https://github.com/DarkoKuzmanovic/tern-herd) | 2 | Displays and steers a herdr-core tree of Claude Code and Codex terminals in Tern via a Luau plugin with 4 status filters and an Activity inbox. | Tern terminal | Terminals, status, inbox | Tern Luau plugin -> hc CLI |
| [**yjsoon/herdrex-bridge**](https://github.com/yjsoon/herdrex-bridge) | 2 | Maps live herdr-core terminals into titled Rex windows via Python, syncing two-way I/O and resizes with --observe, --once, and --dry-run. | Rex terminal multiplexer | Sessions, windows, I/O | hc + Rex CLIs on PATH |
| [**M1racleShih/herdr-agent-bridge**](https://github.com/M1racleShih/herdr-agent-bridge) | 1 | Routes Hermes Agent and Grok Bot to Pi and Codex CLI in herdr-core via Python, keeping threads while verifying git diffs and test exit codes. | Hermes Agent & Grok Bot | Sessions, diffs, tests | herdr-bridge CLI -> hc CLI |
| [**jnotsknab/muxswarm-herdr-integrations**](https://github.com/jnotsknab/muxswarm-herdr-integrations) | 1 | Streams Mux-Swarm status and subagents to Herdr via Python hooks, /herdr commands, and herdr_* tools with 5 layouts, 3 mods, and 2 hc templates. | Mux-Swarm | Sessions, subagents, files | Hooks, loopback HTTP, hc |
| [**yycholla/herdr-rex-bridge**](https://github.com/yycholla/herdr-rex-bridge) | 0 | Opens Rex sessions, windows, and terminals as Herdr spaces, tabs, and panes via a Rust bridge and 2 sidebar mods, preserving I/O and resize. | Rex servers | Servers, spaces, tabs, panes | hc --via + Unix socket |

**[All 14 projects →](catalog/04-status-mcp-and-notifications.md#bridges-to-other-terminals-and-agent-platforms)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=bridges-to-other-terminals-and-agent-platforms)

### Agent status reporters and telemetry exporters

*22 projects. Report coding-agent lifecycle states via OSC 7501, plugins, or hooks and export live session feeds.*

| Project | Stars | What it does | Agents | Signal Source | Output Format |
|---|--:|---|---|---|---|
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 24 | Tails DeepSeek Harness v4 zstd JSONL journals read-only, emitting OSC 7501 to herdr-core and writing agents.json for herdr-app. | DeepSeek Harness (dsh) | DSH v4 JSONL.zstd logs | OSC 7501, agents.json |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Provides the bub-herdr Python monorepo plugin to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. | bub chat | Bub chat plugin (bub-herdr) | OSC 7501 |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Registers DSH Desktop and web sessions as hc terminals in herdr-core with live status updates and two-way approval prompt sync. | DeepSeek Harness (DSH) | DSH plugin (Desktop & web) | hc terminals (herdr-core) |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 4 | Mounts in running dsh web processes to emit OSC 7501 root and child records and accept terminal steering, /approve, and /reject. | DeepSeek Harness (dsh web) | dsh web plugin + socket | OSC 7501 (root & child) |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo CLI and Rovo Dev CLI on macOS and Linux using event hooks and state scans, reporting via pane report-agent and OSC 7501. | Rovo CLI, Rovo Dev CLI | Rovo hooks + state scan | report-agent + OSC 7501 |
| [**gillesdandrea/bob-shim**](https://github.com/gillesdandrea/bob-shim) | 3 | Wraps the IBM Bob binary with a shell shim and hooks to emit OSC 7501 states to herdr-core and Rex, plus Herdr launch and resume. | IBM Bob (2.1.0) | Bob hooks + CLI shim | OSC 7501 |
| [**jakobbeyer/herdr-kharka**](https://github.com/jakobbeyer/herdr-kharka) | 2 | Syncs local herdr-core events via a Rust daemon into a kharka replica, enriching Claude Code with context_tokens and git branches. | Any hc agent + Claude Code | hc stream + Claude JSONL | kharka replica (herdr/) |

**[All 22 projects →](catalog/04-status-mcp-and-notifications.md#agent-status-reporters-and-telemetry-exporters)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=agent-status-reporters-and-telemetry-exporters)

### Chat bots, messaging bridges and webhook alerts

*9 projects. Push agent alerts to chat or webhook channels and relay two-way replies, approvals, and prompts back to Herdr.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Platforms | Two-Way & UI | Runtime & Install |
|---|--:|---|---|---|---|
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Bridges Telegram topics to Claude Code, Codex, or pi in Herdr, relaying replies, transcribed voice, files, and worktree/diff commands. | Telegram | Topics, buttons, voice, cmds | JS Node 18+ · herdr plugin |
| [**yatping/herdr-push**](https://github.com/yatping/herdr-push) | 2 | Pushes Herdr blocked/idle/error alerts with 8-line output to Discord, Slack, ntfy, Bark, webhooks, and Telegram with choice buttons and /keys. | Telegram, Discord, Slack +3 | TG replies, buttons, /keys | Go 1.26+ · brew / binary |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Polls Herdr TUI panes to alert Telegram, Discord, and Slack in parallel, relaying menu/(y/n) buttons and editing alerts in place once selected. | Telegram, Discord, Slack | Menus, (y/n), in-place edit | JS (0 deps) · TUI plugin |
| [**THL-AI/herdr-link**](https://github.com/THL-AI/herdr-link) | 1 | Maps Herdr spaces to rooms and tabs to threads via Discord, Telegram, or JSON-RPC with approval/form buttons, tab control, and an app bar mod. | Discord, Telegram, JSON-RPC | Threads, Allow/Deny & forms | TS (Node 24) · npm + init |
| [**paper3300/herdr-slackbot**](https://github.com/paper3300/herdr-slackbot) | 0 | Connects Claude Code and Codex to Slack Socket Mode on Windows with one DM thread per agent, App Home, /herdr modals, and approval buttons. | Slack (DM & App Home) | DM threads, Home, modals | Python 3.11+ (Win) · bridge |

**[All 9 projects →](catalog/04-status-mcp-and-notifications.md#chat-bots-messaging-bridges-and-webhook-alerts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=chat-bots-messaging-bridges-and-webhook-alerts)

### Voice control, dictation and audio alerts

*5 projects. Steer agents by voice, dictate into panes, and play spoken updates or audio alerts on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Mode | Speech Engine | Surfaces & Agents |
|---|--:|---|---|---|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Links a 340px Herdr panel and TestFlight iPhone app via a Go orchestrator to speak updates and steer Claude Code, Codex, or DeepSeek by voice. | Voice control, TTS updates | Gemini Live, GPT Live | Panel, iPhone; Claude/Codex |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks offline Spanish TTS alerts on CPU via a Herdr TUI plugin, status-bar mod, Pi extension, and OpenCode plugin, plus remote audio over SSH. | Spanish TTS status alerts | Kyutai Pocket TTS, Phonon | Herdr TUI/app, Pi, OpenCode |
| [**shanev/herdr-voice**](https://github.com/shanev/herdr-voice) | 1 | Steers Herdr agents by voice via Hermes or Vux, spawns isolated git worktrees, and ships TUI/herdr-core skills plus a desk-alerts plugin. | Voice control & desk alerts | — | Herdr TUI/core; all agents |

**[All 5 projects →](catalog/04-status-mcp-and-notifications.md#voice-control-dictation-and-audio-alerts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=voice-control-dictation-and-audio-alerts)

### Remote access and SSH helpers

*4 projects. Forward ports and OAuth logins over SSH, view remote files, bridge herdr-core via Dev Tunnels, and control remote Linux GUIs.*

| Project | Stars | What it does | Transport | Key Features | OS Support |
|---|--:|---|---|---|---|
| [**jeffarese/herdr-remote-open**](https://github.com/jeffarese/herdr-remote-open) | 1 | Forwards localhost ports and OAuth callbacks over SSH to a Mac browser and shows remote images, Markdown, and screenshots in a floating viewer. | SSH | Ports, OAuth, image viewer | macOS |
| [**Syndim/herdr-devtunnel**](https://github.com/Syndim/herdr-devtunnel) | 1 | Bridges remote hc sessions to loopback over owner-only Microsoft Dev Tunnels without SSH, registering and reconnecting Herdr client machines. | Microsoft Dev Tunnels | Bridge hc, reconnect | Linux, macOS, Windows |
| [**TolemyW/bash-screen**](https://github.com/TolemyW/bash-screen) | 0 | Drives remote Ubuntu 22.04+ or Debian 12+ GUI apps over SSH via accessibility-tree refs, screenshot fallback, and a live Herdr preview pane. | SSH | GUI control, live preview | Ubuntu 22.04+ / Debian 12+ |

**[All 4 projects →](catalog/04-status-mcp-and-notifications.md#remote-access-and-ssh-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=remote-access-and-ssh-helpers)

---

## 5. Worktrees, sessions, editors and terminal

*88 projects in 13 subcategories. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.* Full list: [catalog/05-worktrees-sessions-and-editors.md](catalog/05-worktrees-sessions-and-editors.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5).

**Top 14 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Annotates Git, jj, and hg diffs, files, and plans in a Go TUI with word-diff, blame gutter, and Claude Code, Codex, OpenCode, and Pi plugins. |
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 397 | Toggles a persistent per-tab Neovim sidebar with a LazyVim-keyed tree, fuzzy picker, and review annotations sent to Pi, Claude Code, or Codex. |
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 308 | Derives Herdr tab and pane titles via a Go plugin from Git branches, processes, or agent topics for 6 agents with no LLM, keeping custom names. |
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Groups Claude Code and Codex CLI sessions under workspace and worktree trees in a JS sidebar with sticky done/question cues and 3 idle tiers. |
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors multi-repo branches, worktrees, diffs, and stashes in a Rust ratatui TUI or VS Code extension, opening or focusing live Herdr panes. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Routes Ctrl+h/j/k/l across Vim/Neovim wincmd splits into adjacent Herdr panes at edges via process-info with jq or herdr-app pane.go. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Opens Go diff, document, and approval prompts for Claude Code and Codex, emitting OSC 7501 cues and sending comments, answers, and approvals. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Summarizes pane tasks to name local/remote tabs and workspaces via Pi, OpenCode, or OpenAI-compatible APIs and local rules in a Bun LaunchAgent. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Surfaces Field Status and agents needing attention in a Python TUI tab or hc desktop pane, jumping to panes or launching new agents via CLI. |
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Scans Herdr, tmux, or Rex viewports for disk-verified file:line paths and URLs, picking targets in a Television popup to open in a side split. |
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Tracks pane context %, cache hit rates, 5h/7d/30d quotas, toast warnings, and PAYG API spend in Go from local logs every 15s or per turn. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Replaces Herdr's Changes panel with grouped Git status, syntax-highlighted diffs, inline staging and commits, branch logs, and Neovim editing. |
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | Merges active workspaces, Sesh-style TOML sessions, and zoxide history to launch local or remote spaces with previews and sesh/sesh-last mods. |
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr tabs, splits, folders, and chats into Rex and auto-resumes 17 coding agents after server restarts (Shell, Homebrew). |

### Neovim, Vim and terminal-editor setups

*6 projects. Neovim and Vim plugins, pane navigators, and daemons connecting editors to Herdr panes and coding agents.*

| Project | Stars | What it does | Editor | Integration | Herdr Support |
|---|--:|---|---|---|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 397 | Toggles a persistent per-tab Neovim sidebar with a LazyVim-keyed tree, fuzzy picker, and review annotations sent to Pi, Claude Code, or Codex. | Neovim >= 0.10 | Sidebar, picker, annotations | Herdr app 0.1.11+ & TUI |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Routes Ctrl+h/j/k/l across Vim/Neovim wincmd splits into adjacent Herdr panes at edges via process-info with jq or herdr-app pane.go. | Vim & Neovim | Split/pane edge navigation | TUI >=0.7; app (manual) |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 34 | Spawns real Herdr, Rex, tmux, or Zellij panes for Neovim splits, floats, and tabs via a Rust daemon sharing buffers, registers, and LSPs. | Neovim >= 0.12 | Splits/floats/tabs as panes | TUI, app (+Rex/tmux/Zellij) |
| [**takagiy/herdr-core.nvim**](https://github.com/takagiy/herdr-core.nvim) | 1 | Manages herdr-core repo spaces in a Neovim sidebar with status icons, cwd sync, OS alerts, and restore for Claude Code, Codex, and 6 more CLIs. | Neovim >= 0.11 | Sidebar, cwd sync, restore | herdr-core (hc on PATH) |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#neovim-vim-and-terminal-editor-setups)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=neovim-vim-and-terminal-editor-setups)

### VS Code, Emacs, Obsidian and prompt-editor bridges

*5 projects. Editor plugins and prompt apps that embed, monitor, or drive Herdr agents and spaces from outside the terminal.*

| Project | Stars | What it does | Target App | Direction | Herdr Support |
|---|--:|---|---|---|---|
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 4 | Embeds Herdr in Emacs via ghostel, vterm, or eat, showing live herdr.sock agent states, spaces, and Overview, Changes, and Files views. | Emacs | Two-Way | Herdr app (herdr.sock) |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Composes multi-line prompts in a Tauri Linux AppImage and sends them as single Ctrl+Enter blocks to Herdr, tmux, or Orca without telemetry. | Prompt Editor (Linux) | Editor->Herdr | Herdr (also tmux, Orca) |
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 2 | Docks a Herdr sidebar in Obsidian to launch local or SSH agents as live terminal tabs or Markdown Claude Code views with prompt queueing. | Obsidian | Two-Way | Both (herdr & herdr-core) |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#vs-code-emacs-obsidian-and-prompt-editor-bridges)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=vs-code-emacs-obsidian-and-prompt-editor-bridges)

### Workspace pickers, launchers and session managers

*10 projects. Searchable pickers, launchers, and cross-multiplexer managers for opening and switching Herdr workspaces and sessions.*

| Project | Stars | What it does | Mode | Multiplexers | Lang / Install |
|---|--:|---|---|---|---|
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | Merges active workspaces, Sesh-style TOML sessions, and zoxide history to launch local or remote spaces with previews and sesh/sesh-last mods. | Fuzzy picker & manager | Herdr TUI & App | Go / herdr plugin |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 24 | Manages sessions and Claude, Codex, OpenCode, Pi, and Gemini agents in a Python stdlib UI with previews, one-key jumping, and light/dark themes. | Sidebar & dashboard | tmux, Zellij, Herdr | Python / standalone script |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 17 | Queries live workspace metadata, pane output, and SQLite archives via a TUI plugin and uv app mod to jump to panes or resume archived sessions. | Search picker & resumer | Herdr TUI & App | Python / herdr plugin |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Detects .vscode/tasks.json, package.json, Cargo.toml, and Makefile tasks, expands variables, and runs them in a new tab, split, or terminal. | Fuzzy task launcher | Herdr TUI & App | Rust & JS / herdr plugin |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Starts tmuxinator-compatible YAML configs in tmux, Herdr TUI, or Herdr app (hc) via a 64 KB C binary linking only libyaml and libc. | Declarative launcher | tmux, Herdr TUI, App | C / install.sh or nix |

**[All 10 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-pickers-launchers-and-session-managers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=workspace-pickers-launchers-and-session-managers)

### Workspace restore, agent resume and session forks

*14 projects. Save and restore Herdr workspaces, hibernate idle agents, and auto-resume coding sessions across restarts.*

| Project | Stars | What it does | Agents | Triggers | State Preserved |
|---|--:|---|---|---|---|
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr tabs, splits, folders, and chats into Rex and auto-resumes 17 coding agents after server restarts (Shell, Homebrew). | 17 (Codex, OpenCode+) | Auto (Rex restart, hooks) | Layout, History, Cwd |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 12 | Saves and relaunches layouts, allowlisted programs, and 5 agent chats daemon-free via Rust TUI plugin or app mod, with TUI/app migration. | 5 (Claude, Codex, Gemini+) | Auto (events/hooks), Manual | Layout, History, Cwd, Progs |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free 150-500 MB each, keeping panes open to resume via a Go popup panel or CLI. | Claude Code, Codex, OpenCode | Manual (panel/CLI/actions) | History, Cwd, Pane mapping |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Snapshots tabs, splits, commands, and Claude Code chats via Python mod and TUI plugin, with pane previews and systemd pre-sleep auto-save. | Claude Code | Manual, systemd pre-sleep | Layout, History, Cwd, Cmds |
| [**hmu332233/herdr-agent-restart**](https://github.com/hmu332233/herdr-agent-restart) | 3 | Restarts idle Claude, Codex, Grok, or Agy agents in-pane via JS TUI plugin (prefix+r) or app mod to fix broken layouts or stuck updates. | Claude, Codex, Grok, Agy | Manual (prefix+r, app mod) | History, Cwd (same pane) |
| [**emiwltz/pi-personal**](https://github.com/emiwltz/pi-personal) | 3 | Runs a persistent TypeScript Pi daemon in Herdr Core that restarts on crashes or reboots, with a pp menu, Telegram, and Claude/Codex helpers. | Pi (spawns Claude, Codex) | Auto (crash/reboot), pp | History, Memory, Active work |

**[All 14 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-restore-agent-resume-and-session-forks)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=workspace-restore-agent-resume-and-session-forks)

### Multi-plugin bundles, icons and themes

*4 projects. Multi-plugin suites, color themes, and icon packs extend and style Herdr terminal and desktop workspaces.*

| Project | Stars | What it does | Bundle Contents | Herdr Surface | Install Method |
|---|--:|---|---|---|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Bundles 5 Rust TUI plugins sharing a herdr-client socket API: agent inbox, fzf/commands.toml palette, git-glance popup, runner, and zen mode. | 5 Rust TUI plugins | Herdr TUI | just (via plugins.py) |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Provides Flexoki light and dark JSON themes for Herdr desktop (v0.1.18) plus auto, light, and dark 19-token TOML palettes for the TUI (v0.9.0). | 5 themes (2 JSON, 3 TOML) | App 0.1.18 + TUI 0.9.0 | make install / install-tui |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Unifies 8 bash plugins (hub, inbox, dispatch, fleet, landing, second opinion, stuck detector, cleanup) with live counts and desktop app mods. | 8 bash plugins + app mods | Terminal + Desktop App | herdr plugin install / link |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#multi-plugin-bundles-icons-and-themes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=multi-plugin-bundles-icons-and-themes)

### Git worktree and multi-repo workspace tools

*5 projects. Helpers that automate Git worktree setup, dependency prep, PR checkouts, and Herdr workspaces.*

| Project | Stars | What it does | Auto-Setup | Herdr Workspace | Cleanup / Merge |
|---|--:|---|---|---|---|
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Registers a JS/Python3 git post-checkout hook (preserving Husky) to copy .env/.vscode/, run async setup commands, and add a Herdr app panel. | post-checkout: .env + cmds | No (companion app panel) | Hook uninstall only |
| [**bfreed/herdr-corral**](https://github.com/bfreed/herdr-corral) | 1 | Provisions worktrees via Python with .env, CoW deps, 4100-4199 port leases, and 3 Herdr TUI tabs for Hermes, Claude Code, Codex, and OpenCode. | .env, CoW deps, start agent | Agent, shell & server tabs | hwt cleanup (merge check) |
| [**cirdes/herdr-reviewq**](https://github.com/cirdes/herdr-reviewq) | 1 | Polls GitHub via gh every 60s (Rust/launchd) to create per-PR worktrees, run setup, and open a Herdr workspace and Portuguese review/CI panel. | 60s PR poll + setup cmds | Workspace + review/CI panel | Auto-removes (15m grace) |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#git-worktree-and-multi-repo-workspace-tools)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=git-worktree-and-multi-repo-workspace-tools)

### Live diff reviewers and turn checkpoints

*4 projects. Live diff reviewers and turn checkpoints for inspecting, annotating, and sending feedback on agent edits.*

| Project | Stars | What it does | Review Mode | Agent Feedback | Surface |
|---|--:|---|---|---|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Annotates Git, jj, and hg diffs, files, and plans in a Go TUI with word-diff, blame gutter, and Claude Code, Codex, OpenCode, and Pi plugins. | Inline line/file annotations | Structured stdout on quit | TUI tab/split, app overlay |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Folds reviewed hunks across turns for Claude Code and Codex in Rust, with line threads, browser/phone Explore, and run-ahead forking. | Folded hunks & line threads | Thread replies & Explore | Herdr TUI & browser Explore |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Snapshots the working tree at Herdr turn boundaries via a TypeScript Hunk extension, reloading Hunk --watch with C/x/X/S checkpoint keys. | Turn-boundary checkpoints | Hunk notes (c) & CLI | Hunk live window (TUI ext) |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#live-diff-reviewers-and-turn-checkpoints)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=live-diff-reviewers-and-turn-checkpoints)

### Git status, pull request and issue panels

*7 projects. Monitor multi-repo Git status, edit and stage diffs, manage PRs and issues, and badge session PRs in Herdr.*

| Project | Stars | What it does | Git & PR | Herdr Surface | Stack & Deps |
|---|--:|---|---|---|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors multi-repo branches, worktrees, diffs, and stashes in a Rust ratatui TUI or VS Code extension, opening or focusing live Herdr panes. | Multi-repo diffs, stashes | TUI/VS Code (detects Herdr) | Rust (crates.io/install.sh) |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Replaces Herdr's Changes panel with grouped Git status, syntax-highlighted diffs, inline staging and commits, branch logs, and Neovim editing. | Status, diffs, MD/img, logs | Changes panel & TUI split | Rust; nvim (inline edit) |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists open GitHub, GitLab, and self-hosted PRs/MRs and issues with checks in a Herdr side pane to merge, close, or run agent review and fixes. | GitHub/GitLab PRs & issues | Side pane (TUI & desktop) | JavaScript (Herdr plugin) |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks Claude Code and Codex sidebar rows with open, merged, or closed PR icons via gh and adds a Changes PR split and workspace/session tree. | Session PR badges & tree | Sidebar $pr & right split | Rust; gh, git, Herdr 0.9+ |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#git-status-pull-request-and-issue-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=git-status-pull-request-and-issue-panels)

### File managers, link openers and in-pane previews

*7 projects. Extract paths and links from panes or transcripts, embed split-pane browsers, and preview diagrams or images.*

| Project | Stars | What it does | Preview Types | Pane Behavior | Dependencies |
|---|--:|---|---|---|---|
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Scans Herdr, tmux, or Rex viewports for disk-verified file:line paths and URLs, picking targets in a Television popup to open in a side split. | Files in tv (optional bat) | Modal popup -> side split | Python 3.11+, fd, nvim, tv |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 50 | Embeds a Rust Chrome split for Claude Code, Codex, OpenCode, or Pi, intercepting local/LAN links and exposing console, network, and screenshots. | Web pages (live view & tabs) | Opens as split beside agent | Herdr >=0.9, Chrome/Chromium |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 8 | Pulls paths and URLs from panes or Claude Code JSONL transcripts into an fzf popup or herdr-app mod to open in browsers, editors, or Finder. | Files in fzf (optional bat) | Popup picker -> tab or GUI | zsh, fzf, jq (optional bat) |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Watches Claude Code and Codex transcripts to render live Mermaid diagrams and images offline via Kitty graphics or Chromium with zoom and pan. | Mermaid diagrams, images | Plugin tab, split, browser | Node 22.12+, Herdr/Kitty gfx |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#file-managers-link-openers-and-in-pane-previews)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=file-managers-link-openers-and-in-pane-previews)

### Pane navigation, tiled overviews and keybinding helpers

*4 projects. Utilities for navigating panes and workspaces, focusing pane links, and learning Herdr shortcuts.*

| Project | Stars | What it does | Function | Herdr Surface | Language / Install |
|---|--:|---|---|---|---|
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Tracks Herdr key-vs-mouse usage with missed-hotkey toasts, a Learn these progress panel, one-click key binding, and a collapsed shortcut sheet. | Shortcut coach & cheatsheet | App | JavaScript · Herdr mod |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | Maps Ctrl+H/J/K/L for prefix-free pane jumps, wraps Ctrl+J/K from grid edges into sidebar workspaces, and shows a top-right position toast. | Pane & workspace navigation | — | JS · herdr plugin install |
| [**CodeForBreakfast/herdr-pane-links**](https://github.com/CodeForBreakfast/herdr-pane-links) | 0 | Focuses panes across tabs and workspaces when you Ctrl-click herdr.invalid URLs from HERDR_PANE_ID, with host/session scope and error toasts. | Ctrl-click pane link focus | Both | Shell, Python · herdr-plugin |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#pane-navigation-tiled-overviews-and-keybinding-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=pane-navigation-tiled-overviews-and-keybinding-helpers)

### Sidebar agent grouping, attention and approval overlays

*9 projects. Sidebar trees, fleet overlays, and monitors group agents by workspace and surface waiting, failed, or approval prompts.*

| Project | Stars | What it does | Surface | Attention Cues | Jump & Reply |
|---|--:|---|---|---|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Groups Claude Code and Codex CLI sessions under workspace and worktree trees in a JS sidebar with sticky done/question cues and 3 idle tiers. | Herdr TUI sidebar plugin | Done/question, 3-tier idle | — |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Opens Go diff, document, and approval prompts for Claude Code and Codex, emitting OSC 7501 cues and sending comments, answers, and approvals. | Terminal review & OSC 7501 | OSC 7501 permission/question | Comments, answers, approvals |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Surfaces Field Status and agents needing attention in a Python TUI tab or hc desktop pane, jumping to panes or launching new agents via CLI. | Workspace tab & hc pane | Needs you & Field Status | Jump to pane, launch agent |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Tracks slow zsh/bash/fish commands in Rust across TUI and desktop sidebars with timers, sticky errors, 20s auto-clear, and keylock 🔒 badges. | TUI & desktop sidebar | Sticky errors, timer, 🔒 | — |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Renders a Rust workspace fleet view and Claude Code/Codex session graphs in overlays, splits, or tabs with a failure lens and focus restore. | TUI fleet, overlay/split/tab | Failure lens & hook checks | Open graph, restore focus |

**[All 9 projects →](catalog/05-worktrees-sessions-and-editors.md#sidebar-agent-grouping-attention-and-approval-overlays)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=sidebar-agent-grouping-attention-and-approval-overlays)

### Automatic tab and workspace namers

*6 projects. Tools that rename Herdr tabs, panes, and workspaces from Git branches, processes, session titles, or AI summaries.*

| Project | Stars | What it does | Naming Source | Targets Renamed | LLM / Local |
|---|--:|---|---|---|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 308 | Derives Herdr tab and pane titles via a Go plugin from Git branches, processes, or agent topics for 6 agents with no LLM, keeping custom names. | Git, process, agent topic | Herdr tabs & panes | Local heuristics (no LLM) |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Summarizes pane tasks to name local/remote tabs and workspaces via Pi, OpenCode, or OpenAI-compatible APIs and local rules in a Bun LaunchAgent. | AI summary & process rules | Local/remote tabs/workspaces | Pi, OpenCode, OpenAI-compat |
| [**zee-sh/herdr-auto-rename**](https://github.com/zee-sh/herdr-auto-rename) | 0 | Renames single-agent Herdr tabs and pane border labels from Claude Code /rename session titles via Go hooks and a pane.updated socket watcher. | Agent session (/rename) | Tabs & pane border labels | Local title parsing (no LLM) |
| [**cokekitten/pi-recap**](https://github.com/cokekitten/pi-recap) | 0 | Generates AI recap titles on /recap or idle in a TypeScript Pi extension, syncing session, Herdr, hc, and tmux labels with 8s-backoff failover. | AI activity recap title | Session, Herdr/hc, tmux | Pi-configured LLM + fallback |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#automatic-tab-and-workspace-namers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=automatic-tab-and-workspace-namers)

### Quota, context and system resource monitors

*7 projects. Sidebar meters, status bars, and panes track agent context, provider quotas, API spend, and system CPU, RAM, or disk.*

| Project | Stars | What it does | Metrics | Providers | Display Surface |
|---|--:|---|---|---|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Tracks pane context %, cache hit rates, 5h/7d/30d quotas, toast warnings, and PAYG API spend in Go from local logs every 15s or per turn. | Context, cache, quota, cost | Claude, Codex +4, PAYG APIs | Sidebar, pane, TUI plugin |
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 34 | Measures per-space CPU% and RAM%, battery, and disk every 5s in Rust on Linux, macOS, and Windows, folding worktrees into parent totals. | CPU%, RAM%, battery, disk | — | Sidebar, bar, pane, title |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 1 | Groups context into <25%/25–50%/>50% pills in a 32px panel with hover token counts and click-to-jump using Python stdlib dock.py. | Context % buckets & tokens | Claude, Codex, Antigravity | Sidebar panel, float window |
| [**EMRahman/herdr-usage-monitor**](https://github.com/EMRahman/herdr-usage-monitor) | 0 | Pins allowance % and reset badges, opening a Cmd+U modal with pace burndown and D/W/M/Y token charts from local logs in TypeScript/Bun. | Allowance, burndown, history | Claude, Codex, Cursor +4 | Sidebar, tab bar, modal |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#quota-context-and-system-resource-monitors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=quota-context-and-system-resource-monitors)

---

## 6. Apps, clients and installation

*158 projects in 22 subcategories. Desktop, mobile and web clients, companion apps and installers for herdr-core.* Full list: [catalog/06-apps-and-installation.md](catalog/06-apps-and-installation.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6).

**Top 19 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,404 | Manages Herdr 1/2 and tmux sessions with bundled herdr-core, Git worktrees, split panes, unified diffs, PRs, browser previews, and mods. |
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,350 | Installs daily-updated Herdr app, herdr-core, and TUI alongside Claude Code, Codex, and Amp on macOS and Linux via Nix packages and a devshell. |
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,734 | Tracks Claude Code, Codex, and OpenCode in an installable PWA with push alerts, tappable prompts, git diffs, and WalkyTalky messaging. |
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 958 | Supervises Claude Code and Codex across Herdr TUI, Core, Tmux, and Rex on iOS 18+ with QR pairing, encrypted push, and Live Activities. |
| [**nwverse/persona**](https://github.com/nwverse/persona) | 477 | Drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI across Herdr, Orca, Paseo, and Cindy with one-tap approvals and handoffs. |
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 395 | Relays multi-machine Herdr, herdr-core, herdr-app, and OpenCode agents to a phone web app via WebRTC, Cloudflare Tunnel, or Tailscale. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 161 | Connects iPhone, iPad, and Android to Herdr for Claude Code, Codex, OpenCode, Pi, and Antigravity CLI with chat, change review, and opt-in push. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 140 | Renders Luau desktop apps in Rust and GPUI with live hot-reload for splits, toolbars, explorer, and diffs, plus one-click herdr-core setup. |
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Renders local/SSH Herdr, tmux, and Zellij sessions in libghostty, sorting waiting agents first, reconnecting SSH, and creating kwt worktrees. |
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Aggregates local and SSH Herdr hosts on desktop or phone to monitor and answer agents across Town, Board, Spaces, Files, Changes, and Chat. |
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 75 | Turns Claude, Codex, pi, Antigravity, and Grok tabs into Markdown chats with a Needs-you queue, Overview grid, and a Tailscale mobile page. |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 75 | Streams Herdr, herdr-core, Claude Code, Codex, OpenCode, and GitHub Copilot to a desktop/mobile PWA with a TUI plugin to open and share panes. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 68 | Pipes hc JSON-RPC over a Noise E2EE mesh to sync spaces, panes, and status-grouped agent sessions across Electron, browser PWA, and phones. |
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Displays an urgency-colored server badge in the QML Omarchy bar, listing local and saved SSH sessions so clicking any row opens that agent. |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 59 | Composes Ghostty, browser, and Markdown panels in spatial herdr-core workspaces with a c11 hc CLI adapter, agent skills, and sidebar alerts. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Runs Claude, Codex, Cursor, agy, and pi in restart-safe herdr-core PTYs from Kanban cards with Git worktrees, YAML workflows, and diff review. |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 41 | Controls herdr-core locally or via SSH in a Rust TUI sharing Herdr configs, with splits, zoom, floating shells, Peek, and SSH image paste. |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 41 | Tracks local Herdr, Ovis, and Claude Code panes on a board, flagging needs-input, active, quiet, or finished states to jump to a pane on click. |
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked counts in a liquid-glass notch or pill with Metal ripple, Herdr/Ghostty/tmux focus, rename, and kill. |

### Native macOS terminal clients

*6 projects. Native macOS apps for Herdr and herdr-core terminal sessions with attention tracking, host switching, and workspace tools.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | UI & Engine | hc & SSH | Built-in Extras |
|---|--:|---|---|---|---|
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Renders local/SSH Herdr, tmux, and Zellij sessions in libghostty, sorting waiting agents first, reconnecting SSH, and creating kwt worktrees. | Swift, libghostty 1.4.0 | Herdr, tmux, Zellij; SSH | Git worktrees via kwt |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 59 | Composes Ghostty, browser, and Markdown panels in spatial herdr-core workspaces with a c11 hc CLI adapter, agent skills, and sidebar alerts. | Swift, Ghostty panels | herdr-core (hc), c11 hc CLI | Browser, Markdown panels |
| [**rarce/wooloo**](https://github.com/rarce/wooloo) | 14 | Connects in SwiftUI to local/SSH Herdr Spaces with sounds, toasts, unread marks, file/Markdown editing, Git diffs, and ssh -L port forwarding. | Swift, SwiftUI | Herdr server, SSH (-L fwd) | File editor, Git diff, MD |
| [**contursofran/contr**](https://github.com/contursofran/contr) | 2 | Monitors herdr-core in Go and MyGo with a top-notch prompt inbox, agent-hierarchy sidebar, worktree file tree, and Claude/Codex usage meters. | Go, MyGo native UI | hc required; Servers panel | Worktree tree, usage meters |

**[All 6 projects →](catalog/06-apps-and-installation.md#native-macos-terminal-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=native-macos-terminal-clients)

### Herdr app forks and custom builds

*5 projects. Downstream Herdr forks and patched builds add custom workspace panes, native previews, code review, or new OS targets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Key Changes | Target OS | Install / Build |
|---|--:|---|---|---|---|
| [**NakiriYuuzu/Yuzora**](https://github.com/NakiriYuuzu/Yuzora) | 8 | Runs persistent Claude Code, Codex, and Pi sessions with yuzora-shell-tabs splits for IntelliJ-style Git, editing, databases, and SSH/SFTP. | Git, editor, DB & SSH splits | macOS, Win, Linux (exp.) | GitHub Releases (v0.1.4) |
| [**ruchira-edirisinghe/zendr**](https://github.com/ruchira-edirisinghe/zendr) | 3 | Packages a Herdr desktop app, daemon, and TUI adding an agent status sidebar, notifications drawer for waiting agents, and code reviewer. | Notifications & code review | Win x64/ARM64, macOS ARM64 | Release zip + install.ps1 |
| [**obqyuxi/herdr-universal-preview**](https://github.com/obqyuxi/herdr-universal-preview) | 1 | Patches Herdr v0.1.14 with nativeView previews (PDFKit/Quick Look/AVKit), CEF Chromium browser, tabs-plus, and an encrypted HarmonyOS bridge. | nativeView API, ddup-bridge | macOS (Apple Silicon) | Build from source only |

**[All 5 projects →](catalog/06-apps-and-installation.md#herdr-app-forks-and-custom-builds)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=herdr-app-forks-and-custom-builds)

### Desktop agent-team and chat apps

*5 projects. Desktop clients for managing Herdr agent chats, attention queues, Kanban boards, and team dockets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Primary UX | Platforms | Tech Stack |
|---|--:|---|---|---|---|
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 75 | Turns Claude, Codex, pi, Antigravity, and Grok tabs into Markdown chats with a Needs-you queue, Overview grid, and a Tailscale mobile page. | Chat, Needs-you, tab cards | macOS, Linux (Herdr mod) | Swift, SwiftUI |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Runs Claude, Codex, Cursor, agy, and pi in restart-safe herdr-core PTYs from Kanban cards with Git worktrees, YAML workflows, and diff review. | Kanban, Daily Briefing, PTYs | macOS, Linux, Android | Rust, libghostty-vt, SQLite |
| [**captjt/wheelhouse**](https://github.com/captjt/wheelhouse) | 3 | Records Claude, Codex, Antigravity, and Pi on Herdr and Rex as signed dockets with phone chat, blind PR reviews, and Linear-triggered builds. | Dockets, inbox, team share | macOS (+ mobile web UI) | Rust, SwiftUI, mobile web |

**[All 5 projects →](catalog/06-apps-and-installation.md#desktop-agent-team-and-chat-apps)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=desktop-agent-team-and-chat-apps)

### Windows, Linux and cross-platform desktop clients

*11 projects. Desktop, browser, and TUI clients run Herdr and herdr-core workspaces across Windows, Linux, macOS, and phones.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Platforms | Tech Stack | herdr-core / SSH |
|---|--:|---|---|---|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,404 | Manages Herdr 1/2 and tmux sessions with bundled herdr-core, Git worktrees, split panes, unified diffs, PRs, browser previews, and mods. | macOS, Linux, Windows | Rust, GPUI | Herdr 1 & 2, SSH, tmux |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 140 | Renders Luau desktop apps in Rust and GPUI with live hot-reload for splits, toolbars, explorer, and diffs, plus one-click herdr-core setup. | — | Rust, GPUI (Rune), Luau | herdr-core (1-click) |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 68 | Pipes hc JSON-RPC over a Noise E2EE mesh to sync spaces, panes, and status-grouped agent sessions across Electron, browser PWA, and phones. | Desktop, Browser, Phone | TS, Electron, libghostty | hc JSON-RPC / Noise mesh |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 41 | Controls herdr-core locally or via SSH in a Rust TUI sharing Herdr configs, with splits, zoom, floating shells, Peek, and SSH image paste. | Linux, macOS (x64/arm64) | Rust (TUI) | herdr-core, local & SSH |
| [**getshepherd/shepherd**](https://github.com/getshepherd/shepherd) | 16 | Tracks Claude Code and Codex wait durations and macOS notification approvals for Herdr workspaces with folded worktrees, diffs, and a file tree. | macOS, Linux | Rust, GPUI, libghostty-vt | Herdr TUI, exp. hc, SSH |

**[All 11 projects →](catalog/06-apps-and-installation.md#windows-linux-and-cross-platform-desktop-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=windows-linux-and-cross-platform-desktop-clients)

### Desktop tray and Linux bar widgets

*4 projects. System-tray, overlay, and Linux bar widgets that surface live Herdr agent states and jump to active panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Target / Surface | Tracked Scope | Jump Target |
|---|--:|---|---|---|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Displays an urgency-colored server badge in the QML Omarchy bar, listing local and saved SSH sessions so clicking any row opens that agent. | Omarchy bar (QML) | Local + SSH Herdr servers | Click row/agent to open |
| [**shu-go/hcagents**](https://github.com/shu-go/hcagents) | 0 | Renders an always-on-top Wails v3 overlay and tray for herdr-app and hc agents with pinned groups and subagent trees to switch tabs or peek. | Win/Mac/Linux tray, overlay | herdr-app, hc + subagents | Space/tab; peek subagent |
| [**jmmaranan/omarchy-herdr-core**](https://github.com/jmmaranan/omarchy-herdr-core) | 0 | Tracks claude, codex, agy, and pi across herdr-app and hc terminals in an Omarchy Quickshell bar, jumping to split panes with Hyprland focus. | Omarchy bar (Quickshell) | herdr-app + hc terminals | Space/tab/pane + Hyprland |

**[All 4 projects →](catalog/06-apps-and-installation.md#desktop-tray-and-linux-bar-widgets)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=desktop-tray-and-linux-bar-widgets)

### iPhone and iPad clients

*9 projects. Native iOS and iPadOS apps connect to Herdr agents over SSH, Tailscale, or LAN for chat and terminal control.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Transport | UI Mode | Distribution |
|---|--:|---|---|---|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 958 | Supervises Claude Code and Codex across Herdr TUI, Core, Tmux, and Rex on iOS 18+ with QR pairing, encrypted push, and Live Activities. | SSH | Chat + live terminal | App Store, TestFlight, Src |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 161 | Connects iPhone, iPad, and Android to Herdr for Claude Code, Codex, OpenCode, Pi, and Antigravity CLI with chat, change review, and opt-in push. | SSH, Tailscale | Chat + remote terminals | App Store, Source |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Renders Ghostty-powered terminals for herdr-core on iOS 26+ via Secure Enclave or FIDO2 SSH with herdr spaces, tabs, and one-tap prompt replies. | SSH | Terminal (libghostty-vt) | TestFlight, Source |
| [**cunderw/driverr**](https://github.com/cunderw/driverr) | 10 | Connects iPhone and iPad to herdr and tmux over SSH with native SwiftUI views and a Needs You chat approval inbox. | SSH (herdr & tmux) | SwiftUI chat + terminal | App Store (free) |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 9 | Drives Claude, Cursor, and Codex in Herdr TUI or Core on iOS 17+ iPhone and iPad with split views, Compose, dictation, and photo uploads. | SSH, Tailscale | Terminal + Compose/Timeline | TestFlight, Source |

**[All 9 projects →](catalog/06-apps-and-installation.md#iphone-and-ipad-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=iphone-and-ipad-clients)

### Android clients

*15 projects. Android apps that monitor Herdr and herdr-core workspaces, inspect terminals or chat feeds, and answer prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Transport | Interface | Reply & Approval |
|---|--:|---|---|---|---|
| [**makefunstuff/herdr-android**](https://github.com/makefunstuff/herdr-android) | 20 | Connects to Herdr and herdr-core via SSH QR pairing to sort tasks, view PR checks, answer approval cards, and open terminal or browser panes. | SSH (e.g. Tailscale) + QR | Task/chat UI + terminal | Approval cards & chat reply |
| [**nimrc/bellterm**](https://github.com/nimrc/bellterm) | 9 | Renders Herdr workspaces and split panes with libghostty-vt over SSH jump hosts, OpenSSH certs, and background needs-input notifications. | SSH + jump hosts & certs | Split panes (libghostty-vt) | Tap agent to jump to pane |
| [**finik/shepherd**](https://github.com/finik/shepherd) | 6 | Auto-detects herdr-core or Herdr TUI sockets over SSH to show a chat-only feed and option pager for Claude Code, Codex, OpenCode, Pi, and muse. | SSH (hc / TUI auto-detect) | Chat & prompt UI (no term) | Option pager, OK & chat |
| [**tajchert/flocket**](https://github.com/tajchert/flocket) | 3 | Connects via ssh host hc connect to federated multi-host machines, pairing a status list with pinch-zoom libghostty terminals and extra keys. | SSH (ssh host hc connect) | Status + libghostty term | Status list -> type in term |
| [**HoneyPaptan/simple**](https://github.com/HoneyPaptan/simple) | 2 | Runs Claude Code, OpenCode, and Cursor via a Go daemon over Tailscale/LAN pinned TLS with diff review, offline queuing, and Allow/Deny alerts. | Tailscale / LAN (Go + TLS) | Chat/diff cards + terminal | Allow/Deny & chat queue |
| [**trevarj/goatr**](https://github.com/trevarj/goatr) | 1 | Connects Android 10+ devices to herdr-core via E2E iroh tunnels or pinned SSH, bundling a Zagal client, desktop pairing bridge, and Nix flake. | iroh E2E or pinned SSH | — | — |

**[All 15 projects →](catalog/06-apps-and-installation.md#android-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=android-clients)

### Cross-platform mobile clients and relays

*9 projects. iOS and Android clients with optional desktop or web views that reach coding agents via direct links, tunnels, or relays.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Platforms | Relay / Transport | Push / Voice / Pair |
|---|--:|---|---|---|---|
| [**nwverse/persona**](https://github.com/nwverse/persona) | 477 | Drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI across Herdr, Orca, Paseo, and Cindy with one-tap approvals and handoffs. | iOS/Android/Web/Mac/Watch/VP | — | CarPlay voice |
| [**Crosery/herdr-pocket**](https://github.com/Crosery/herdr-pocket) | 9 | Links Claude Code, Codex, Gemini CLI, OpenCode, and OMP over encrypted P2P to a split chat/xterm workbench with worktrees and voiceprint lock. | iOS/Android/Harmony/Desk/Web | Host daemon + relay + P2P | Voice, 7-state notices |
| [**juanibiapina/herdr-mobile**](https://github.com/juanibiapina/herdr-mobile) | 3 | Controls Claude Code and Pi over SSH via herdr-core connect using ~/.ssh/authorized_keys, with JavaScript UI mods on Android (not yet iOS). | iOS, Android | Direct SSH, no relay | Manual SSH key copy |
| [**0xroylee/herdr-mobile-app**](https://github.com/0xroylee/herdr-mobile-app) | 0 | Pairs an Expo client with a Bun bridge for herdr-core and herdr-app agents via Tailscale Serve HTTPS or a Noise-protected Cloudflare Tunnel. | iOS, Android, Web (Expo) | Bun + Tailscale/Cloudflare | QR code & pairing link |
| [**FaintGhost/herdr-nsgo**](https://github.com/FaintGhost/herdr-nsgo) | 0 | Manages Claude Code, Codex, Antigravity, Pi, and OMP in pure Go + NSGo v0.4 with Chat and VT terminal views, Git diffs, and Ed25519 TOFU keys. | Android/iOS/macOS/Linux/Win | CorePool mux + relay | Alerts, dictation, QR pair |

**[All 9 projects →](catalog/06-apps-and-installation.md#cross-platform-mobile-clients-and-relays)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=cross-platform-mobile-clients-and-relays)

### macOS menu bar agent trackers

*8 projects. Swift macOS menu bar trackers that surface Herdr agent states and jump straight to agent panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Agents | Click-to-Jump | Sound & Alerts |
|---|--:|---|---|---|---|
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Tracks Herdr TUI and herdr-core streams in a SwiftUI/AppKit menu bar app, rolling up sub-agents and jumping to Herdr, Ghostty 1.4+, or Kero. | Herdr TUI, herdr-core | Herdr, Ghostty 1.4+, Kero | — |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Displays braille spinner, !N, and ✓N indicators on macOS 14+ with 5 grouped states, remote machine/task/age rows, and Reduce Motion support. | Herdr.app, herdr-core | Opens agent in Herdr.app | — |
| [**akiarostami/herdbar**](https://github.com/akiarostami/herdbar) | 1 | Tracks Claude Code on macOS 15+ with color-coded counts, expandable messages, custom banners, per-kind sounds, and per-agent mute rules. | Claude Code (herdr-core) | Click/shortcut; read-only | Banners, alerts, sounds |
| [**olohmann/herdr-core-bar**](https://github.com/olohmann/herdr-core-bar) | 1 | Subscribes to local and remote herdr-core events on macOS 27+ for 8 agents with Copilot credits, shared read state, and Recent/By Space sort. | Copilot, Claude, Codex +5 | Focuses pane & terminal | Sends notifications |

**[All 8 projects →](catalog/06-apps-and-installation.md#macos-menu-bar-agent-trackers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=macos-menu-bar-agent-trackers)

### macOS notch panels and floating widgets

*6 projects. MacBook notch panels and floating overlays for watching, focusing, and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Anchor | Reply / Approve | Agents |
|---|--:|---|---|---|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked counts in a liquid-glass notch or pill with Metal ripple, Herdr/Ghostty/tmux focus, rename, and kill. | Notch drop / floating pill | No (focus, rename, kill) | Claude, OpenCode, Codex +2 |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Expands in 0.1s from a macOS 13+ notch or menu bar with breathing edge glows to approve permissions and answer AskUserQuestion prompts. | Notch Island / menu-bar | Yes (approve, multi-select) | Herdr, Claude Code |
| [**Hariketsu/herdr-perch**](https://github.com/Hariketsu/herdr-perch) | 0 | Colors a macOS 14+ Apple-silicon notch pixel by urgency, peeks stacked cards, groups 4 states on hover, and focuses Herdr TUI or app on click. | Notch / top-edge panel | No (one-click focus) | Herdr, Claude Code, Codex |
| [**cagriy/herdr-notch-releases**](https://github.com/cagriy/herdr-notch-releases) | 0 | Distributes Herdr Notch macOS DMG installers via GitHub Releases (latest v2.3.0) and hosts appcast.xml and appcast-v2.xml update feeds. | — | — | Herdr |

**[All 6 projects →](catalog/06-apps-and-installation.md#macos-notch-panels-and-floating-widgets)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=macos-notch-panels-and-floating-widgets)

### Web workbenches and agent boards

*5 projects. Browser status boards and web workbenches for tracking, answering, and jumping to local or remote Herdr agent sessions.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Core Views | Hosts | Stack |
|---|--:|---|---|---|---|
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Aggregates local and SSH Herdr hosts on desktop or phone to monitor and answer agents across Town, Board, Spaces, Files, Changes, and Chat. | Town, Board, Term, Files+ | Local + SSH (Unix & Win) | TypeScript / Node.js 22+ |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 41 | Tracks local Herdr, Ovis, and Claude Code panes on a board, flagging needs-input, active, quiet, or finished states to jump to a pane on click. | Status board (pane jump) | Local only | JavaScript / Node.js |
| [**ChrisSku/briardr**](https://github.com/ChrisSku/briardr) | 2 | Steers Herdr, Claude Code, and Codex agents in a PWA with live terminal peeking, file/PDF views, Git diff comments, dev Preview, and Web Push. | Board, Term, Diffs, Preview | Single host (Mac/Linux) | Rust + Svelte (PWA) |

**[All 5 projects →](catalog/06-apps-and-installation.md#web-workbenches-and-agent-boards)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=web-workbenches-and-agent-boards)

### Phone web dashboards and chat apps

*17 projects. Phone-friendly web dashboards, chat UIs, and control pads for monitoring Herdr agents and replying to prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | UX Style | Reply & Voice | Transport & Auth |
|---|--:|---|---|---|---|
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,734 | Tracks Claude Code, Codex, and OpenCode in an installable PWA with push alerts, tappable prompts, git diffs, and WalkyTalky messaging. | Dashboard + chat | Buttons, keys, Whistle voice | Tailscale tailnet |
| [**luiscleto/shepherdr**](https://github.com/luiscleto/shepherdr) | 26 | Monitors Herdr TUI and desktop spaces by status, opens real terminals, and previews, downloads, or deletes files via shepherdr share. | Status dashboard + terminal | Text, shortcuts & files | Tailnet/loopback + passkeys |
| [**lntvan166/paddock**](https://github.com/lntvan166/paddock) | 8 | Triages Herdr agents as needs-you, working, or idle in a PWA with slash autocomplete, push or Telegram alerts, and HTML, PDF, or image viewing. | Grouped triage dashboard | Buttons, keys, text, images | Tailscale or tunnel + code |
| [**arcnessai/arcdr**](https://github.com/arcnessai/arcdr) | 5 | Mirrors Herdr's sidebar tree, stage colors, spaces, tabs, and Claude Code mod annotations in a PWA with QR pairing and tap-to-answer replies. | Herdr sidebar list + chat | Tap-to-answer choices | Tailscale HTTPS (tailnet) |
| [**AnnasCookies/bordr**](https://github.com/AnnasCookies/bordr) | 5 | Renders 7 harnesses in a push PWA as split-pane terminals or chat with folded tool calls and VS Code highlighting, pinning blocked agents. | Chat + list + terminal mode | Tap, text, dictate, keys | Tailscale (multi-host SSH) |
| [**sroberts/tally**](https://github.com/sroberts/tally) | 1 | Presents Herdr TUI and desktop agents as a home-screen control pad with lit approval keys for Claude Code from a background login service. | Control pad / tile grid | Approve, interrupt, dictate | Tailscale HTTPS, password/QR |

**[All 17 projects →](catalog/06-apps-and-installation.md#phone-web-dashboards-and-chat-apps)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=phone-web-dashboards-and-chat-apps)

### Self-hosted web terminals and session sharing

*6 projects. Self-hosted web terminals and mobile relays share and control Herdr and herdr-core sessions remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Access Control | Transport | Self-Host Stack |
|---|--:|---|---|---|---|
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 395 | Relays multi-machine Herdr, herdr-core, herdr-app, and OpenCode agents to a phone web app via WebRTC, Cloudflare Tunnel, or Tailscale. | Encrypted; 1-use QR link | WebRTC, CF Tunnel, Tailscale | Go/TS web app + relay |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 75 | Streams Herdr, herdr-core, Claude Code, Codex, OpenCode, and GitHub Copilot to a desktop/mobile PWA with a TUI plugin to open and share panes. | — | — | Go 1.26 + React 19; Docker |
| [**afloury/wherdr**](https://github.com/afloury/wherdr) | 20 | Connects to herdr-core via HC_SOCKET for live terminals, transcripts, one-tap replies, project boards, autopilot workflows, and Web Push. | Optional passkey lock | hc Unix socket, Tailscale | Node.js 22 + Nuxt / TS PWA |
| [**nick1udwig/libertty**](https://github.com/nick1udwig/libertty) | 1 | Runs a native-PTY mobile terminal on Linux and Apple Silicon macOS with shell-aware dictation repair, Herdr control, and completion alerts. | Pairing token, allowed hosts | Native PTY, HTTP/Tailscale | Rust + WASM/Node frontend |

**[All 6 projects →](catalog/06-apps-and-installation.md#self-hosted-web-terminals-and-session-sharing)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=self-hosted-web-terminals-and-session-sharing)

### Hardware controllers, wearables and desk displays

*7 projects. Monitor and steer Herdr agents from desk displays, mice, game controllers, and wearables.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Hardware | Controls & Feedback | Companion Daemon |
|---|--:|---|---|---|---|
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | Renders cross-host Herdr states, heatmaps, and Claude/Codex usage limits on a Wi-Fi ESP32-S3 3.5" touch panel with tap-to-open bell alerts. | ESP32-S3 3.5" touch display | Touch, color states, bell | Herdr mod (mod/herdr-assist) |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Steers Herdr sessions from MX Master 4 (no Logi Options+) and ~60 mice via a macOS radial wheel with haptic alerts to jump or answer prompts. | MX Master 4 (+~60 mice) | Buttons, wheel, haptics | macOS menu bar (standalone) |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 5 | Navigates Herdr panes and approves prompts via Bluetooth DualShock 4 with rumble, orange lightbar alerts, and local whisper.cpp voice input. | PlayStation DualShock 4 | D-pad, ✕, rumble, lightbar | herdr-pad helper + Herdr mod |
| [**gabrielmarcano/agent-watch**](https://github.com/gabrielmarcano/agent-watch) | 1 | Routes Claude Code, OpenCode, and Antigravity prompts over a no-open-port WSS relay to Wear OS, Android, and macOS to allow, deny, or reply. | Wear OS, Android, macOS | Allow/Deny, voice/text reply | Agent Watch Bridge + relay |

**[All 7 projects →](catalog/06-apps-and-installation.md#hardware-controllers-wearables-and-desk-displays)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=hardware-controllers-wearables-and-desk-displays)

### Desktop pets and game-world agent viewers

*4 projects. Animate live Herdr agents as desktop pets, terminal pixel monsters, and 2D/3D village worlds.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | World / Theme | Controls | Stack / Install |
|---|--:|---|---|---|---|
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Animates live Herdr, Claude Code, Codex, and 4 other agent sessions as 2D Pet Street citizens with Three.js 3D and optional Godot worlds. | 2D Pet Street & 3D village | Settings/tray; 3D explore | Tauri v2, Godot; macOS DMG |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Renders 16 click-through macOS pets across 5 Herdr states, running to your pointer with ! when blocked and celebrating done with ✓. | 16 Dock-top macOS pets | Click-through; menu bar | Swift; herdr plugin |
| [**fabandrade88/tamagoxtix · herdr**](https://github.com/fabandrade88/tamagoxtix/tree/main/herdr) | 4 | Draws a procedural terminal pixel monster across 91 work, 77 idle, and 36 cheer scenes with git/repo status, token popups, and 12 palettes. | 38x7 terminal pixel monster | herdr actions; slash cmds | Node 18+; herdr / claude |

**[All 4 projects →](catalog/06-apps-and-installation.md#desktop-pets-and-game-world-agent-viewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=desktop-pets-and-game-world-agent-viewers)

### Agent sandboxes, microVMs and remote hosts

*7 projects. Run and isolate Herdr agents in local containers, cloud sandboxes, and remote server images.*

| Project | Stars | What it does | Isolation | Host / Network | Agents |
|---|--:|---|---|---|---|
| [**feroult/swarmbox**](https://github.com/feroult/swarmbox) | 8 | Isolates 4 agents in rootless Podman on Linux, WSL2, or macOS with sb/wt-* worktrees, herdr-core, :7681 Web Studio, SSH, and Whisper voice. | Rootless Podman 4.3+ | ~/swarmbox; :7681 Web & SSH | Claude, agy, OpenCode, Codex |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Copies a Herdr worktree to a Prized cloud sandbox, runs Claude Code or Codex in tmux, auto-pauses on pane close, and pulls edits via git apply. | Prized cloud sandbox / box | Worktree cp + git apply; SSH | Claude Code, Codex (tmux) |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provisions sandboxes across 10 cloud providers (Daytona, E2B, Modal) via a TypeScript SDK and CLI with Tailscale SSH and OSC 7501 for Herdr. | Cloud SDK (10 providers) | File cp + Tailscale SSH | — |
| [**progamesigner/sleipnir**](https://github.com/progamesigner/sleipnir) | 1 | Bundles herdr, herdr-core, Moshi, code-tunnel, and 3 agents in a non-root Ubuntu s6-overlay Docker/K8s image with Tailscale and GPG unlock. | Docker / s6-overlay image | PVC mounts + Tailscale | Claude, agy, Codex |

**[All 7 projects →](catalog/06-apps-and-installation.md#agent-sandboxes-microvms-and-remote-hosts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=agent-sandboxes-microvms-and-remote-hosts)

### Keep-awake and sleep control helpers

*9 projects. Herdr plugins and app mods that prevent system or display sleep via agent watchers, toggles, timers, or schedules.*

| Project | Stars | What it does | OS Support | Triggers & Modes | Surface |
|---|--:|---|---|---|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 2 | Prevents macOS idle sleep via caffeinate -i in zsh for Herdr TUI and app, offering On, Agent, Off, and Schedule modes via panel, badge, or CLI. | macOS only | Agent, schedule, manual | Plugin panel/badge, CLI |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Places a 76px tab-bar button blocking display/idle sleep via caffeinate -d -i, gnome-session-inhibit, or systemd-inhibit until clicked or quit. | macOS, Linux | Manual click toggle | App tab-bar button |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Runs PID-watched caffeinate in Agent (30s linger), Timer, On/Off, and AC modes, adding pmset closed-lid mode with thermal and battery cutoffs. | macOS only | Agent, AC, timer, manual | Toolbar chip, keys, CLI |
| [**amuif/herdr-keep-awake**](https://github.com/amuif/herdr-keep-awake) | 0 | Blocks sleep on macOS, Linux, and Windows without external dependencies via a status-bar dropdown with Always, When agents run, and Off modes. | macOS, Linux, Windows | Agents run, Always, Off | App status-bar dropdown |
| [**Umupa/herdr-better-awake**](https://github.com/Umupa/herdr-better-awake) | 0 | Adds a 32px status-bar cup blocking system or display+system sleep via caffeinate, systemd-inhibit, or PowerShell in click, agent, or 24h modes. | macOS (Win/Linux untested) | Agents, 24h timer, toggle | Status-bar cup, cmds/keys |

**[All 9 projects →](catalog/06-apps-and-installation.md#keep-awake-and-sleep-control-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=keep-awake-and-sleep-control-helpers)

### Prompt helpers, auto-approvers and credential dialogs

*7 projects. Helpers that save prompt templates, sync instruction files, auto-approve permissions, and hand off interactive prompts.*

| Project | Stars | What it does | Core Function | Safety Rules | Agents |
|---|--:|---|---|---|---|
| [**aryrabelo/gar**](https://github.com/aryrabelo/gar) | 2 | Delegates sudo, ssh, and interactive commands to a human PTY, returning JSON output and exit codes via Herdr gar-run dialogs and hc send. | Human PTY handoff | Human confirm; stop on fail | Any (Herdr / CLI) |
| [**EMRahman/herdr-prompts**](https://github.com/EMRahman/herdr-prompts) | 1 | Adds a Herdr sidebar mod backed by shared.json to paste saved prompts for review, submit with hc send, and reorder entries by drag-and-drop. | Prompt templates & send | Paste-only default | Any (Herdr app pane) |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 1 | Syncs ~/.herdr-md/herdr.md across Claude Code, Codex, Gemini, and Grok from a Herdr editor panel with OS file locking and marked blocks. | Instruction sync & log | OS lock, atomic, markers | Claude, Codex, Gemini, Grok |
| [**moonquddus/cruise-ctrl**](https://github.com/moonquddus/cruise-ctrl) | 0 | Auto-approves Claude Code '❯ 1. Yes' permission prompts with keyboard passthrough as an expect wrapper, Herdr TUI plugin, and desktop app mod. | Auto-approve (Yes) | Only '❯ 1. Yes'; no retry | Claude Code |

**[All 7 projects →](catalog/06-apps-and-installation.md#prompt-helpers-auto-approvers-and-credential-dialogs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=prompt-helpers-auto-approvers-and-credential-dialogs)

### Pane utilities, simulators and service monitors

*4 projects. Run simulators, cluster job monitors, and audio or service utilities directly inside Herdr panes.*

| Project | Stars | What it does | Integration | Controls | Stack & OS |
|---|--:|---|---|---|---|
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays MP3/AAC radio in Rust without ffplay or mpv, with a 6-mode FFT visualizer, Signal View, and Herdr 0.7+ Agent Planets view. | Plugin (0.7+), socket view | v/z/a/q keys, station search | Rust (symphonia/cpal) |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm/PBS clusters over SSH every 20s with a split-pane job table, log/GPU/action side panel, and $scheduler/$slurm sidebar tokens. | Pane, side panel, tokens | r/q keys, click job actions | Slurm/PBS; Linux/macOS/Win |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds an iOS Simulator split pane without Simulator.app, forwarding input and exposing a herdr-ios agent CLI to build, launch, and read logs. | Split pane, + menu, CLI | Tap, scroll, keys, buttons | Rust; macOS, Xcode, AXe |

**[All 4 projects →](catalog/06-apps-and-installation.md#pane-utilities-simulators-and-service-monitors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=pane-utilities-simulators-and-service-monitors)

### Nix flakes and system modules

*4 projects. Nix flakes, overlays, Home Manager, and NixOS modules that package, install, and configure Herdr.*

| Project | Stars | What it does | Packages | Outputs | Config Options |
|---|--:|---|---|---|---|
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,350 | Installs daily-updated Herdr app, herdr-core, and TUI alongside Claude Code, Codex, and Amp on macOS and Linux via Nix packages and a devshell. | App, core, TUI + agents | Flake, overlays, devshell | — |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Builds herdr-app from source without telemetry or self-update, compiles static musl hc on Linux, and validates 211 TUI settings at build time. | App, core (hc), TUI | Flake, HM, NixOS, overlay | programs.herdr (211 TUI) |
| [**rodeyseijkens/herdr-app-nix**](https://github.com/rodeyseijkens/herdr-app-nix) | 1 | Wraps prebuilt Linux x86-64/ARM64 herdr-app releases with hc on PATH, updates every 6h via GitHub Actions, and enables Vulkan and EGL on NixOS. | App, core (hc); no TUI | Flake, HM, NixOS, overlay | NixOS hardware.graphics |

**[All 4 projects →](catalog/06-apps-and-installation.md#nix-flakes-and-system-modules)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=nix-flakes-and-system-modules)

### Environment setups, shell tools and plugin directories

*6 projects. Workspace environment installers, shell helpers, and browsable plugin directories for Herdr.*

| Project | Stars | What it does | Category | Shells & OS | Key Automation |
|---|--:|---|---|---|---|
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | Indexes 981 herdr-plugin GitHub repos every 6 hours into a 19-category browsable directory, with PR overrides in data/overrides.json. | Directory | — | 6h auto-index (981 plugins) |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Maps each git branch to a gwq worktree, Herdr workspace, and Claude Code agent, with a ghq branch-blocking hook and zsh gwt helper. | Installer / Shell Helper | zsh, bash (macOS) | ghq/gwq worktree & hooks |
| [**spfr/tuidev**](https://github.com/spfr/tuidev) | 3 | Installs a Starship/tmux setup with an optional Herdr SSH pack, agents session monitor, and sbx file sandbox for Claude Code and Codex. | Installer / Shell Helper | zsh, bash (macOS, Linux) | Agent TUI, sbx sandbox & SSH |
| [**TH571/herdr-project-toolkit**](https://github.com/TH571/herdr-project-toolkit) | 1 | Splits work from machine-partitioned stores, creates/trashes Herdr app spaces, and syncs skills, AGENTS.md, and Claude Code permissions. | Shell Helper / Installer | bash 3.2+ (macOS) | Work/store & skills sync |

**[All 6 projects →](catalog/06-apps-and-installation.md#environment-setups-shell-tools-and-plugin-directories)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=environment-setups-shell-tools-and-plugin-directories)

### Client SDKs and mod or layout starter templates

*4 projects. Client SDKs for the herdr-core JSON-RPC socket and starter templates for building Herdr layouts and app mods.*

| Project | Stars | What it does | Type & Surface | Language | Install |
|---|--:|---|---|---|---|
| [**marcelomendoncasoares/hc_client**](https://github.com/marcelomendoncasoares/hc_client) | 0 | Connects Dart apps to herdr-core via typed hc JSON-RPC calls, a 15s-heartbeat HcGateway mirror, attach streams, and FakeHcCore test fakes. | Client SDK (hc JSON-RPC) | Dart (pure Dart SDK) | dart pub add hc_client |
| [**oleg-koval/herdr-layout-starter**](https://github.com/oleg-koval/herdr-layout-starter) | 0 | Scaffolds starter-layout.json with a 220px sidebar, Spaces, Agents, and shipped work tabs, plus HERDR_APP_HOME staging, Charter, and Gitleaks. | Layout starter (0.1.16) | JavaScript (Node 24+) | npm ci & install:herdr |
| [**oleg-koval/herdr-mod-starter**](https://github.com/oleg-koval/herdr-mod-starter) | 0 | Scaffolds an agent-status starter-panel mod (main.js, mod.json, domain/summary.js) with HERDR_APP_HOME staging, check:herdr, and Gitleaks. | Mod starter (0.1.16) | JavaScript (Node 24+) | npm ci & install:herdr |

**[All 4 projects →](catalog/06-apps-and-installation.md#client-sdks-and-mod-or-layout-starter-templates)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=client-sdks-and-mod-or-layout-starter-templates)

---

## Resources

- **[Herdr Guide](https://herdr.dev/guide/)**: Prompts and first steps for shaping the Herdr app by asking your agent.
- **[Herdr app agent guide](https://github.com/herdrdev/herdr-app/blob/master/defaults/AGENTS.md)**: The `~/.config/herdr-app/AGENTS.md` file that tells an agent every command, file, and setting it can change (keep personal notes in `AGENTS.local.md`).
- **[Gallery](https://herdr.dev/gallery/)**: Community layouts and mods for the Herdr app, each installable with one line pasted to your agent.
- **[herdr-core](https://herdr.dev/core/) & [Skill](https://github.com/herdrdev/herdr-core/blob/master/skills/herdr-core/SKILL.md)**: The terminal runtime under the app; agents read its manual with `hc --skill` and its OpenRPC schema with `hc schema`.
- **[Herdr Mobile](https://herdr.dev/mobile/)**: Official iPhone, iPad, and Android apps connecting directly to `herdr-core` over SSH.
- **[Interactive Web Explorer](https://yigitkonur.github.io/awesome-herdr/)**: Search, domain/subcategory/era filters, and 1-click agent install prompts ([site/](site/)), backed by live [catalog.json](https://yigitkonur.github.io/awesome-herdr/catalog.json) ([catalog/index.json](catalog/index.json)) and the [awesome-herdr skill](skills/awesome-herdr/SKILL.md).
- **[Field guides](docs/README.md)**: Fact-checked guides for [Herdr app](docs/herdr-app.md), [herdr-core](docs/herdr-core.md), and [Starter stacks](docs/starter-stacks.md) (frozen v1 TUI guides are listed in [docs/README.md](docs/README.md)).

## Reference

- **Agent guides:** Point an agent at `~/.config/herdr-app/AGENTS.md` (plus `AGENTS.local.md`), `hc --skill`, `herdr-app --skill`, or [skills/awesome-herdr/SKILL.md](skills/awesome-herdr/SKILL.md) before changing anything.
- **Agent status & resume:** `herdr-core` reads `idle`, `working`, `done`, `blocked`, and `error` states via OSC 7501 (`printf '\e]7501;state=blocked:app=my-agent\e\\'`) and resumes kept terminals via OSC 7577.
- **OpenRPC & `hc connect`:** `herdr-core` exposes its 36-method OpenRPC API over its local Unix socket / Windows named pipe (`HC_SOCKET` overrides) or stdin/stdout via `hc connect`.
- **Git worktrees & templates:** Use the Herdr app's built-in `worktree` mod (`worktrees.directory` in `settings.json`) and save reusable `hc` role prompts in `~/.config/herdr-core/templates/*.md`.

<!-- herdr-v1:start -->

---

## Herdr v1 (TUI) plugins

Classic **Herdr v1 (`herdr` 0.9.x TUI)** projects (2883 projects across 326 subcategories) were removed from the main Herdr v2 list and moved to **[catalog/v1/README.md](catalog/v1/README.md)** (frozen):

- **[1. Run and orchestrate agents (531)](catalog/v1/01-run-and-orchestrate.md)** — 52 subcategories
- **[3. Connect through MCP and the socket API (289)](catalog/v1/03-mcp-and-socket-api.md)** — 46 subcategories
- **[4. Editor integrations (102)](catalog/v1/04-editors.md)** — 15 subcategories
- **[5. Switch and restore sessions (313)](catalog/v1/05-sessions.md)** — 37 subcategories
- **[6. Worktrees and terminal experience (1059)](catalog/v1/06-worktrees-and-terminal.md)** — 112 subcategories
- **[7. Apps, companion integrations, and installation (577)](catalog/v1/07-apps-and-installation.md)** — 62 subcategories
- **[8. Experimental projects (12)](catalog/v1/08-experimental.md)** — 2 subcategories

<!-- herdr-v1:end -->
