# Awesome Herdr [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Live Explorer](https://img.shields.io/badge/Live_Explorer-Herdr_v2-d40011?style=flat-square)](https://yigitkonur.github.io/awesome-herdr/)

> A curated plain-English index of tools built for **[Herdr](https://herdr.dev/)**, the app and runtime for running coding agents on every machine you own.

<p align="center">
  <a href="https://yigitkonur.github.io/awesome-herdr/" title="Open Awesome Herdr Live Web Explorer">
    <img src="assets/explorer-preview.gif" alt="Awesome Herdr Live Web Explorer — keyboard-first search, inline category comparison tables, verified screenshots, and docked Inspector across 4,645 Herdr v2 projects (click to open)" width="100%">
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

Paste this one line into Claude Code, Codex, Pi, OpenCode, or any agent that can fetch a URL and hash it. Your agent becomes a terminal menu that asks which Herdr you run and what you need, narrows 4,645 tools down to a shortlist, and ends with the install prompts for your picks.

```text
i-have-read-this-prompt-and-let-my-agent-become-a-menu-that-installs-nothing-awesome-herdr-guide-853098c https://yigitkonur.github.io/awesome-herdr/guide/1.1.1.frompt.md
```

```text
┌─ AWESOME HERDR · guide ─────────────────────────────────────
│ start · 4645 tools in 146 lists · Herdr v2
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

The line is a [frompt](https://github.com/frompt-org/frompt), a foreign prompt you adopt on purpose: your agent fetches [the document](prompts/awesome-herdr-guide/1.1.1.frompt.md), checks its SHA-256 against the 7-character digest at the end of the phrase, and answers `ADOPTED: awesome-herdr-guide v1.1.1` before the first menu. Approve the `curl` and `shasum` commands when your agent asks for them, because it needs the exact bytes to check the digest. If your agent only summarizes the page and asks what to do, answer `adopt it`. The menu reads catalog data only and installs nothing; `0` or `disown awesome-herdr-guide` ends it. Read the document before you paste, and find every version with its digest in [prompts/](prompts/README.md).

<!-- frompt:end -->

---

## Contents

1. [Run and orchestrate agents (580)](#1-run-and-orchestrate-agents)
   - [Official Herdr projects and skill (3)](#official-herdr-projects-and-skill)
   - [Skills that teach agents to operate Herdr (35)](#skills-that-teach-agents-to-operate-herdr)
   - [Orchestration skills for lead agents (50)](#orchestration-skills-for-lead-agents)
   - [Orchestration skills for parallel code reviews (22)](#orchestration-skills-for-parallel-code-reviews)
   - [Lead-agent coordinators with worker tabs (47)](#lead-agent-coordinators-with-worker-tabs)
   - [Fleet control planes and CLI harnesses (49)](#fleet-control-planes-and-cli-harnesses)
   - [Role-based agent teams and crew profiles (58)](#role-based-agent-teams-and-crew-profiles)
   - [Subagent spawning, routing and task delegation (41)](#subagent-spawning-routing-and-task-delegation)
   - [Peer messaging, mailboxes and context handoffs (45)](#peer-messaging-mailboxes-and-context-handoffs)
   - [Fleet monitoring dashboards and human-decision queues (26)](#fleet-monitoring-dashboards-and-human-decision-queues)
   - [Task pipelines, code review and approval gates (18)](#task-pipelines-code-review-and-approval-gates)
   - [Automated review and verification pipelines (48)](#automated-review-and-verification-pipelines)
   - [Issue, PR and tracker-driven agent launchers (27)](#issue-pr-and-tracker-driven-agent-launchers)
   - [Kanban and shared task boards for agents (14)](#kanban-and-shared-task-boards-for-agents)
   - [Scheduled routines, prompt queues and event triggers (20)](#scheduled-routines-prompt-queues-and-event-triggers)
   - [Pi subagents and Herdr control extensions (49)](#pi-subagents-and-herdr-control-extensions)
   - [Pi foremen and crews that coordinate workers (28)](#pi-foremen-and-crews-that-coordinate-workers)
2. [Herdr app layouts and themes (848)](#2-herdr-app-layouts-and-themes)
   - [Herdr app multi-layout packs (39)](#herdr-app-multi-layout-packs)
   - [Herdr app compact sidebar and borderless window layouts (45)](#herdr-app-compact-sidebar-and-borderless-window-layouts)
   - [Herdr app layouts with built-in usage and system panels (56)](#herdr-app-layouts-with-built-in-usage-and-system-panels)
   - [Herdr app layouts that look like a code editor (42)](#herdr-app-layouts-that-look-like-a-code-editor)
   - [Herdr app layouts with Files, Changes and Git panels (64)](#herdr-app-layouts-with-files-changes-and-git-panels)
   - [Herdr app layouts with sidebars and project trees (29)](#herdr-app-layouts-with-sidebars-and-project-trees)
   - [Herdr app dark and monochrome minimal layouts (24)](#herdr-app-dark-and-monochrome-minimal-layouts)
   - [Herdr app layouts in named color palettes such as Catppuccin, Nord and Dracula (49)](#herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)
   - [Herdr app glass, islands and floating-card layouts (54)](#herdr-app-glass-islands-and-floating-card-layouts)
   - [Herdr app layouts that imitate operating systems and desktops (28)](#herdr-app-layouts-that-imitate-operating-systems-and-desktops)
   - [Herdr app layouts that imitate apps, websites and hardware devices (37)](#herdr-app-layouts-that-imitate-apps-websites-and-hardware-devices)
   - [Herdr app sci-fi, space, anime and tactical HUD layouts (56)](#herdr-app-sci-fi-space-anime-and-tactical-hud-layouts)
   - [Herdr app cyberpunk, Matrix and neon layouts (32)](#herdr-app-cyberpunk-matrix-and-neon-layouts)
   - [Herdr app pixel-art RPG, retro game and franchise layouts (49)](#herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)
   - [Herdr app fantasy villages, dungeons and adventuring parties (33)](#herdr-app-fantasy-villages-dungeons-and-adventuring-parties)
   - [Herdr app pixel-art offices, buildings and coworker scenes (62)](#herdr-app-pixel-art-offices-buildings-and-coworker-scenes)
   - [Herdr app animated pets, creatures and farm scenes (60)](#herdr-app-animated-pets-creatures-and-farm-scenes)
   - [Herdr app cat and kitten companions (8)](#herdr-app-cat-and-kitten-companions)
   - [Herdr app airport, sports and ship scene layouts (23)](#herdr-app-airport-sports-and-ship-scene-layouts)
   - [Herdr app color themes and theme generators (51)](#herdr-app-color-themes-and-theme-generators)
   - [Herdr app file-icon themes for the Files panel (7)](#herdr-app-file-icon-themes-for-the-files-panel)
3. [Herdr app mods and panels (2217)](#3-herdr-app-mods-and-panels)
   - [Herdr app developer workbench suites with Git, PR and file panels (52)](#herdr-app-developer-workbench-suites-with-git-pr-and-file-panels)
   - [Herdr app workbenches for pull requests and issue trackers (40)](#herdr-app-workbenches-for-pull-requests-and-issue-trackers)
   - [Herdr app agent inbox, session, quota and workspace suites (64)](#herdr-app-agent-inbox-session-quota-and-workspace-suites)
   - [Herdr app workspace suites with usage and quota gauges (30)](#herdr-app-workspace-suites-with-usage-and-quota-gauges)
   - [Herdr app small standalone mod packs without layouts (49)](#herdr-app-small-standalone-mod-packs-without-layouts)
   - [Herdr app mod packs for tabs and panes (24)](#herdr-app-mod-packs-for-tabs-and-panes)
   - [Herdr app Windows, WSL, remote and TUI-bridged mod suites (37)](#herdr-app-windows-wsl-remote-and-tui-bridged-mod-suites)
   - [Herdr app status-column boards such as Needs you, Working and Done (28)](#herdr-app-status-column-boards-such-as-needs-you-working-and-done)
   - [Herdr app multi-agent orchestration and supervisor panels (67)](#herdr-app-multi-agent-orchestration-and-supervisor-panels)
   - [Herdr app agent teams and role assignment panels (46)](#herdr-app-agent-teams-and-role-assignment-panels)
   - [Herdr app panels for external agent supervisors (31)](#herdr-app-panels-for-external-agent-supervisors)
   - [Herdr app Spaces sidebars with worktrees, branches and agent status (56)](#herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)
   - [Herdr app one-list sidebars merging Spaces, tabs and agents (47)](#herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)
   - [Herdr app sidebars grouped by machine and host (18)](#herdr-app-sidebars-grouped-by-machine-and-host)
   - [Herdr app automatic tab and space namers (20)](#herdr-app-automatic-tab-and-space-namers)
   - [Herdr app space folders, groups and tab groups (51)](#herdr-app-space-folders-groups-and-tab-groups)
   - [Herdr app space icons, avatars and sidebar branding (25)](#herdr-app-space-icons-avatars-and-sidebar-branding)
   - [Herdr app pane headers, terminal IDs and agent labels (27)](#herdr-app-pane-headers-terminal-ids-and-agent-labels)
   - [Herdr app closing, pinning and archiving spaces and tabs (24)](#herdr-app-closing-pinning-and-archiving-spaces-and-tabs)
   - [Herdr app interface tweaks and translations (31)](#herdr-app-interface-tweaks-and-translations)
   - [Herdr app inboxes of agents waiting on you (60)](#herdr-app-inboxes-of-agents-waiting-on-you)
   - [Herdr app desktop and phone alerts for finished agents (20)](#herdr-app-desktop-and-phone-alerts-for-finished-agents)
   - [Herdr app go-to popups and number shortcuts for spaces, tabs and agents (22)](#herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)
   - [Herdr app pane focus, movement and resize keys (41)](#herdr-app-pane-focus-movement-and-resize-keys)
   - [Herdr app dialogs that open a repository or branch as a new space (28)](#herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)
   - [Herdr app docks, floating terminals and command launchers (39)](#herdr-app-docks-floating-terminals-and-command-launchers)
   - [Herdr app agent restart, resume and session restore (42)](#herdr-app-agent-restart-resume-and-session-restore)
   - [Herdr app past-session search and history browsers (28)](#herdr-app-past-session-search-and-history-browsers)
   - [Herdr app plan-usage gauges in the status bar (43)](#herdr-app-plan-usage-gauges-in-the-status-bar)
   - [Herdr app per-provider quota and rate-limit panels (56)](#herdr-app-per-provider-quota-and-rate-limit-panels)
   - [Herdr app Claude Code usage and quota panels (9)](#herdr-app-claude-code-usage-and-quota-panels)
   - [Herdr app multi-account switchers and profile launchers (21)](#herdr-app-multi-account-switchers-and-profile-launchers)
   - [Herdr app token, cost and context usage dashboards (36)](#herdr-app-token-cost-and-context-usage-dashboards)
   - [Herdr app machine vitals and resource monitors (33)](#herdr-app-machine-vitals-and-resource-monitors)
   - [Herdr app live diagrams of agents and their helpers (29)](#herdr-app-live-diagrams-of-agents-and-their-helpers)
   - [Herdr app chat views for agent terminals (32)](#herdr-app-chat-views-for-agent-terminals)
   - [Herdr app prompt history, turn summaries and agent timelines (28)](#herdr-app-prompt-history-turn-summaries-and-agent-timelines)
   - [Herdr app Git sidebar for staging, stashing and branch switching (46)](#herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)
   - [Herdr app branch-graph overlays with merge and rebase actions (15)](#herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)
   - [Herdr app code-review panes with inline comments and threads (50)](#herdr-app-code-review-panes-with-inline-comments-and-threads)
   - [Herdr app Plannotator, Roborev and plan-review panes (10)](#herdr-app-plannotator-roborev-and-plan-review-panes)
   - [Herdr app GitHub and GitLab pull request panels (61)](#herdr-app-github-and-gitlab-pull-request-panels)
   - [Herdr app worktree setup and per-worktree helpers (23)](#herdr-app-worktree-setup-and-per-worktree-helpers)
   - [Herdr app file explorers and Files panel upgrades (54)](#herdr-app-file-explorers-and-files-panel-upgrades)
   - [Herdr app Markdown readers and file previewers (59)](#herdr-app-markdown-readers-and-file-previewers)
   - [Herdr app file and content search dialogs (11)](#herdr-app-file-and-content-search-dialogs)
   - [Herdr app editors and open-in-editor actions (30)](#herdr-app-editors-and-open-in-editor-actions)
   - [Herdr app note-taking panes and scratchpads (27)](#herdr-app-note-taking-panes-and-scratchpads)
   - [Herdr app embedded browsers and window viewers (22)](#herdr-app-embedded-browsers-and-window-viewers)
   - [Herdr app diagram, drawing and generated-UI panes (29)](#herdr-app-diagram-drawing-and-generated-ui-panes)
   - [Herdr app copy, quote, selection and dictation helpers (51)](#herdr-app-copy-quote-selection-and-dictation-helpers)
   - [Herdr app Linear issue panels (15)](#herdr-app-linear-issue-panels)
   - [Herdr app GitHub, Jira and self-hosted issue panels (38)](#herdr-app-github-jira-and-self-hosted-issue-panels)
   - [Herdr app spec, plan-file and ticket-file panels (29)](#herdr-app-spec-plan-file-and-ticket-file-panels)
   - [Herdr app project task boards and to-do lists (50)](#herdr-app-project-task-boards-and-to-do-lists)
   - [Herdr app Kanban and drag-and-drop task panels (24)](#herdr-app-kanban-and-drag-and-drop-task-panels)
   - [Herdr app deployment, CI and monitoring panels (18)](#herdr-app-deployment-ci-and-monitoring-panels)
   - [Herdr app container, database and cloud browsers (32)](#herdr-app-container-database-and-cloud-browsers)
   - [Herdr app task runners, simulators and device launchers (23)](#herdr-app-task-runners-simulators-and-device-launchers)
   - [Herdr app dialogs for connecting spaces to other machines (26)](#herdr-app-dialogs-for-connecting-spaces-to-other-machines)
   - [Herdr app panels for design, API and developer tools (22)](#herdr-app-panels-for-design-api-and-developer-tools)
   - [Herdr app skills, MCP and agent config panels (17)](#herdr-app-skills-mcp-and-agent-config-panels)
   - [Herdr app listening-port viewers (15)](#herdr-app-listening-port-viewers)
   - [Herdr app now-playing bars and media players (12)](#herdr-app-now-playing-bars-and-media-players)
   - [Herdr app games, timers and break-time extras (23)](#herdr-app-games-timers-and-break-time-extras)
   - [Herdr app mail, calendar, chat and watchlist panels (21)](#herdr-app-mail-calendar-chat-and-watchlist-panels)
   - [Herdr app mod managers, updaters and launchers (30)](#herdr-app-mod-managers-updaters-and-launchers)
4. [Agent status, MCP and notifications (194)](#4-agent-status-mcp-and-notifications)
   - [MCP and ACP bridges for AI clients (24)](#mcp-and-acp-bridges-for-ai-clients)
   - [Bridges to other terminals and agent platforms (54)](#bridges-to-other-terminals-and-agent-platforms)
   - [Agent status reporters and telemetry exporters (51)](#agent-status-reporters-and-telemetry-exporters)
   - [Chat bots, messaging bridges and webhook alerts (20)](#chat-bots-messaging-bridges-and-webhook-alerts)
   - [Voice control, dictation and audio alerts (24)](#voice-control-dictation-and-audio-alerts)
   - [Remote access and SSH helpers (21)](#remote-access-and-ssh-helpers)
5. [Worktrees, sessions, editors and terminal (239)](#5-worktrees-sessions-editors-and-terminal)
   - [Neovim, Vim and terminal-editor setups (14)](#neovim-vim-and-terminal-editor-setups)
   - [VS Code, Emacs, Obsidian and prompt-editor bridges (31)](#vs-code-emacs-obsidian-and-prompt-editor-bridges)
   - [Workspace pickers, launchers and session managers (29)](#workspace-pickers-launchers-and-session-managers)
   - [Workspace restore, agent resume and session forks (59)](#workspace-restore-agent-resume-and-session-forks)
   - [Multi-plugin bundles, icons and themes (5)](#multi-plugin-bundles-icons-and-themes)
   - [Git worktree and multi-repo workspace tools (23)](#git-worktree-and-multi-repo-workspace-tools)
   - [Live diff reviewers and turn checkpoints (10)](#live-diff-reviewers-and-turn-checkpoints)
   - [Git status, pull request and issue panels (8)](#git-status-pull-request-and-issue-panels)
   - [File managers, link openers and in-pane previews (22)](#file-managers-link-openers-and-in-pane-previews)
   - [Pane navigation, tiled overviews and keybinding helpers (6)](#pane-navigation-tiled-overviews-and-keybinding-helpers)
   - [Sidebar agent grouping, attention and approval overlays (10)](#sidebar-agent-grouping-attention-and-approval-overlays)
   - [Automatic tab and workspace namers (10)](#automatic-tab-and-workspace-namers)
   - [Quota, context and system resource monitors (12)](#quota-context-and-system-resource-monitors)
6. [Apps, clients and installation (567)](#6-apps-clients-and-installation)
   - [Native macOS terminal clients (20)](#native-macos-terminal-clients)
   - [Herdr app forks and custom builds (40)](#herdr-app-forks-and-custom-builds)
   - [Desktop agent-team and chat apps (38)](#desktop-agent-team-and-chat-apps)
   - [Windows, Linux and cross-platform desktop clients (51)](#windows-linux-and-cross-platform-desktop-clients)
   - [Desktop tray and Linux bar widgets (11)](#desktop-tray-and-linux-bar-widgets)
   - [iPhone and iPad clients (22)](#iphone-and-ipad-clients)
   - [Android clients (40)](#android-clients)
   - [Cross-platform mobile clients and relays (31)](#cross-platform-mobile-clients-and-relays)
   - [macOS menu bar agent trackers (19)](#macos-menu-bar-agent-trackers)
   - [macOS notch panels and floating widgets (15)](#macos-notch-panels-and-floating-widgets)
   - [Web workbenches and agent boards (34)](#web-workbenches-and-agent-boards)
   - [Phone web dashboards and chat apps (32)](#phone-web-dashboards-and-chat-apps)
   - [Self-hosted web terminals and session sharing (17)](#self-hosted-web-terminals-and-session-sharing)
   - [Hardware controllers, wearables and desk displays (28)](#hardware-controllers-wearables-and-desk-displays)
   - [Desktop pets and game-world agent viewers (21)](#desktop-pets-and-game-world-agent-viewers)
   - [Agent sandboxes, microVMs and remote hosts (45)](#agent-sandboxes-microvms-and-remote-hosts)
   - [Keep-awake and sleep control helpers (10)](#keep-awake-and-sleep-control-helpers)
   - [Prompt helpers, auto-approvers and credential dialogs (16)](#prompt-helpers-auto-approvers-and-credential-dialogs)
   - [Pane utilities, simulators and service monitors (11)](#pane-utilities-simulators-and-service-monitors)
   - [Nix flakes and system modules (14)](#nix-flakes-and-system-modules)
   - [Environment setups, shell tools and plugin directories (36)](#environment-setups-shell-tools-and-plugin-directories)
   - [Client SDKs and mod or layout starter templates (16)](#client-sdks-and-mod-or-layout-starter-templates)
7. [Resources](#resources)
8. [Reference](#reference)
9. [Herdr v1 (TUI) plugins (2831)](#herdr-v1-tui-plugins)

---

## 1. Run and orchestrate agents

*580 projects in 17 subcategories. Supervisors, delegation tools, coding loops, queues, and reusable workflow packs for running one or many agents.* Full list: [catalog/01-run-and-orchestrate.md](catalog/01-run-and-orchestrate.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1).

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**Yeachan-Heo/oh-my-claudecode**](https://github.com/Yeachan-Heo/oh-my-claudecode) | 41,467 | Launches Claude Code team members in separate Herdr terminals and labels each terminal with its team ID. |
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,841 | Spawns Claude Code, Pi, Codex, and OpenCode agents into Herdr/tmux tabs and treehouse/Orca worktrees via shell skills and ship/scout contracts. |
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 4,452 | Runs the Rust desktop app with per-machine spaces, a sidebar for agent states and worker peeks, and herdr-core persistence across window closes. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,468 | Manages headless persistent terminals via the Rust hc CLI (run --bg, --keep, ls, attach, read, server) that survive disconnects and hc update. |
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 650 | Links Pi sessions via an IPC broker for 1:1 messaging, Pi history entries, turn auto-triggers, guided handovers, and Herdr pane launches. |
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 437 | Coordinates Claude Code, Codex, and Pi via herdr-core (hc) using CodeGraph context, typed guard hooks, and PR acceptance checks. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 308 | Drives oh-my-openagent lanes in Herdr tabs or headless hc sessions on Bun TypeScript with Slack/Discord/Telegram UI and 5-min verification. |
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 154 | Spawns, monitors, and closes split workers from a root Herdr app or TUI pane via hc-agent and herdr-agent with .claude-plugin skills. |
| [**imbo-dev/imbo**](https://github.com/imbo-dev/imbo) | 148 | Opens coding sessions in Herdr Core and connects agents through shared chat. |
| [**DevriesL/huddle**](https://github.com/DevriesL/huddle) | 103 | Connects agents in different Herdr projects so they can exchange questions and tasks. |
| [**vanillagreencom/kendex**](https://github.com/vanillagreencom/kendex) | 99 | Lets orchestration skills control Herdr terminals through a shared runtime that also supports tmux. |
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 89 | Runs parallel Pi subagents in legacy Herdr panes or Herdr Core terminals with a live turn widget, single-turn interrupt, and /worktree handoff. |
| [**btspoony/mstar-harness**](https://github.com/btspoony/mstar-harness) | 75 | Launches parallel coding jobs in background Herdr terminals and waits for their results. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 62 | Manages up to 3 Claude Code delegates in Git worktrees and Herdr tabs via /coordinator, fleet_watch.py (Python), gh CLI, and Markdown notes. |
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 60 | Schedules YAML cron prompts for Claude, Codex, and opencode in fresh git worktrees with per-task models, wake catch-up, and overlap skipping. |
| [**johannstark/claude-agents-hub**](https://github.com/johannstark/claude-agents-hub) | 59 | Tracks Herdr workers and Claude subagents together in a Claude Code sidebar. |
| [**volekerb/hivemill**](https://github.com/volekerb/hivemill) | 58 | Runs Claude Code tasks in persistent Herdr terminals and checks results before merging. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 51 | Provides seven layouts (Board, Call, Chat, Code, Mission, Pasture, Threads), a Ctrl+B tmux-prefix mod, and keys.json for ~/.config/herdr-app. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Installs 39 phase skills across Claude Code, Codex, Droid, Pi, and OpenCode with brief and receipt validation and a Herdr socket lead loop. |
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 44 | Teaches agents to run background jobs via hc run --bg and hc wait, message peers with hc send/read/keys, and use hc exec/file across machines. |

### Official Herdr projects and skill

*3 projects. Official Herdr tools run persistent desktop workspaces, manage headless hc terminals, and supply starter layouts and mods.*

| Project | Stars | What it does | Product Layer | Target OS | Protocol / CLI |
|---|--:|---|---|---|---|
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 4,452 | Runs the Rust desktop app with per-machine spaces, a sidebar for agent states and worker peeks, and herdr-core persistence across window closes. | Desktop app | macOS, Linux, Windows | OSC 7577, SSH, herdr-core |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,468 | Manages headless persistent terminals via the Rust hc CLI (run --bg, --keep, ls, attach, read, server) that survive disconnects and hc update. | Core runtime & CLI | macOS, Linux, Windows | hc (run, ls, attach, read) |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 51 | Provides seven layouts (Board, Call, Chat, Code, Mission, Pasture, Threads), a Ctrl+B tmux-prefix mod, and keys.json for ~/.config/herdr-app. | Example layouts & mods | — | JSON, mods, keys.json |

[Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=official-herdr-projects-and-skill)

### Skills that teach agents to operate Herdr

*35 projects. Installable skills and rule sets teaching coding agents to control Herdr sessions, peers, layouts, and mods.*

| Project | Stars | What it does | Herdr Surface | Install Format | Agents |
|---|--:|---|---|---|---|
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 44 | Teaches agents to run background jobs via hc run --bg and hc wait, message peers with hc send/read/keys, and use hc exec/file across machines. | hc (herdr-core) | Skill dir (skills/hc) | Claude/Codex/pi/Antigravity |
| [**flurdy/agent-skills**](https://github.com/flurdy/agent-skills) | 11 | Teaches agents to manage Herdr terminals and windows through a dedicated skill. | — | — | — |
| [**bext1998/herdr-core-skills**](https://github.com/bext1998/herdr-core-skills) | 9 | Ships SKILL.md and rules/herdr-core.md teaching hc schema/error codes, herdr-app layout/mod/shot ops, and macOS/Linux/Windows/WSL quirks. | hc + herdr-app | SKILL.md + rules + SPEC.md | Claude/Codex/OpenCode +3 |
| [**promovaweb/herdrfy**](https://github.com/promovaweb/herdrfy) | 5 | Guides agents to detect TUI/Desktop positions, reuse tabs while panes fit, and run full commands without aliases, with Portuguese guides/tests. | Herdr TUI + hc + herdr-app | skills/ + guides + tests | Claude Code/Codex/OpenCode |
| [**wyattjoh/skills**](https://github.com/wyattjoh/skills) | 3 | Teaches agents to operate herdr-core terminals and arrange desktop layouts. | — | — | — |
| [**yangyang0507/herdr-skill**](https://github.com/yangyang0507/herdr-skill) | 3 | Replaces polling with hc send and herdr pane run delivery, adding herdr-runtime detection and Bash helper herdr-msg with reply-to/task headers. | hc + herdr-app + Herdr TUI | SKILL.md, Bash, openai.yaml | — |
| [**YosukeIida/personal-agent-skills**](https://github.com/YosukeIida/personal-agent-skills) | 1 | Teaches agents to open worktree spaces and delegate through visible Herdr terminals. | — | — | — |
| [**NAMEWTA/skills-hub**](https://github.com/NAMEWTA/skills-hub) | 1 | Teaches agents in Chinese to launch Herdr Core workers and collect results. | — | — | — |
| [**tiagoornelas/ai-skills**](https://github.com/tiagoornelas/ai-skills) | 1 | Teaches agents to check which Herdr sessions use a worktree before cleanup. | — | — | — |

**[All 35 projects →](catalog/01-run-and-orchestrate.md#skills-that-teach-agents-to-operate-herdr)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=skills-that-teach-agents-to-operate-herdr)

### Orchestration skills for lead agents

*50 projects. Agent skills and runbooks that let a lead session spawn, steer, and verify worker agents via Herdr.*

| Project | Stars | What it does | Agents | Coordinator | Verification |
|---|--:|---|---|---|---|
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 154 | Spawns, monitors, and closes split workers from a root Herdr app or TUI pane via hc-agent and herdr-agent with .claude-plugin skills. | Claude, Codex, Cursor +4 | Root pane + split workers | — |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 24 | Dispatches 3-8 worker swarms across 8 CLIs via Python stdlib with --worktree isolation, decision logs, merge arbitration, and hidden evals. | Claude, Codex, Pi, Grok +4 | Captain + 3-8 swarm | Review, arbitration, evals |
| [**victor-falcon/skills**](https://github.com/victor-falcon/skills) | 17 | Delegates tasks to fresh agents in separate Herdr tabs and Git worktrees. | — | — | — |
| [**RZfive/fangyang-le**](https://github.com/RZfive/fangyang-le) | 12 | Splits one assignment among parallel workers in a separate tiled Herdr tab. | — | — | — |
| [**Hariketsu/herdr-orch**](https://github.com/Hariketsu/herdr-orch) | 12 | Teaches coordinator agents to orchestrate external Codex and Antigravity CLI workers through herdr-core (hc) with bounded delegation, worktree isolation, and independent verification. Includes modular model-profile reference cards. | — | — | — |
| [**jefrykurniaone/grill-to-waves**](https://github.com/jefrykurniaone/grill-to-waves) | 9 | Coordinates ordered agent runs across repositories in Herdr and relays decisions to you. | — | — | — |
| [**Dimabytes/herdr-fleet**](https://github.com/Dimabytes/herdr-fleet) | 4 | Teaches a lead agent to launch parallel Herdr workers from JSON and collect reports. | — | — | — |
| [**dlebech/skills**](https://github.com/dlebech/skills) | 4 | Teaches lead agents to supervise concurrent Herdr runs across local and remote machines. | — | — | — |
| [**telepath-computer/team-skills**](https://github.com/telepath-computer/team-skills) | 4 | Teaches agents to supervise workers in herdr-core terminals with supervisr. | — | — | — |
| [**xphiwork-dot/herdr-skills**](https://github.com/xphiwork-dot/herdr-skills) | 4 | Pairs orchestrator and worker skills for herdr-core and Herdr TUI with scoped worktrees, handoff specs, inbox watchers, and diff/PR checks. | Claude, Codex, Oh My Pi +1 | Orchestrator + worker | Diff/PR verify + inbox gate |
| [**deluxesande/t3-herdr**](https://github.com/deluxesande/t3-herdr) | 3 | Teaches T3 Code to split Herdr tabs and check that workers are ready before sending tasks. | — | — | — |

**[All 50 projects →](catalog/01-run-and-orchestrate.md#orchestration-skills-for-lead-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=orchestration-skills-for-lead-agents)

### Orchestration skills for parallel code reviews

*22 projects. Skills that ask agents to review patches, compare findings or check changes independently.*

| Project | Stars | What it does |
|---|--:|---|
| [**robertodf99/fde-toolkit**](https://github.com/robertodf99/fde-toolkit) | 23 | Coordinates planner, implementer, and reviewer roles via herdr-core and agent-workflow, bundling Hook Me Up for macOS notification replies. |
| [**digitaltracer/agent-skills**](https://github.com/digitaltracer/agent-skills) | 6 | Leads a 2-4 Herdr tab council without writing code, adding --worktree runs, code-checked --autofix reviews, plus commit, PR, and CI skills. |
| [**c0mbateRxd/claude-conductor**](https://github.com/c0mbateRxd/claude-conductor) | 4 | Teaches Claude Code to split a plan among visible Herdr workers for coding and review. |
| [**conscientiousness/herdr-rex-pstack-orchestrator**](https://github.com/conscientiousness/herdr-rex-pstack-orchestrator) | 4 | Runs pstack review loops in Herdr, Rex, or herdr-core, verifying diffs via independent reviewers and routing accepted findings to fix workers. |
| [**maxanstey-meridian/workflow-skills**](https://github.com/maxanstey-meridian/workflow-skills) | 2 | Sends review requests to a separate Herdr terminal and wakes the requester on reply. |
| [**caronyan/cc-dispatcher**](https://github.com/caronyan/cc-dispatcher) | 1 | Teaches Claude Code to delegate reviews and tests to visible Herdr child terminals. |
| [**minfengyuan/harness-knowledge-base**](https://github.com/minfengyuan/harness-knowledge-base) | 1 | Routes tasks to Herdr Core role templates for repeated review and repair cycles. |

**[All 22 projects →](catalog/01-run-and-orchestrate.md#orchestration-skills-for-parallel-code-reviews)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=orchestration-skills-for-parallel-code-reviews)

### Lead-agent coordinators with worker tabs

*47 projects. Coordinators where a lead session dispatches parallel workers into Herdr tabs, Git worktrees, or guarded lanes.*

| Project | Stars | What it does | Agents | Isolation | Guards & Limits |
|---|--:|---|---|---|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,841 | Spawns Claude Code, Pi, Codex, and OpenCode agents into Herdr/tmux tabs and treehouse/Orca worktrees via shell skills and ship/scout contracts. | Claude, Pi, Codex, OpenCode | Herdr/tmux + treehouse/Orca | No cap; no-mistakes & PR |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 308 | Drives oh-my-openagent lanes in Herdr tabs or headless hc sessions on Bun TypeScript with Slack/Discord/Telegram UI and 5-min verification. | oh-my-openagent (omo) | Herdr tabs / hc headless | Mem/disk/pane & merge gates |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 62 | Manages up to 3 Claude Code delegates in Git worktrees and Herdr tabs via /coordinator, fleet_watch.py (Python), gh CLI, and Markdown notes. | Claude Code | Git worktrees + Herdr tabs | Max 3; 24h idle cleanup |
| [**vib-z/stampede**](https://github.com/vib-z/stampede) | 15 | Starts a lead agent in Herdr Core to split a job among workers and arrange an independent review. | — | — | — |
| [**Kvmyk/herdr-foreman**](https://github.com/Kvmyk/herdr-foreman) | 8 | Splits one plain-language task across your installed coding agents, with a lead agent that picks the agent and model for each part and runs each worker in its own Herdr pane and git worktree. Workers only propose changes until you approve a numbered list. | — | — | — |
| [**arafathusayn/herdsman**](https://github.com/arafathusayn/herdsman) | 6 | Starts paired coding agents and their coordinators on herdr-core with a private inbox and an initial brief. | — | — | — |
| [**selimdizer/lonca**](https://github.com/selimdizer/lonca) | 6 | Routes Claude Code, Codex, OpenCode, Copilot, and omp into Git worktrees and Herdr tabs with shims, git hooks, and cross-model/human PR gates. | Claude, Codex, OpenCode, +2 | Worktree/branch + Herdr tabs | Shims, hooks, human PR gate |
| [**andyjjrt/oh-my-herdr**](https://github.com/andyjjrt/oh-my-herdr) | 4 | Launches parallel Herdr workers after you approve the lead agent’s plan. | — | — | — |
| [**pkieltyka/factory**](https://github.com/pkieltyka/factory) | 3 | Assigns work to Herdr Core agents and integrates approved changes through an operator. | — | — | — |
| [**takealook97/orch**](https://github.com/takealook97/orch) | 2 | Lets a lead session hand subtasks to workers in Herdr app panes. | — | — | — |

**[All 47 projects →](catalog/01-run-and-orchestrate.md#lead-agent-coordinators-with-worker-tabs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=lead-agent-coordinators-with-worker-tabs)

### Fleet control planes and CLI harnesses

*49 projects. Control planes and CLI harnesses for launching, routing, and supervising multi-agent fleets.*

| Project | Stars | What it does | Runtime | Agents | Multi-Host |
|---|--:|---|---|---|---|
| [**vanillagreencom/kendex**](https://github.com/vanillagreencom/kendex) | 99 | Lets orchestration skills control Herdr terminals through a shared runtime that also supports tmux. | — | — | — |
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 26 | Tracks live Herdr, terminal, T3 Code, and Hermes sessions in a Python/QML Omarchy bar with one-click Hyprland focus and API-key redaction. | Omarchy bar, hc, terminals | 8: Claude, Codex, Hermes +5 | Herdr remote + Hermes peers |
| [**mupt-ai/context-drop**](https://github.com/mupt-ai/context-drop) | 22 | Discovers herdr, tmux, Rex, and desktop sessions in a Go CLI/TUI to route prompts and files and start or stop agents across an org mesh. | CLI/TUI · herdr, tmux, Rex | Claude, Codex, Pi, OpenCode | Org mesh across machines |
| [**vibest-dev/vibest**](https://github.com/vibest-dev/vibest) | 16 | Hands a running Herdr Core task to a different coding agent while keeping its working directory and queued messages. | — | — | — |
| [**EvgeniiRay/software-factory**](https://github.com/EvgeniiRay/software-factory) | 16 | Provides a working Herdr Core fleet that alerts the lead when agents stall. | — | — | — |
| [**AjaxZhan/Muho**](https://github.com/AjaxZhan/Muho) | 10 | Maps delegations between local and remote Herdr agents in a live tree and queues messages while recipients work. | — | — | — |
| [**damian87x/oh-my-copilot**](https://github.com/damian87x/oh-my-copilot) | 6 | Runs GitHub Copilot CLI teams in background Herdr Core terminals. | — | — | — |
| [**cego/collie**](https://github.com/cego/collie) | 5 | Opens agent tabs for selected workflows and surfaces decisions after review. | — | — | — |
| [**carteakey/orcherd**](https://github.com/carteakey/orcherd) | 3 | Coordinates persistent agents across dependent tasks and separate Git worktrees. | — | — | — |
| [**Dawnvael/orchestrator**](https://github.com/Dawnvael/orchestrator) | 2 | Tracks delegated goals and feedback in SQLite across independent Herdr Core terminals. | — | — | — |
| [**insightflo/dgate**](https://github.com/insightflo/dgate) | 2 | Routes coding tasks through agents and exposes each repository’s lead terminal. | — | — | — |

**[All 49 projects →](catalog/01-run-and-orchestrate.md#fleet-control-planes-and-cli-harnesses)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=fleet-control-planes-and-cli-harnesses)

### Role-based agent teams and crew profiles

*58 projects. Multi-agent workflows and role-profile kits split tasks across planners, managers, workers, and reviewers.*

| Project | Stars | What it does | Roles | Agents | Config |
|---|--:|---|---|---|---|
| [**Yeachan-Heo/oh-my-claudecode**](https://github.com/Yeachan-Heo/oh-my-claudecode) | 41,467 | Launches Claude Code team members in separate Herdr terminals and labels each terminal with its team ID. | — | — | — |
| [**zanuartri/herdr-rig**](https://github.com/zanuartri/herdr-rig) | 13 | Dispatches tickets to rig/T-n worktrees across repos, merging passing reviews via self-reports, idle watchers, and an optional desktop board. | Orch, mgr, worker, reviewer | 7 CLIs (Claude, Codex+) | Agent skills + SQLite |
| [**MomoChenisMe/herdr-swarm-kit**](https://github.com/MomoChenisMe/herdr-swarm-kit) | 12 | Coordinates Claude Code, Codex and Antigravity on a shared Herdr board where mentions wake individual teammates. | — | — | — |
| [**suisya-systems/makiba**](https://github.com/suisya-systems/makiba) | 5 | Routes requests through one coordinator to interactive Claude Code sessions on herdr-core. | — | — | — |
| [**sodam-ai/SoDam-Herdr-Orchestration-Kit**](https://github.com/sodam-ai/SoDam-Herdr-Orchestration-Kit) | 5 | Generates role tables, role cards, and Windows Herdr tab plans via PowerShell sync with auto-backups, cross-PC bundles, and an optional panel. | 12 (commander, verifier+) | Claude Code | Markdown (roles/*.md) |
| [**rarce/herdr-crew**](https://github.com/rarce/herdr-crew) | 5 | Spawns schema-checked Herdr TUI tabs per role, scales via add/close, and tracks blockers on a .herdr/status.json board with optional worktrees. | User-defined + coordinator | Claude Code, Codex, pi, agy | TOML (.herdr/crew.toml) |
| [**luiscleto/opsimath**](https://github.com/luiscleto/opsimath) | 4 | Runs curriculum planning, tutoring and assessment in separate Herdr Core agent sessions. | — | — | — |
| [**GenaroSalomone/foreman**](https://github.com/GenaroSalomone/foreman) | 4 | Dispatches ~/brain briefs via hw from a read-only brainer to worktree executors with non-polling callbacks, secret guards, and a cockpit mod. | Brainer + executor | Claude, pi, Antigravity CLI | Markdown + YAML frontmatter |
| [**MattMakes/multi-herdr**](https://github.com/MattMakes/multi-herdr) | 3 | Runs teams from reusable profiles with an orchestrator coordinating workers through herdr-core. | — | — | — |
| [**priaculun/pi-setup**](https://github.com/priaculun/pi-setup) | 3 | Installs reusable Herdr templates for Pi planners, reviewers and workers across operating systems. | — | — | — |
| [**WeightForge/herdr-agent-org**](https://github.com/WeightForge/herdr-agent-org) | 3 | Runs a Python-CLI PM, reviewer, and worker loop in per-worker git worktrees, waking the PM on escalations and resuming teams via .ai/ state. | PM, reviewer, worker (+eng) | 5 CLIs (Claude, Codex+) | JSON (.ai/TEAM.json)+skills |

**[All 58 projects →](catalog/01-run-and-orchestrate.md#role-based-agent-teams-and-crew-profiles)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=role-based-agent-teams-and-crew-profiles)

### Subagent spawning, routing and task delegation

*41 projects. Route tasks, spawn or mirror subagent panes, and return worker results to a parent coding session.*

| Project | Stars | What it does | Harnesses | Spawn & Scope | Runtime |
|---|--:|---|---|---|---|
| [**btspoony/mstar-harness**](https://github.com/btspoony/mstar-harness) | 75 | Launches parallel coding jobs in background Herdr terminals and waits for their results. | — | — | — |
| [**jhyunwoo/ccam**](https://github.com/jhyunwoo/ccam) | 13 | Starts Claude Code workers under different accounts in new Herdr terminals with the current project directory. | — | — | — |
| [**oglenyaboss/llstack**](https://github.com/oglenyaboss/llstack) | 13 | Delegates Pi tasks to Herdr workers and checks completion through scripted gates. | — | — | — |
| [**akiiwa-games/AgentCompass-Router**](https://github.com/akiiwa-games/AgentCompass-Router) | 9 | Routes coding tasks to Herdr Core alongside other agent hosts using subscription quotas. | — | — | — |
| [**sirkirby/routr**](https://github.com/sirkirby/routr) | 7 | Evaluates briefs with Jev, Clef, Ollama, or GPT-6 Luna to route five CLIs into Herdr panes, tabs, or headless git worktrees with hc/wait/check. | Terminal lead -> 5 CLIs | Pane/tab/headless + worktree | JS (Bun) CLI + skills |
| [**islee23520/agy-omo-plugins**](https://github.com/islee23520/agy-omo-plugins) | 5 | Starts Codex and Claude workers in Herdr child terminals from Antigravity. | — | — | — |
| [**sorrellabs/brgr**](https://github.com/sorrellabs/brgr) | 5 | Spawns eight worker CLIs from Codex or Claude Code in Herdr split-pane git worktrees, auto-answering prompts and sealing accept/reject reports. | Codex/Claude -> 8 CLIs | Split panes + git worktree | Rust CLI + plugin |
| [**arvkonstantin/herdr-codex-subagents**](https://github.com/arvkonstantin/herdr-codex-subagents) | 5 | Opens a temporary read-only Herdr pane for each parallel Codex subagent via hook scripts and closes each pane when its work finishes. | Codex subagents | Temp read-only Herdr panes | Python Codex plugin/hooks |
| [**JQ-WCoding/devkit**](https://github.com/JQ-WCoding/devkit) | 4 | Splits parallel development tasks across Herdr sessions with separate Git worktrees for edits. | — | — | — |
| [**chhudson/bmad-lanes**](https://github.com/chhudson/bmad-lanes) | 4 | Opens each parallel BMAD workstream in a tab inside the selected Herdr space. | — | — | — |

**[All 41 projects →](catalog/01-run-and-orchestrate.md#subagent-spawning-routing-and-task-delegation)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=subagent-spawning-routing-and-task-delegation)

### Peer messaging, mailboxes and context handoffs

*45 projects. Peer relays, durable mailboxes, and context bridges connect coding agents for messaging and session handovers.*

| Project | Stars | What it does | Agents | Transport | Session Handover |
|---|--:|---|---|---|---|
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 650 | Links Pi sessions via an IPC broker for 1:1 messaging, Pi history entries, turn auto-triggers, guided handovers, and Herdr pane launches. | Pi | Local IPC broker | Guided + Herdr pane launch |
| [**imbo-dev/imbo**](https://github.com/imbo-dev/imbo) | 148 | Opens coding sessions in Herdr Core and connects agents through shared chat. | — | — | — |
| [**DevriesL/huddle**](https://github.com/DevriesL/huddle) | 103 | Connects agents in different Herdr projects so they can exchange questions and tasks. | — | — | — |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 44 | Addresses tmux and Herdr sessions by garden id via entwurf_v2 with delivery receipts, reopening dormant siblings without sharing auth or tools. | Pi, Claude Code, Codex +4 | tmux / Herdr TUI / hc rails | Same-id sibling reopen |
| [**alepar/herdr-threads**](https://github.com/alepar/herdr-threads) | 8 | Persists threads and seat IDs across harness switches and SSH hosts without a relay server, adding channels, ACK deadlines, and p0 idle wakes. | Claude Code, Codex, Pi +3 | Herdr threads + SSH P2P | Cross-harness + seat switch |
| [**treemiddle/herdr-names-tree**](https://github.com/treemiddle/herdr-names-tree) | 5 | Finds Herdr agents by their custom pane names so teammates can address them in messages. | — | — | — |
| [**IAI-00-IAI/gentle-intercom**](https://github.com/IAI-00-IAI/gentle-intercom) | 4 | Connects agents across machines and matches replies to questions from Herdr panes. | — | — | — |
| [**CsHeng/agent-skills**](https://github.com/CsHeng/agent-skills) | 3 | Teaches agents to transfer ownership or request review across Herdr sessions. | — | — | — |
| [**timmo001/notes**](https://github.com/timmo001/notes) | 2 | Opens a project note in a new Herdr tab and sends it to the agent once ready. | — | — | — |
| [**quangdang46/herdr_cross_session_messaging**](https://github.com/quangdang46/herdr_cross_session_messaging) | 2 | Runs herdr-routerd and a per-project SQLite pool for peer discovery, 1:1 threads, backoff retries, dead-lettering, and herdr-pool inbox pulls. | Any Herdr agent | Unix socket + SQLite | — |

**[All 45 projects →](catalog/01-run-and-orchestrate.md#peer-messaging-mailboxes-and-context-handoffs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=peer-messaging-mailboxes-and-context-handoffs)

### Fleet monitoring dashboards and human-decision queues

*26 projects. Dashboards and attention queues that surface live agent states, blocked workers, and pending human decisions.*

| Project | Stars | What it does | Interface | States Tracked | Reply / Approve |
|---|--:|---|---|---|---|
| [**johannstark/claude-agents-hub**](https://github.com/johannstark/claude-agents-hub) | 59 | Tracks Herdr workers and Claude subagents together in a Claude Code sidebar. | — | — | — |
| [**execution-associates/throne**](https://github.com/execution-associates/throne) | 9 | Collects questions from herdr-core agents across machines so you can answer them together. | — | — | — |
| [**vib-z/faceplate**](https://github.com/vib-z/faceplate) | 2 | Lists blocked and failed Herdr Core terminals first and lets you confirm a reply before sending it. | — | — | — |
| [**doitian/hc-inbox**](https://github.com/doitian/hc-inbox) | 2 | Collects messages from agents and webhooks in a terminal inbox and routes replies back to each sender. | — | — | — |
| [**dbaggott/crook**](https://github.com/dbaggott/crook) | 1 | Collects agent decisions across machines in one queue you can answer from Herdr or a phone. | — | — | — |
| [**snj-adhikari/agent-dashboard**](https://github.com/snj-adhikari/agent-dashboard) | 1 | Lists live Herdr agents by host alongside their Git worktrees. | — | — | — |
| [**CuddlerAI/troupe**](https://github.com/CuddlerAI/troupe) | 1 | Displays live herdr-core terminals beside a task board with step-by-step dispatch replay. | — | — | — |
| [**zyrre/corgi**](https://github.com/zyrre/corgi) | 1 | Runs Git worktree supervisors for Claude Code and Codex with a Herdr sidebar card, Omarchy widget, context and plan usage, and click-to-merge. | Herdr app + Omarchy widget | WORKING, BLOCKED, DONE, IDLE | Click-to-merge in Herdr |

**[All 26 projects →](catalog/01-run-and-orchestrate.md#fleet-monitoring-dashboards-and-human-decision-queues)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=fleet-monitoring-dashboards-and-human-decision-queues)

### Task pipelines, code review and approval gates

*18 projects. Run structured coding pipelines, cross-model reviews, and approval gates that guide tasks from spec to pull request.*

| Project | Stars | What it does | Pipeline Phases | Approval Gates | Specs & Artifacts |
|---|--:|---|---|---|---|
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Installs 39 phase skills across Claude Code, Codex, Droid, Pi, and OpenCode with brief and receipt validation and a Herdr socket lead loop. | 7 phases (scope→…→retro) | Contract validator, human | Briefs, receipts, records |
| [**odarino/haren**](https://github.com/odarino/haren) | 13 | Opens workflow executors in new tabs within the current Herdr space. | — | — | — |
| [**robi42/factory**](https://github.com/robi42/factory) | 5 | Pairs Claude Code planning and building with Codex in Herdr TUI panes, enforcing dual approval, Beads tasks, and test and branch guardrails. | 5 phases (plan→…→merge) | Dual review, tests, human | Beads (bd), guardrails.txt |
| [**la-fabrique-ai/runtime**](https://github.com/la-fabrique-ai/runtime) | 3 | Manages isolated Claude Code workers in Incus containers from the Herdr desktop app. | — | — | — |
| [**alzahrani-khalid/tickmarkr**](https://github.com/alzahrani-khalid/tickmarkr) | 2 | Runs each development task in a separate Herdr tab with visible workers. | — | — | — |
| [**henemm/agent-os-openspec**](https://github.com/henemm/agent-os-openspec) | 1 | Routes spec approvals from a lead Herdr session to waiting Claude Code workers through hc send. | — | — | — |

**[All 18 projects →](catalog/01-run-and-orchestrate.md#task-pipelines-code-review-and-approval-gates)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=task-pipelines-code-review-and-approval-gates)

### Automated review and verification pipelines

*48 projects. Pipelines for reviewing code, running checks and verifying changes before approval.*

| Project | Stars | What it does |
|---|--:|---|
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 437 | Coordinates Claude Code, Codex, and Pi via herdr-core (hc) using CodeGraph context, typed guard hooks, and PR acceptance checks. |
| [**volekerb/hivemill**](https://github.com/volekerb/hivemill) | 58 | Runs Claude Code tasks in persistent Herdr terminals and checks results before merging. |
| [**craicoverflow/herdr-spec-kit**](https://github.com/craicoverflow/herdr-spec-kit) | 15 | Dispatches planned tasks to Herdr Core agents in dependency order and retries failed checks in the same session. |
| [**captjt/rex-reviewer**](https://github.com/captjt/rex-reviewer) | 15 | Runs parallel blind Codex and Claude Code PR reviews in worktrees on herdr-core or Rex, plus a checker agent and macOS menu bar queue. |
| [**olafsulich/0xagent**](https://github.com/olafsulich/0xagent) | 9 | Runs planning, implementation and verification through Pi or Claude Code on Herdr Core. |
| [**kovarit/caliper**](https://github.com/kovarit/caliper) | 6 | Sends changes to independent Herdr reviewers and checks that documentation stays in sync before release. |
| [**Bragaman/control-workflow**](https://github.com/Bragaman/control-workflow) | 4 | Runs parallel Codex tasks in isolated worktrees and tracks review decisions through Herdr terminals. |
| [**MrErov/poseidon-agent**](https://github.com/MrErov/poseidon-agent) | 3 | Runs development tasks through hc and requires an independent specification review before test-driven coding begins. |
| [**jongsangkuun/herdr-agent-kit**](https://github.com/jongsangkuun/herdr-agent-kit) | 3 | Routes Claude Code pull requests to Codex for review in another Herdr pane. |
| [**froogle/review-fox**](https://github.com/froogle/review-fox) | 3 | Runs Claude pull request reviewers in separate Herdr terminals you can join. |

**[All 48 projects →](catalog/01-run-and-orchestrate.md#automated-review-and-verification-pipelines)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=automated-review-and-verification-pipelines)

### Issue, PR and tracker-driven agent launchers

*27 projects. Issue browsers, PR managers, and poll daemons that launch coding agents in Git worktrees from GitHub, Linear, or trackers.*

| Project | Stars | What it does | Issue Trackers | Agents | Trigger Mode |
|---|--:|---|---|---|---|
| [**mrolafsson/herdr-linear**](https://github.com/mrolafsson/herdr-linear) | 12 | Lists Linear issues by workflow status in Go; one key assigns you, sets In Progress, creates an origin/main worktree, and prompts Claude Code. | Linear | Herdr agents (Claude Code) | Manual (TUI / app hotkey) |
| [**mrolafsson/herdr-github**](https://github.com/mrolafsson/herdr-github) | 8 | Manages GitHub PRs in Go across Mine/Review/repo tabs, toggling draft/ready, updating/merging, and running Claude Code in PR or fork worktrees. | GitHub Pull Requests | Herdr agents (Claude Code) | Manual (TUI / Herdr app) |
| [**anubhavshrimal/open-loops**](https://github.com/anubhavshrimal/open-loops) | 3 | Launches agents from tracker tasks in separate worktrees and coordinates pull request reviews. | — | — | — |
| [**tomoasleep/herdr-symphony**](https://github.com/tomoasleep/herdr-symphony) | 3 | Polls GitHub Projects, file, or schedule trackers in a headless TypeScript daemon, running OpenCode or Claude Code in per-issue gwq worktrees. | GH Projects, file, schedule | OpenCode, Claude Code | Poll (headless daemon) |
| [**dothackerman/saxby-flow**](https://github.com/dothackerman/saxby-flow) | 2 | Takes a planned GitHub issue through a resumable Herdr workflow to a pull request ready for review. | — | — | — |
| [**cameronsjo/forgectl**](https://github.com/cameronsjo/forgectl) | 1 | Starts pull request reviews in Herdr Core terminals from a remote Mac workbench. | — | — | — |
| [**DharanBro/dharanbro-factory**](https://github.com/DharanBro/dharanbro-factory) | 1 | Turns Jira tasks into draft pull requests using workers launched through hc. | — | — | — |
| [**ScottRBK/factory**](https://github.com/ScottRBK/factory) | 1 | Watches GitHub issues and dispatches workers through an optional herdr-core runtime. | — | — | — |

**[All 27 projects →](catalog/01-run-and-orchestrate.md#issue-pr-and-tracker-driven-agent-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=issue-pr-and-tracker-driven-agent-launchers)

### Kanban and shared task boards for agents

*14 projects. Shared Kanban boards and mission ledgers track agent claims, dependencies, progress, and blocked work.*

| Project | Stars | What it does | Board Storage | Claim / Lock | Agents |
|---|--:|---|---|---|---|
| [**jugyo/loophub**](https://github.com/jugyo/loophub) | 5 | Launches agents from LoopHub workflows and tracks their Herdr terminals alongside team tasks. | — | — | — |
| [**brandonadavis/mdello**](https://github.com/brandonadavis/mdello) | 5 | Matches Markdown Kanban sessions to Herdr terminals using agent-reported IDs. | — | — | — |
| [**matteobortolazzo/lazyboards**](https://github.com/matteobortolazzo/lazyboards) | 1 | Finds the Herdr agent working on a selected GitHub issue card. | — | — | — |
| [**jellespijker/herdr-kanban**](https://github.com/jellespijker/herdr-kanban) | 1 | Runs GitHub Projects v2 Kanban in a Herdr GPUI mod and TUI with per-ticket Git worktrees, dependency waves, and file-overlap alerts. | GitHub Projects v2 & Issues | Optimistic comment leases | Claude, Codex, OpenCode +3 |
| [**ezops-br/ace-dev**](https://github.com/ezops-br/ace-dev) | 0 | Assigns board cards to coding agents and lets you attach to each run through Herdr Core. | — | — | — |
| [**thilob97/heddle**](https://github.com/thilob97/heddle) | 0 | Tracks local tickets in SQLite and sends implementation and review work to Herdr agents for human acceptance. | — | — | — |

**[All 14 projects →](catalog/01-run-and-orchestrate.md#kanban-and-shared-task-boards-for-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=kanban-and-shared-task-boards-for-agents)

### Scheduled routines, prompt queues and event triggers

*20 projects. Schedulers, heartbeats, workflow runners, and event watchers that launch or prompt Herdr agents.*

| Project | Stars | What it does | Triggers | Guards & Retry | Daemon / Host |
|---|--:|---|---|---|---|
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 60 | Schedules YAML cron prompts for Claude, Codex, and opencode in fresh git worktrees with per-task models, wake catch-up, and overlap skipping. | Wall-clock cron | Overlap skip; wake catch-up | Plugin & desktop app mod |
| [**bon5co/bermuda**](https://github.com/bon5co/bermuda) | 13 | Runs Claude Code cron jobs and multi-step flows in Herdr splits with overwatch retries, leased resource claims, and human-input parking. | Cron & multi-step flows | Leased claims; flow retries | Plugin, mods & bermuda CLI |
| [**mikedclarke/herdr-shepherd**](https://github.com/mikedclarke/herdr-shepherd) | 8 | Executes cron routines, working-hours heartbeats, and timed headless scripts, opening agent runs in workspace tabs with native state detection. | Cron, heartbeats, scripts | Hours gate; state detection | Plugin or standalone daemon |
| [**kimsuhan/herdr-scheduler**](https://github.com/kimsuhan/herdr-scheduler) | 5 | Adds an in-app JS mod for recurring prompts and polling watchers, running agents in peeks, tabs, or hc worktrees with a timeline and history. | Intervals, days, JS watchers | Missed-run catch-up option | In-app mod (no daemon/CLI) |
| [**swalha1999/lazycron**](https://github.com/swalha1999/lazycron) | 3 | Runs scheduled cron jobs in Herdr Core terminals you can revisit. | — | — | — |
| [**cantona/herdr-triggers**](https://github.com/cantona/herdr-triggers) | 3 | Polls TUI panes and app terminals every 200 ms with triggers.toml regex rules, firing send_text, notify, run, coprocess, or tab_mark actions. | Pane regex match (200 ms) | tail_within, once, burst cap | herdr-triggersd & login svc |
| [**salmonumbrella/herdr-kata**](https://github.com/salmonumbrella/herdr-kata) | 2 | Runs Kata cron jobs and workflows as agents and commands on herdr-core and reports each run back to Kata. Works as a headless worker with no UI of its own. | — | — | — |

**[All 20 projects →](catalog/01-run-and-orchestrate.md#scheduled-routines-prompt-queues-and-event-triggers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=scheduled-routines-prompt-queues-and-event-triggers)

### Pi subagents and Herdr control extensions

*49 projects. Pi extensions that spawn subagents in Herdr panes or terminals and expose pane, terminal, or worktree controls.*

| Project | Stars | What it does | Pi Integration | Herdr Controls | Spawning & Runtime |
|---|--:|---|---|---|---|
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 89 | Runs parallel Pi subagents in legacy Herdr panes or Herdr Core terminals with a live turn widget, single-turn interrupt, and /worktree handoff. | subagent, /worktree, widget | /worktree, sidebar focus | Async (legacy pane & hc) |
| [**lmn451/pi-subagentura**](https://github.com/lmn451/pi-subagentura) | 30 | Runs Pi subagents in Herdr Core terminals so you can attach to individual workers. | — | — | — |
| [**July24/pier**](https://github.com/July24/pier) | 10 | Adds todo_write, subagent, terminal, and ask_user_question plus /todos to Pi, using herdr-core terminal.run and pipe-channel sockets. | 4 tools, /todos, widget | hc run/read/send/kill | Interactive (hc, opt. app) |
| [**humblemuzzu/muzzpi**](https://github.com/humblemuzzu/muzzpi) | 7 | Adds Pi session status and matching keyboard shortcuts to Herdr on macOS. | — | — | — |
| [**alexshpunt/pi-agent-teleport**](https://github.com/alexshpunt/pi-agent-teleport) | 5 | Updates the working directory Herdr displays when Pi moves between worktrees. | — | — | — |
| [**kslamph/pi-status-footer**](https://github.com/kslamph/pi-status-footer) | 4 | Displays the active herdr-core terminal ID beside Git information in Pi. | — | — | — |
| [**jarcur1/omp-mission-control**](https://github.com/jarcur1/omp-mission-control) | 4 | Selects live OMP terminals in Herdr and opens their session traces. | — | — | — |
| [**crstian19/pi-crstian**](https://github.com/crstian19/pi-crstian) | 2 | Gives Pi workers a time limit and sends their final report to the parent Herdr terminal. | — | — | — |
| [**oddlama/pi-herdr-subagents**](https://github.com/oddlama/pi-herdr-subagents) | 2 | Runs Pi subagents in Herdr terminals and wakes the parent when a worker needs attention. | — | — | — |
| [**jszaday/pi-pelegate**](https://github.com/jszaday/pi-pelegate) | 2 | Lets Pi agents delegate tasks and exchange messages through Herdr Core. | — | — | — |
| [**felixzsh/piher**](https://github.com/felixzsh/piher) | 2 | Gives Pi tools to start subagents and control Herdr Core terminals. | — | — | — |

**[All 49 projects →](catalog/01-run-and-orchestrate.md#pi-subagents-and-herdr-control-extensions)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=pi-subagents-and-herdr-control-extensions)

### Pi foremen and crews that coordinate workers

*28 projects. Pi foremen and supervisors that dispatch, isolate, and monitor multi-agent worker crews in Herdr.*

| Project | Stars | What it does | Worker Isolation | Dispatch & Comms | Progress Monitoring |
|---|--:|---|---|---|---|
| [**tobi/pi-herdr-workers**](https://github.com/tobi/pi-herdr-workers) | 20 | Coordinates Pi workers in neighboring Herdr panes using /team, CreateAgentPanel, /split-handoff, and /split-fork with XDG inboxes. | Separate Herdr panes | SendToAgent + XDG inbox | /team list, /loop, hc |
| [**MikkelKappelPersson/shepherd**](https://github.com/MikkelKappelPersson/shepherd) | 10 | Spawns specialized Pi and OpenCode agents in visible Herdr or hc panes with narrow prompts, granular context, and durable session fieldnotes. | Herdr/hc + narrow context | /shepherd spawn, fieldnotes | Panes + /shepherd agents |
| [**mbundgaard/pi-intercom**](https://github.com/mbundgaard/pi-intercom) | 6 | Connects Pi workers through a local messaging channel across Herdr terminals. | — | — | — |
| [**mmlvc/pi-setup**](https://github.com/mmlvc/pi-setup) | 4 | Guides Pi through delegating interactive workers and managing Herdr Desktop splits. | — | — | — |
| [**ingur/herdr-projects**](https://github.com/ingur/herdr-projects) | 2 | Coordinates Pi task threads in Herdr and routes follow-up questions to the original thread. | — | — | — |
| [**jwu/godot-template**](https://github.com/jwu/godot-template) | 2 | Gives Pi a lead skill for delegating Godot development tasks through Herdr. | — | — | — |
| [**zzjcool/pi-legion**](https://github.com/zzjcool/pi-legion) | 2 | Supervises recursive centurion, worker, and scout Pi squads with worktree hc terminals, legion_mail, legion_phase, and SQLite WAL state. | In-process; worktree rpc/hc | legion_mail + branch MRs | legion.db + /legion UI |
| [**ryan-brosas/pi-fabric-captain**](https://github.com/ryan-brosas/pi-fabric-captain) | 1 | Runs Pi workers from herdr-core templates and checks the reviewed commit before merging each task. | — | — | — |

**[All 28 projects →](catalog/01-run-and-orchestrate.md#pi-foremen-and-crews-that-coordinate-workers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=1&sub=pi-foremen-and-crews-that-coordinate-workers)

---

## 2. Herdr app layouts and themes

*848 projects in 21 subcategories. Full-window layouts, scenes and color themes for the Herdr desktop app.* Full list: [catalog/02-herdr-app-layouts.md](catalog/02-herdr-app-layouts.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=2).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 127 | Maps spaces to night-office floors and machines to metro lines, seating Claude Code, Codex, OpenCode, and Antigravity as draggable pets. |
| [**hembramnishant50-glitch/omarchy-coppernight-theme**](https://github.com/hembramnishant50-glitch/omarchy-coppernight-theme) | 115 | Extends the Copper Night desktop palette to Herdr and other terminal tools. |
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 73 | Pairs the Estro layout with 10 mod folders for Better Changes diffs, Better Files, Better Search, and Go-backed Branch PR and Issue panels. |
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 69 | Turns Herdr into multi-project mission control with CLI/chat views, iOS/Android simulator and web previews, and six mods via install.sh/.ps1. |
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 65 | Maps coding agents to hero classes in an isometric fantasy village with activity-hook animations, subagent wisps, and day-night lighting. |
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 51 | Renders eight RPG job sprites with HP/SP context-quota bars, fantasy machine buildings, and git counts for Claude Code, Codex, and OpenCode. |
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 35 | Removes the tab bar for a slim command bar, hover pane headers, Alt+F search sheet, and 44-480 px sidebar grouping agents by attention. |
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 34 | Places input-waiting Claude Code agents first on a horizontal strip, with a local/Tailscale project sidebar, markdown-panel, and open-with. |
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 34 | Rebuilds Omarchy with flat wallpaper tiles, Claude/Codex/pi status spinners, 5-hour/7-day AI quotas, file trees, Git diffs, and commit graphs. |
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Renders agents in a standalone bottom strip as the first 151 pixel-art Pokémon with click-to-jump and an alt-shift-p sprite picker. |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 30 | Turns agents into Fellowship pixel sprites across seven realms, shifting Shire light to Mordor dark themes with context bars and alert sounds. |
| [**hembramnishant50-glitch/omarchy-lavender-theme**](https://github.com/hembramnishant50-glitch/omarchy-lavender-theme) | 30 | Supplies a lavender terminal palette and matching Herdr accent colors for Omarchy. |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 28 | Adds a ctrl-shift-i office strip above terminals that jumps to sessions on click, with chibi staff, animal interns, video calls, and a cat. |
| [**michaellandi/herdr-office-layout**](https://github.com/michaellandi/herdr-office-layout) | 25 | Draws agents and hc run helpers as blob people in a QuickJS/GPUI open-plan office, with lounge breaks and clickable Y/N approval cards. |
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 23 | Styles frosted cards with 10px gaps, space-grouped agents, and an Appearance dialog for 5 glass levels and 7 built-in or custom backgrounds. |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 22 | Adds LCARS, Slate, and Board layouts plus a Shepherdr theme, surfacing agents via status pills, task graphs, or kanban columns with Focus (F). |
| [**Dan4eck/herdr-prodsovet**](https://github.com/Dan4eck/herdr-prodsovet) | 20 | Adds PA-Advanced/Light layouts (5 mods) with a worktree/session tree, editor, ripgrep, Git Changes, gh GitHub/Issues, and Claude/Codex forking. |
| [**CodeyPacker/herdr-mods**](https://github.com/CodeyPacker/herdr-mods) | 20 | Renders panels as rounded card islands in any theme and adds a Messenger-style Claude Code/Codex chat pane with branch, git-good, and jump. |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 18 | Maps agents in a standalone mod to 974 Pokémon and 104 forms with Mega Evolution, item/box menus, and drag-to-battle wild encounters. |
| [**CHO-kr/frieren**](https://github.com/CHO-kr/frieren) | 17 | Monitors multi-account Claude Code and Codex quotas in a Korean Windows layout with 3 session lists, account handoff, and pixel battle stages. |

### Herdr app multi-layout packs

*39 projects. Collections of complete Herdr app layouts and companion mods packaged for standalone installation.*

| Project | Stars | What it does | Layouts | Visual Styles | Bundled Mods |
|---|--:|---|---|---|---|
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 69 | Turns Herdr into multi-project mission control with CLI/chat views, iOS/Android simulator and web previews, and six mods via install.sh/.ps1. | 1 (Over9k) | Mission control, chat view | 6 (launcher, sidebar, +4) |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 22 | Adds LCARS, Slate, and Board layouts plus a Shepherdr theme, surfacing agents via status pills, task graphs, or kanban columns with Focus (F). | 3 (+1 Shepherdr theme) | LCARS, Slate, Board | mods/<name>/ per layout |
| [**vib-z/herdr-layouts**](https://github.com/vib-z/herdr-layouts) | 7 | Adds seven Herdr 0.1.7 layouts (Crew Board, Night City, Falling Code, Queue, Noir Office, Control Panel, Fleet Tab) with mods and 12s demos. | 7 | Crew Board, Night City, +5 | 1 dedicated mod per layout |
| [**isaacin42/herdr-layouts**](https://github.com/isaacin42/herdr-layouts) | 4 | Adds eight whole-window layouts (Bloomberg, Desk, Pass, Mixtape, Orienteering, Orrery, Darkroom, Neon) with mods, keys.json, and SIL OFL fonts. | 8 | Bloomberg, Desk, Pass, +5 | mods/<name>/ per layout |
| [**jpe0824/herdr-layouts**](https://github.com/jpe0824/herdr-layouts) | 3 | Adds kanbandrawer (bottom git-worktree kanban drawer with Claude Code PostToolUse hook) and termchat (right-panel Termchat with unread badges). | 2 | Kanban drawer, Termchat | mods/ + support scripts |
| [**lamngockhuong/termote-herdr-layouts**](https://github.com/lamngockhuong/termote-herdr-layouts) | 2 | Adds three system light/dark Termote layouts with ctrl-shift-l cycling, pane open/link/QR actions, and file-browser and git-changes panels. | 3 | Neutral, terminal, native | termote, files, changes |
| [**eiwe/herdr-layouts**](https://github.com/eiwe/herdr-layouts) | 2 | Collects Herdr app layouts, each installable on its own with an install script, including a Star Trek bridge console and a DOS-style bunker terminal. | — | — | — |
| [**wycocoyu/HerdrTree**](https://github.com/wycocoyu/HerdrTree) | 1 | Adds two Herdr layouts with searchable session cards and a tree linking lead agents to their workers. | — | — | — |
| [**Pirog17000/HerdrMods**](https://github.com/Pirog17000/HerdrMods) | 1 | Bundles visual mods including a dwarven hall with animated travelers. | — | — | — |

**[All 39 projects →](catalog/02-herdr-app-layouts.md#herdr-app-multi-layout-packs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-multi-layout-packs)

### Herdr app compact sidebar and borderless window layouts

*45 projects. Herdr app layouts rearrange window chrome into compact sidebars, rails, horizontal strips, portrait bars, and card panes.*

| Project | Stars | What it does | Chrome Style | Tab Strip | Bundled Mods |
|---|--:|---|---|---|---|
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 35 | Removes the tab bar for a slim command bar, hover pane headers, Alt+F search sheet, and 44-480 px sidebar grouping agents by attention. | Compact rail, slim cmd bar | None (Alt+F search sheet) | Included in mods/ & themes/ |
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 34 | Places input-waiting Claude Code agents first on a horizontal strip, with a local/Tailscale project sidebar, markdown-panel, and open-with. | Horizontal agent strip | One strip, full-width panes | kanso, markdown, open-with |
| [**vib-z/tremor**](https://github.com/vib-z/tremor) | 16 | Restyles Herdr after shadcn/ui and T3 Code with a workspace tree, factory map, quota bars, Cmd+K palette, and Claude Code/Codex chat toggle. | Quiet shadcn/T3 chrome | Machine tabs + split bar | Chat, factory map, quota |
| [**eznix86/herdr-arc-space**](https://github.com/eznix86/herdr-arc-space) | 4 | Moves top tabs into a cmd+s collapsible Arc sidebar with color-wheel space gradients, Arc context menus, cmd+t launcher, and 4 gpui-kit mods. | Arc-style, no top strip | Vertical tabs + chips | arc-space*, launcher/palette |
| [**abdh01h/herdr-agentee-theme**](https://github.com/abdh01h/herdr-agentee-theme) | 2 | Builds a Carbon-dark workspace with a 256 px rail, Files/Agents/System panel, diff/blame editor, git branch/commit tools, and install.sh/ps1. | Compact Carbon rail + panel | Icon-tabbed right panel | agentee-*, editor, themes |
| [**JaviCeRodriguez/mate**](https://github.com/JaviCeRodriguez/mate) | 1 | Places spaces and agents beside rounded terminal panes with green focus borders. | — | — | — |
| [**mercy719/herdr-arc**](https://github.com/mercy719/herdr-arc) | 1 | Adds an Arc/Dia sidebar with status-lit project tiles filtering Claude Code sessions, restart/resume actions, Board panel, and EN/ZH support. | Arc / Dia style sidebar | arc-tabs (project sessions) | arc-chrome, arc-tabs, Board |
| [**adittanu/genz**](https://github.com/adittanu/genz) | 1 | Builds a scrollbar-free Spaces/Agents sidebar with bordered pane cards, a Settled shelf that settles/parks idle agents, and 5-CLI resume. | Cards, no status/scroll | Pill tabs + folded chevron | mods, backgrounds, sounds |
| [**miguelalexanderdiaz/herdr-portrait-layout**](https://github.com/miguelalexanderdiaz/herdr-portrait-layout) | 1 | Moves spaces into foldable columns on a ctrl-shift-y top/bottom bar for vertical monitors, with a waiting-agent picker and Files/Changes panel. | Portrait top/bottom bar | Tab bar below space columns | portrait-tree, bar, panel |
| [**Ally1212/herdr-quiet-focus**](https://github.com/Ally1212/herdr-quiet-focus) | 1 | Calms the Herdr app chrome with the Quiet Focus and Pinwheel layouts, pairing project-first task grouping with an animated pinwheel indicator whose spin speed reflects recent Codex tool activity. Bundles companion mods for quiet spaces, agents, tabs, panes, and workspace chrome. | — | — | — |

**[All 45 projects →](catalog/02-herdr-app-layouts.md#herdr-app-compact-sidebar-and-borderless-window-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-compact-sidebar-and-borderless-window-layouts)

### Herdr app layouts with built-in usage and system panels

*56 projects. Whole-window Herdr app layouts embedding plan usage gauges, system metrics, or workflow panels beside agents.*

| Project | Stars | What it does | Providers | System Metrics | Built-in Panels |
|---|--:|---|---|---|---|
| [**CHO-kr/frieren**](https://github.com/CHO-kr/frieren) | 17 | Monitors multi-account Claude Code and Codex quotas in a Korean Windows layout with 3 session lists, account handoff, and pixel battle stages. | Claude Code, Codex | — | Usage bars, 3 session lists |
| [**dissimulate/bettr**](https://github.com/dissimulate/bettr) | 7 | Arranges terminals between a 268 px CPU/GPU/RAM and quota sidebar and 6 right panels (Files, Changes, Activity, Subagents, Context, Cache). | Claude Code, Codex | CPU, GPU, RAM | Usage, Activity, Context |
| [**MilesYP/CLI-for-Beginners**](https://github.com/MilesYP/CLI-for-Beginners) | 6 | Groups agents by space in a dark workbench with split file previews, a plan panel and usage meters. | — | — | — |
| [**homebodify/herdr-loci**](https://github.com/homebodify/herdr-loci) | 4 | Adds a memory panel with a graph, heatmap and change history for Letta Code agents. | — | — | — |
| [**hasan-furkan/herdr-control**](https://github.com/hasan-furkan/herdr-control) | 4 | Provides a control-room layout and sidebar mods for the Herdr app combining agent activity, provider quotas and costs, remote machine stats, listening ports, and Claude Code approval actions. Includes a streaming mode to mask sensitive details. | — | — | — |
| [**chelebyy/herdr-agent-workspace**](https://github.com/chelebyy/herdr-agent-workspace) | 3 | Tracks host CPU/RAM/GPU, per-terminal Windows/Linux vitals, Claude/Codex quotas, sub-agent trees, and team pulse in a Turkish/English layout. | Claude, Codex, OpenCode | CPU, RAM, GPU + per-agent | Quota, agent vitals, pulse |
| [**jccidc/hatchery-for-herdr**](https://github.com/jccidc/hatchery-for-herdr) | 1 | Pairs a collapsible timeline of agent activity with local resource readings and optional Spotify controls. | — | — | — |
| [**nicolascavallin/herdr-ai-usage-mod**](https://github.com/nicolascavallin/herdr-ai-usage-mod) | 1 | Adds plan usage percentages to the tab row with a click to reveal reset times. | — | — | — |
| [**trungkien1208/orcherd**](https://github.com/trungkien1208/orcherd) | 1 | Combines project navigation, agent cards and Git information in a Herdr workspace. | — | — | — |
| [**cormacc/dotagents**](https://github.com/cormacc/dotagents) | 1 | Displays the current Org task, local quotas and system load in Herdr. | — | — | — |
| [**Torbraw/herdr-setup**](https://github.com/Torbraw/herdr-setup) | 1 | Deploys a compact layout to ~/.config/herdr-app with backups, metering local Codex and Claude logins via provider-usage plus optional OpenCode. | Codex, Claude (+OpenCode) | — | Sidebar usage meters |

**[All 56 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-with-built-in-usage-and-system-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-with-built-in-usage-and-system-panels)

### Herdr app layouts that look like a code editor

*42 projects. Editor-style Herdr app layouts with explorer sidebars, file and diff panels, tab strips, and status lines.*

| Project | Stars | What it does | Editor Style | Built-in Panels | Tabs & Chrome |
|---|--:|---|---|---|---|
| [**dantech99/herdr-zed-layout**](https://github.com/dantech99/herdr-zed-layout) | 9 | Builds a Tokyo Night Zed layout with 7 zed-* mods, a 32px breadcrumb titlebar, drag-reordered tabs, and per-space Files and Changes panels. | Zed (Tokyo Night) | Agents, Files, Changes | 32px breadcrumbs, Zed tabs |
| [**h3y6e/dotfiles · dot_config/herdr-app**](https://github.com/h3y6e/dotfiles/tree/main/dot_config/herdr-app) | 6 | Groups spaces and tabs as projects and threads in a Zebra sidebar with Files/Changes panels, thin status bar, supporting mods, and RECIPE.md. | Zebra (flat editor) | Sidebar, Files, Changes | Unified sidebar tabs |
| [**EmmanuelVernet/herdr-neovim**](https://github.com/EmmanuelVernet/herdr-neovim) | 5 | Emulates LazyVim via 10 lazyvim* mods with bufferline, neo-tree, Trouble agents, lualine, noice cmdline, snacks pickers, which-key, and flash. | Neovim (LazyVim) | Neo-tree, Trouble, Lualine | Bufferline + pane winbars |
| [**jotyy/herdr-ovis-studio**](https://github.com/jotyy/herdr-ovis-studio) | 4 | Renders an Ovis Studio UI using 3 ovis-studio* mods, a ⌘P command bar, cutout tabs with split/zoom buttons, and an attention-grouped sidebar. | Ovis Studio | Sidebar, ⌘P bar, Status | Breadcrumbs, cutout tabs |
| [**mirkobozzetto/herdr-app-config**](https://github.com/mirkobozzetto/herdr-app-config) | 3 | Adds a keyboard-first layout with Ctrl+Space/Cmd+/ menus, Files/Review/Graph/Usage panels, and Claude Code, pi, omp, and Prime Agent support. | Keyboard-first (Mirko) | Files, Review, Graph, Usage | Full active, shrinking tabs |
| [**ChaimHong/agent-code**](https://github.com/ChaimHong/agent-code) | 1 | Pairs terminals with a VS Code-style editor that separates staged and unstaged changes. | — | — | — |
| [**yama-lei/herdr-editor-layout**](https://github.com/yama-lei/herdr-editor-layout) | 1 | Mirrors a VS Code workbench using activity and open-vscode mods, a 300px Explorer/Search/SCM sidebar, drag-and-drop uploads, and image paste. | VS Code | Explorer, Search, SCM | Command center, bottom tabs |
| [**honghuangdc/herdr-layout-soybean**](https://github.com/honghuangdc/herdr-layout-soybean) | 1 | Pairs a 256px spaces/agents sidebar and Chrome-style tabs with a 360px 6-tool Files/GitHub panel, 40px status bar, and #0b0b0b agentee theme. | Soybean (Chrome-tab) | Sidebar, Files/GitHub (6) | Chrome strip, no titlebar |
| [**csavur/herdr-cscode**](https://github.com/csavur/herdr-cscode) | 1 | Gives the Herdr app a VS Code-style workspace with Material file icons, Git change colors, a per-worktree changed-files view, single-click preview editor tabs, and an agent-maintained to-do list. | — | — | — |
| [**ivansolic/herdr-workspace-studio**](https://github.com/ivansolic/herdr-workspace-studio) | 1 | Adds a VS Code-style workbench layout to the Herdr app with a file explorer, source control, search, problems panel, and tabs for code, PDFs, Office documents, and diagrams. Includes an AI usage panel and pane trackers for Claude Code, Codex, and Gemini CLI. | — | — | — |

**[All 42 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-look-like-a-code-editor)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-that-look-like-a-code-editor)

### Herdr app layouts with Files, Changes and Git panels

*64 projects. Herdr app layouts pairing terminals with file trees, Git diff and staging panels, commit graphs, and PR views.*

| Project | Stars | What it does | Git, Diff & PR | File Explorer | Layout & Mods |
|---|--:|---|---|---|---|
| [**Dan4eck/herdr-prodsovet**](https://github.com/Dan4eck/herdr-prodsovet) | 20 | Adds PA-Advanced/Light layouts (5 mods) with a worktree/session tree, editor, ripgrep, Git Changes, gh GitHub/Issues, and Claude/Codex forking. | Changes, gh GitHub & Issues | Tabs, editor, MD, rg search | PA-Advanced/Light; 5 mods |
| [**KirillSachkov/herdr-kit**](https://github.com/KirillSachkov/herdr-kit) | 17 | Puts agent chats between a thread list and file changes in a separate Herdr layout. | — | — | — |
| [**carstenlucke/herdr-roundup**](https://github.com/carstenlucke/herdr-roundup) | 17 | Adds the Roundup layout with Git-filtered roundup-files, floating or tabbed roundup-preview (Markdown, PDF, CSV, code), and shipped hunk diffs. | Shipped changes & hunk diff | Icons, Git filter & preview | Roundup; files/preview/pane |
| [**Tuuxic/herdr-tuuxic**](https://github.com/Tuuxic/herdr-tuuxic) | 4 | Packs 18 mods and 26 themes into a framed layout with tuuxic-files previews, tuuxic-changes diffs/graph, command palette, and usage meters. | Diffs, commit/branch graph | tuuxic-files, read-only view | 3-col; 18 mods, 26 themes |
| [**kidoln/herdr_desktop_mods**](https://github.com/kidoln/herdr_desktop_mods) | 3 | Bundles 9 mods in the herdr-git layout with a VS Code Git panel, side-by-side diffs, commit graph, CRUD file manager, and a 52px icon rail. | VS Code Git, diffs & graph | Multi-select, CRUD, preview | herdr-git 52px rail; 9 mods |
| [**johanvillalbab/sho-herdr-mode**](https://github.com/johanvillalbab/sho-herdr-mode) | 3 | Builds the Craft-themed main-craft 3-column layout and 8 mods with localhost/Lima CI monitors, Files, craft-issues, git-graph, notes, and plans. | git-graph, branch & issues | Herdr shipped files panel | main-craft 3-col; 8 mods |
| [**JefersonMarcioEspindola/herdr-blue-sky**](https://github.com/JefersonMarcioEspindola/herdr-blue-sky) | 2 | Puts file changes, branch history and the project backlog beside agent conversations in English or Portuguese. | — | — | — |
| [**bborrero14/herdr-file-preview**](https://github.com/bborrero14/herdr-file-preview) | 2 | Renders GFM Markdown, zoomable Mermaid diagrams, diffs, and a GitLab-style commit graph beside a local/remote cwd tree in the main-fp layout. | Diffs & GitLab-style graph | Cwd tree, MD/Mermaid/code | main-fp; side panel or popup |
| [**alarboulletmarin/herdr-github**](https://github.com/alarboulletmarin/herdr-github) | 2 | Extends the main layout with Zed-style Changes (hunk staging, commit graph) and a gh GitHub panel for PRs, issues, CI failure logs, and boards. | Zed Changes, gh PR/CI/graph | Shipped Files panel | main; GitHub & Changes mods |
| [**jaskranx1/herdr-agent-lens**](https://github.com/jaskranx1/herdr-agent-lens) | 2 | Adds a 4-mode workspace (Build, Understand, Changes, Activity) with Claude/Codex inspection, split/unified diffs, commit graph, and GitHub PRs. | VS Code Git; diff/graph/PR | — | 4-mode; Agent Lens & themes |
| [**ash-grennan/herdr-dendro**](https://github.com/ash-grennan/herdr-dendro) | 2 | Organizes multiple coding agents in a keyboard-first Herdr app layout with project-grouped agent cards, a built-in tabbed file editor, and right-hand Files and Changes panels. Adds quick-open and session-switcher popups, a Ctrl+Space leader menu, and a status bar with branch and Claude quota readouts. | — | — | — |
| [**mdesantis1984/thiscloud-mod-herdr**](https://github.com/mdesantis1984/thiscloud-mod-herdr) | 1 | Adds offline voice dictation to a Herdr layout with a file browser, Git diffs and live subagent activity. | — | — | — |

**[All 64 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-with-files-changes-and-git-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-with-files-changes-and-git-panels)

### Herdr app layouts with sidebars and project trees

*29 projects. Layouts that pair a sidebar or project tree with panels for files and changes.*

| Project | Stars | What it does |
|---|--:|---|
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 73 | Pairs the Estro layout with 10 mod folders for Better Changes diffs, Better Files, Better Search, and Go-backed Branch PR and Issue panels. |
| [**hexxt-git/herdr-code**](https://github.com/hexxt-git/herdr-code) | 15 | Groups spaces by folder and opens files from the sidebar in code or Markdown editor tabs. |
| [**SOUMITRO-SAHA/herdr-mIDE**](https://github.com/SOUMITRO-SAHA/herdr-mIDE) | 6 | Adds a minimal IDE layout (4 mods) with a 440px right panel, Git-colored file tree, inline editor, tri-state staging, and syntax diff viewer. |
| [**theblack-don/don-layout**](https://github.com/theblack-don/don-layout) | 3 | Frames terminal panes between a fixed project rail with Git details and a panel for files and changes. |
| [**bepaldes/heimdall-agent**](https://github.com/bepaldes/heimdall-agent) | 3 | Adds a Git-aware file tree and live skills monitor to a Herdr layout. |
| [**senrecep/drover**](https://github.com/senrecep/drover) | 2 | Adds the Drover layout and standalone mods to the Herdr app, pairing a collapsible spaces and background-agent sidebar with switchable side panels for files, Git, code review, ports, pull requests, data, and a device simulator. Confirms destructive Git, process, and broadcast actions before running them. |
| [**wilfredinni/herdr-noodle**](https://github.com/wilfredinni/herdr-noodle) | 2 | Adds a compact macOS Herdr app layout combining a workspace-and-agent tree sidebar, file browser and editor, Git changes and commit graph, and AI commit-message generation via installed agent CLIs. |
| [**UNICKCHENG/Herdr-Git-Workspace**](https://github.com/UNICKCHENG/Herdr-Git-Workspace) | 1 | Follows local and SSH terminals with a Git sidebar for staging files, reviewing commits and tracking pull requests. |

**[All 29 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-with-sidebars-and-project-trees)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-with-sidebars-and-project-trees)

### Herdr app dark and monochrome minimal layouts

*24 projects. Whole-window Herdr layouts in near-black or graphite tones with restrained palettes, reduced chrome, and quiet sidebars.*

| Project | Stars | What it does | Palette | Layout & Chrome | Bundled Mods |
|---|--:|---|---|---|---|
| [**realtonypark/herdr-factory**](https://github.com/realtonypark/herdr-factory) | 17 | Applies a borderless warm near-black layout and 6 factory-* mods with a dot-matrix prompt home, recency sidebar, and Files/Changes toggle. | Warm near-black | Borderless, hover headers | 6 factory-* mods |
| [**othavi0/noctua-layout**](https://github.com/othavi0/noctua-layout) | 6 | Styles Herdr in blue-free graphite with Omarchy Noctua ANSI colors, a 52px avatar rail, Claude Code status dots, and git branch/diff counts. | Neutral graphite, no blue | 52px folding avatar rail | noctua-* (spaces, changes) |
| [**iampedii/afterhours**](https://github.com/iampedii/afterhours) | 5 | Adds dark and light terracotta (#d2704a) cards, a <160px icon rail, file tree, and an audio-reactive tab-bar equalizer with pixel figures. | Near-black & #d2704a | Rounded cards, <160px rail | Bundled mods in mods/ |
| [**skowalskidev/dark-night-herdr**](https://github.com/skowalskidev/dark-night-herdr) | 3 | Highlights the lead agent and reviewer above the team in a black layout with pastel accents. | — | — | — |
| [**paulasijit/herdr-config**](https://github.com/paulasijit/herdr-config) | 3 | Combines a black workspace with an editor that formats files on save and an OpenRig status board. | — | — | — |
| [**0OZ/coss-design**](https://github.com/0OZ/coss-design) | 3 | Frames the work area in one rounded shadcn dashboard-01 card with 1px hairlines, subtle header focus cues, and oz-spaces/oz-changes mods. | Near-black, grays + status | 1 rounded card, no frames | oz-* (oz-spaces, oz-changes) |
| [**cybertron288/herdr-nightfall**](https://github.com/cybertron288/herdr-nightfall) | 1 | Bundles 7 mods in a graphite shell with a 300px sidebar, git/Claude Code chips, and a Files, Changes, CI, Slack, and YouTube Music side panel. | Graphite whole-window | 300px sidebar, bottom chips | 7 (filetree, ci-dash, slack) |

**[All 24 projects →](catalog/02-herdr-app-layouts.md#herdr-app-dark-and-monochrome-minimal-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-dark-and-monochrome-minimal-layouts)

### Herdr app layouts in named color palettes such as Catppuccin, Nord and Dracula

*49 projects. Herdr layouts recolor the window in named palettes like Catppuccin, Dracula, Tokyo Night, or custom color schemes.*

| Project | Stars | What it does | Palette & Modes | Layout Scope | Bundled Mods |
|---|--:|---|---|---|---|
| [**MarcozVD/herdr-layout-catppuccin**](https://github.com/MarcozVD/herdr-layout-catppuccin) | 5 | Recolors Herdr in system-synced Catppuccin Mocha and Latte with #60b9fc accents, space-avatar icons, and a herdr-git-graph button. | Catppuccin (L+D system) | Full layout + 2 themes | spaces-icons, tabs-graph |
| [**kyle-avrett/herdr-square-dracula**](https://github.com/kyle-avrett/herdr-square-dracula) | 5 | Applies a gapless Dracula layout with Fira Code, a 140px sidebar, zero-padding square panes, lavender active borders, and keys.json bindings. | Dracula (mode: —) | Full (140px, gapless) | square-dracula-* mods |
| [**Mayloparra24/gentle-herdr**](https://github.com/Mayloparra24/gentle-herdr) | 4 | Syncs Gentle Shell themes into Herdr's 268px layout and bundles 6 gentle-* mods, file-tree icons, and a View/Edit gentle-editor tab. | Gentle Shell (L+D synced) | Default layout + theme sync | 6 gentle-* (theme, editor) |
| [**kryptamine/herdr-tui-mode**](https://github.com/kryptamine/herdr-tui-mode) | 4 | Brings the Herdr TUI workflow to the Herdr app in a Gruber Darker layout with a Ctrl+B prefix, a which-key hint bar, resize mode, and vim-style copy mode. Replaces the tab bar and Spaces sidebar with compact TUI-style status icons, Git counts, and topic lines. | — | — | — |
| [**glpecile/herdr-neos-config**](https://github.com/glpecile/herdr-neos-config) | 3 | Pairs Catppuccin themes with a custom Neos layout and editable tab titles. | — | — | — |
| [**VanKurnia/herdr-van**](https://github.com/VanKurnia/herdr-van) | 1 | Styles Herdr in Tokyo Night (#1a1b26) over a faded paper grid, adding git space cards, agent-rename menus, and a Ctrl+B TUI prefix mod. | Tokyo Night (Dark) | Full layout + paper grid | Ctrl+B prefix, icons, rename |
| [**ritiksahni/herdr-kaapi**](https://github.com/ritiksahni/herdr-kaapi) | 1 | Provides a standalone filter-coffee kaapi.json theme and optional layout with #1C1612 terminals, #EADFCB cream text, and a brass focus ring. | Kaapi (Dark only) | Theme + optional layout | Built-in panels |
| [**dmazlum/herdr-rgb**](https://github.com/dmazlum/herdr-rgb) | 1 | Cycles focused pane borders through RGB hues while working, pairing system dark/light themes with tab-bar search and cmd-shift-g calm mode. | RGB (Light+Dark, system) | Full layout + 2 themes | RGB mods + keys.json (calm) |
| [**bladescepter/herdr-xiyuan**](https://github.com/bladescepter/herdr-xiyuan) | 1 | Extends Herdr's main layout with Flexoki/Omarchy/OS theme sync, 4 xiyuan-* mods, a 10-folder launch menu, and Git stage/commit/push actions. | Flexoki / Omarchy (L+D) | Main layout + theme-sync | 4 xiyuan-* (theme, changes) |
| [**HuangYujun-JunkyTalent/herdr-tui**](https://github.com/HuangYujun-JunkyTalent/herdr-tui) | 1 | Recreates the Herdr 0.9.5 TUI in #15191f Dracula with MesloLGS NF, numbered tabs, machines/spaces column, and a cmd-e git/editor sidebar. | Dracula #15191f (Dark) | Full TUI-style layout | tui-tabs/spaces/agents-list |
| [**drinktee/herdr-cyber-dos**](https://github.com/drinktee/herdr-cyber-dos) | 1 | Styles a square two-pane Solarized Dark Higher Contrast teal layout with a 32px top bar, machine-grouped spaces, and urgency-sorted agents. | Solarized Dark HC (Dark) | Square two-pane + topbar | mods/ (unnamed) |

**[All 49 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)

### Herdr app glass, islands and floating-card layouts

*54 projects. Herdr app layouts that draw sidebars, tabs, and panes as rounded floating cards, islands, or translucent glass.*

| Project | Stars | What it does | Surface & Blur | Theme & Accent | Bundled Mods |
|---|--:|---|---|---|---|
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 23 | Styles frosted cards with 10px gaps, space-grouped agents, and an Appearance dialog for 5 glass levels and 7 built-in or custom backgrounds. | Frosted glass, 5 levels | Neutral dark + level bars | Appearance, Spaces, Agents+ |
| [**CodeyPacker/herdr-mods**](https://github.com/CodeyPacker/herdr-mods) | 20 | Renders panels as rounded card islands in any theme and adds a Messenger-style Claude Code/Codex chat pane with branch, git-good, and jump. | Rounded card islands | Any selected theme | branch, git-good, hey-chat+ |
| [**Hon-Lu/herdr-threads**](https://github.com/Hon-Lu/herdr-threads) | 7 | Draws light/dark frosted cards on wallpaper with sliding indicators, terminal address copy, file browser, folder picker, and waiting-agent bell. | — | — | — |
| [**Yofukashiya/herdr-islands**](https://github.com/Yofukashiya/herdr-islands) | 4 | Floats panels as rounded cards 12px apart on an indigo grid with active-space accents, AI limits bar, hover agent previews, and xlsx viewer. | Rounded cards, 12px gaps | Per-space active accent | AI limits bar, Mods, xlsx |
| [**AndyWang505/herdr-tokyo-flow**](https://github.com/AndyWang505/herdr-tokyo-flow) | 3 | Splits a Tokyo Night workspace into floating glass cards for the agent tree and terminals. | — | — | — |
| [**Calonca/herdr-orbit-look**](https://github.com/Calonca/herdr-orbit-look) | 3 | Places dark glass side-by-side panes over a space backdrop with per-space color/symbol outlines, 7 themes, and a CPU/RAM/disk/agent status bar. | Dark glass over space pic | Per-space outline, 7 themes | orbit, orbit-* mods |
| [**KiyarashFarahani/herdr-nocturne**](https://github.com/KiyarashFarahani/herdr-nocturne) | 3 | Adds the Nocturne translucent layout, theme, and six companion mods to the Herdr desktop app with rounded terminal panes, warm controls, and sectioned agent statuses. Includes eight public-domain paintings and a top-bar Shuffle button to cycle background artwork. | — | — | — |
| [**yogacp/polaris**](https://github.com/yogacp/polaris) | 2 | Adds a night-sky glass layout with astronaut agent icons and a choice of wallpapers. | — | — | — |
| [**dtellz/dtellz-dark-islands**](https://github.com/dtellz/dtellz-dark-islands) | 2 | Frames 14px rounded cards 12px apart with desktop blur behind dark panels, solid Files/Changes, and 6 adapted panels in the dtellz-dark palette. | 14px cards + desktop blur | dtellz-dark vivid palette | 6 adapted panels (spaces+) |
| [**NA29/na29s-islands**](https://github.com/NA29/na29s-islands) | 2 | Separates macOS panels into islands with a 268px sidebar, per-layer opacity toggle, 15 dark themes, tmux keys, vim Go to, and Cmd+, Settings. | Islands, per-layer opacity | 15 dark themes + accent | Settings, Go to, activity |
| [**dragonguy888/herdr-holiday-layout**](https://github.com/dragonguy888/herdr-holiday-layout) | 2 | Layers 50% dark glass on a snowy sky with 8-color fairy lights that blink when an agent needs attention, a holiday countdown, and no outside IO. | 50% dark glass on snowy sky | 8-color twinkling lights | holiday-brand, lights+ |

**[All 54 projects →](catalog/02-herdr-app-layouts.md#herdr-app-glass-islands-and-floating-card-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-glass-islands-and-floating-card-layouts)

### Herdr app layouts that imitate operating systems and desktops

*28 projects. Layouts that restyle the Herdr app after operating systems and desktops such as macOS, NeXTSTEP, BeOS, Omarchy, and dwm.*

| Project | Stars | What it does | OS / Desktop | Signature Chrome | Key Panels |
|---|--:|---|---|---|---|
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 34 | Rebuilds Omarchy with flat wallpaper tiles, Claude/Codex/pi status spinners, 5-hour/7-day AI quotas, file trees, Git diffs, and commit graphs. | Omarchy | Flat tiles over wallpaper | Agents, AI quota, Git graph |
| [**hawkeyedesi/herdr-macintosh**](https://github.com/hawkeyedesi/herdr-macintosh) | 4 | Styles Herdr as Classic Mac with 3 layouts, 3 themes, striped title bars, beveled controls, Departure Mono pixel font, and an icon strip. | Classic Mac (3 editions) | Striped title bars, bevels | Spaces, icon strip, About |
| [**attractify-logan/herdr-snowleopard**](https://github.com/attractify-logan/herdr-snowleopard) | 3 | Restyles Herdr as Mac OS X 10.6 with a 22px menu bar, Claude/Codex gauges, tear-off Aqua windows, a glass Dock, Finder source list, and Notes. | Mac OS X 10.6 Snow Leopard | 22px menu, Aqua, glass Dock | Source list, usage, Notes |
| [**kppv/herdr-mac-native**](https://github.com/kppv/herdr-mac-native) | 3 | Provides 3 macOS layouts (Native, Dark, Glass) via 5 shared mods, using capsule tabs, rounded SF Mono terminal cards, and #0a84ff accents. | Modern macOS (3 layouts) | No titlebar, capsule tabs | Spaces, capsule, side panel |
| [**ashuttl/sosumi**](https://github.com/ashuttl/sosumi) | 2 | Wraps Herdr terminals in a Mac OS 9 Platinum window with a working desktop menu bar. | — | — | — |
| [**pablokbs/herdr-app-dwm**](https://github.com/pablokbs/herdr-app-dwm) | 1 | Tiles terminals in two dwm-inspired layouts with keyboard focus controls. | — | — | — |
| [**jjongkwann/herdr-jk**](https://github.com/jjongkwann/herdr-jk) | 1 | Adds a persistent split browser to an Omarchy-inspired Herdr desktop layout. | — | — | — |
| [**pawann-2000/herdr-dwm**](https://github.com/pawann-2000/herdr-dwm) | 1 | Tiles Herdr like dwm with 8 mods, an 18px tag bar, master-and-stack panes, neo-tree, sessions/agents, file preview, and a reader browser. | dwm (tiling window manager) | 18px tag bar, 1px borders | Neo-tree, agents, preview |

**[All 28 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-imitate-operating-systems-and-desktops)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-that-imitate-operating-systems-and-desktops)

### Herdr app layouts that imitate apps, websites and hardware devices

*37 projects. Custom layouts restyle Herdr after desktop apps, web portals, paper stationery, and hardware devices.*

| Project | Stars | What it does | Imitates | Key Controls | Bundled Mods |
|---|--:|---|---|---|---|
| [**JasonHualun/hualun-qq2007**](https://github.com/JasonHualun/hualun-qq2007) | 12 | Turns Herdr agents into QQ-style contacts for private chats, group conversations and task assignments. | — | — | — |
| [**iampedii/looseleaf**](https://github.com/iampedii/looseleaf) | 5 | Renders terminals and Files/Changes on torn sheets over a light warm-cream desk and ruled parchment sidebar with Looseleaf SVGs and Kevin Sans. | Looseleaf hand-drawn UI | Inked slips, tabs, Cmd-P | — |
| [**jordan-sussman/herdr-instrument**](https://github.com/jordan-sussman/herdr-instrument) | 4 | Spins tape reels while agents work and lights up a speaker grille when one needs your attention. | — | — | — |
| [**wilbeibi/herdr-qq2006**](https://github.com/wilbeibi/herdr-qq2006) | 3 | Turns Herdr terminals into QQ 2006 chat windows and shows agents waiting for replies in a buddy list. | — | — | — |
| [**evanhickman/herdr-layouts**](https://github.com/evanhickman/herdr-layouts) | 3 | Styles tabs as Gruvbox TR-808 step keys and agent states on LEDs, adding git/PR/machine polling and a playable six-sound AVAudioEngine drum kit. | Roland TR-808 drum machine | 16-step drum, tempo scroll | 3 (hr808, -spaces, -agents) |
| [**yurseria/herdr-slack**](https://github.com/yurseria/herdr-slack) | 2 | Maps repos to sections, worktrees to channels, and Claude Code/Codex sessions to light/dark threaded chats with tool-run counts and Korean UI. | Slack desktop app | Channel tabs, chat, composer | 4 (slack*, chat-preview) |
| [**jo9900/herdr-ring-themes**](https://github.com/jo9900/herdr-ring-themes) | 1 | Frames the active terminal with seven smaller session views on a single sheet of blueprint paper. | — | — | — |
| [**ccamel/herdr-jupiter-8**](https://github.com/ccamel/herdr-jupiter-8) | 1 | Maps spaces, tabs and live agent activity onto the controls of a Roland Jupiter-8 synthesizer. | — | — | — |
| [**waqar2403/claude-in-herdr**](https://github.com/waqar2403/claude-in-herdr) | 1 | Recreates the Claude desktop layout around Claude Code with searchable sessions grouped by folder beside the chat. | — | — | — |

**[All 37 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-imitate-apps-websites-and-hardware-devices)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-layouts-that-imitate-apps-websites-and-hardware-devices)

### Herdr app sci-fi, space, anime and tactical HUD layouts

*56 projects. Layouts and mods restyle Herdr into sci-fi consoles, space scenes, anime workspaces, and tactical command HUDs.*

| Project | Stars | What it does | Theme | HUD Telemetry | Layout |
|---|--:|---|---|---|---|
| [**Dylan0203/herdr-layout-eva**](https://github.com/Dylan0203/herdr-layout-eva) | 17 | Styles Herdr as an EVA 90s HUD with 11 mods, cut-corner plates, 7-seg host Mac readouts, and Claude Code SYNC RATE metrics. | EVA 90s command HUD | 7-seg Mac stats, SYNC RATE | Topo backdrop, kanji alerts |
| [**CarlosHPlata/herdr-termlink**](https://github.com/CarlosHPlata/herdr-termlink) | 16 | Restyles Herdr as a NASA-punk mission console with 5 mods, pixel-sprite agents, a 3-state rail, and a keyboard Files/Changes panel. | Retro NASA-punk | Telemetry bar, agent counts | 3-state rail, Files/Changes |
| [**tiago-peixoto/grand-fleet-herdr**](https://github.com/tiago-peixoto/grand-fleet-herdr) | 11 | Skins Herdr as a One Piece pirate fleet with animated ships per Space, Straw Hat agent state poses, and optional Firstmate captain marks. | One Piece pirate fleet | Ship & crew state poses | Native nav, ordinary panes |
| [**no-complect/herdr-nostromo**](https://github.com/no-complect/herdr-nostromo) | 5 | Maps spaces to planets and agents to moons on a starship console that signals messages between spaces. | — | — | — |
| [**Jiqize/herdr-maid-adv**](https://github.com/Jiqize/herdr-maid-adv) | 4 | Turns Herdr into a 9-character anime maid café visual novel with a dialogue queue, affection tracking, 360px stage, and hc send/keys replies. | Anime maid café ADV | Dialog queue, duty bar, log | No sidebar, 178px ADV box |
| [**ball42/herdr-scruffy**](https://github.com/ball42/herdr-scruffy) | 4 | Themes Herdr in 18 day/night Star Wars scenes with a Claude grid, color-blind-safe status, and a hook-driven urgency rail for prompt replies. | — | — | — |
| [**hosom/herdr-evangelion**](https://github.com/hosom/herdr-evangelion) | 3 | Styles Herdr with three Evangelion palettes and reserves red for blocked agents. | — | — | — |
| [**tonbistudio/berserk-1998**](https://github.com/tonbistudio/berserk-1998) | 3 | Turns Herdr into a Berserk 90s anime war camp with painted portraits, Claude/Codex/Gemini weapon icons, Space shields, and a Missions panel. | Berserk 1997-98 anime | Battle tally, weapon icons | Painted BG, Missions panel |
| [**Sabale302/herdr-shadow-fleet**](https://github.com/Sabale302/herdr-shadow-fleet) | 2 | Gives each agent a shadow portrait that follows it across the sidebar, tabs and pane headers. | — | — | — |
| [**migzepeda/herdr-shelter-v2**](https://github.com/migzepeda/herdr-shelter-v2) | 2 | Styles Herdr as a SHELTER-OS phosphor console with 6 view tiles, spinning gears, Green/Sage/Amber palettes, and 4 matching external app themes. | SHELTER-OS phosphor | Status bar, spinning gears | 6 tiles, 3 dark palettes |
| [**jesperls/Orrery**](https://github.com/jesperls/Orrery) | 2 | Turns the Herdr app into a pannable, zoomable ASCII cosmos where spaces appear as planetoids, agents as orbiting spacecraft, and SSH hosts as star systems. Includes floating resizable terminal, Files, Changes, Fleet Monitor, and Markdown note windows with edge snapping and a full-screen focus mode. | — | — | — |

**[All 56 projects →](catalog/02-herdr-app-layouts.md#herdr-app-sci-fi-space-anime-and-tactical-hud-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-sci-fi-space-anime-and-tactical-hud-layouts)

### Herdr app cyberpunk, Matrix and neon layouts

*32 projects. Cyberpunk, Matrix, neon-noir, and synthwave layouts style Herdr with neon palettes, animated effects, and mods.*

| Project | Stars | What it does | Neon Palette | Animated Effects | Bundled Mods |
|---|--:|---|---|---|---|
| [**jpisgeek/nightwire**](https://github.com/jpisgeek/nightwire) | 5 | Applies Rex Static Noir ANSI colors over smoky translucent panels with a clickable machine-space-session fleet strip and optional Exchange. | Cyan focus, hot-pink accents | Spinning/pulsing indicators | Fleet, sidebar & Exchange |
| [**TwoD97/neon-borough**](https://github.com/TwoD97/neon-borough) | 3 | Frames Herdr in a cyberpunk rooftop workshop with a robot crew showing agent states and 17 mods including pr-hub PR scheduling and secrets. | Cyan & violet on gunmetal | Animated robot crew activity | 17 mods (incl. pr-hub) |
| [**no-complect/herdr-vectron**](https://github.com/no-complect/herdr-vectron) | 3 | Applies a vector-arcade Herdr app layout with dark boxed panels, glowing interaction flashes, a live agent context inspector, and a provider quota meter. Bundles 24 companion mods for agents, files, changes, command palettes, notes, and mod management. | — | — | — |
| [**0xjuanma/dark**](https://github.com/0xjuanma/dark) | 2 | Styles Herdr in the 0xdark palette and marks working agents with cyan spinners that span their sidebar rows. | — | — | — |
| [**BenGlasser/herdr-nightdrive**](https://github.com/BenGlasser/herdr-nightdrive) | 2 | Styles Herdr with synthwave pixel titles, pulsing dash-lamp agent icons, and a Dash cluster for 5h/7d Claude Code usage, cost, and cache. | Magenta #ff2bd6 / #00f0ff | Pulsing/flashing dash lamps | Files, Changes, Dash, PRs |
| [**jibone/herdr-cybrpnk-theme**](https://github.com/jibone/herdr-cybrpnk-theme) | 1 | Displays spaces as oscilloscopes and agents as portrait cards in a dark cyberpunk sidebar. | — | — | — |
| [**przemyslvw/matrix-falls**](https://github.com/przemyslvw/matrix-falls) | 1 | Draws active agents as figures in a green code waterfall that washes them away when idle. | — | — | — |
| [**JAAvila-Of/herdr-termlink-protocol**](https://github.com/JAAvila-Of/herdr-termlink-protocol) | 1 | Gives the sidebar and header a green phosphor display with pixel lettering and scan lines. | — | — | — |

**[All 32 projects →](catalog/02-herdr-app-layouts.md#herdr-app-cyberpunk-matrix-and-neon-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-cyberpunk-matrix-and-neon-layouts)

### Herdr app pixel-art RPG, retro game and franchise layouts

*49 projects. Restyle Herdr as pixel-art RPGs, retro games, or franchise worlds with agents rendered as heroes and party cards.*

| Project | Stars | What it does | Game / Style | Agent Mapping | Mechanics |
|---|--:|---|---|---|---|
| [**raymondddenny/herdr-setup**](https://github.com/raymondddenny/herdr-setup) | 8 | Animates chibis across Cozy/Christmas packs and five scenes, adding image/PDF preview, iOS/Android simulator panes, and a Claude usage meter. | Cozy pixel chibi (2 packs) | Space -> chibi class scene | Pack switch + sim/PDF panes |
| [**murtuzaalisurti/herdr-pixel-layout**](https://github.com/murtuzaalisurti/herdr-pixel-layout) | 6 | Frames Herdr as a retro VGA/DOS window via six pixel-* mods with bitmap headings, square 2px frames, and 32x32 SVG agent-state cards. | Retro VGA/DOS pixel window | Card + 32x32 SVG scene | Orange focus + ctrl-shift-l |
| [**rbobillot/herdrmon**](https://github.com/rbobillot/herdrmon) | 5 | Turns spaces into Hoenn towns where Pokémon represent agents and gain levels as they finish turns. | — | — | — |
| [**cainevoss/herdr-usagi**](https://github.com/cainevoss/herdr-usagi) | 2 | Brings Chiikawa characters into Herdr with pixel art scenes that change throughout the day. | — | — | — |
| [**darkness184/pixel-mine**](https://github.com/darkness184/pixel-mine) | 2 | Toggles a 395px Sakura sidebar between RPG cards and a 2.5D world with eight chibis, a character-creator skill, Pomodoro, and Codex quota. | Sakura Night 2.5D chibi | 8 RPG chibis + custom | Cards/World toggle, jump |
| [**PowershellNinja/herdr-aperture**](https://github.com/PowershellNinja/herdr-aperture) | 2 | Wraps Herdr app terminals in an Aperture Science Enrichment Center look with facility panels and an overseer that comments on agent activity. | — | — | — |
| [**Pfshein/Eldritch-herdr**](https://github.com/Pfshein/Eldritch-herdr) | 1 | Places agents on an animated Innsmouth shoreline by status and lets you click a figure to open its terminal. | — | — | — |
| [**KaivinC/herdr-huoxia**](https://github.com/KaivinC/herdr-huoxia) | 1 | Gives each agent a Legend of Mortal character portrait with health and qi bars. | — | — | — |
| [**SimonZanta/herdr-mafia**](https://github.com/SimonZanta/herdr-mafia) | 1 | Turns agents into Mafia characters with portraits and Czech voice lines alongside a live map of Lost Heaven. | — | — | — |
| [**jzetterman/herdr-pixelherd**](https://github.com/jzetterman/herdr-pixelherd) | 1 | Groups machine agents in a 268px IBM VGA bitmap sidebar using light, dark, or Omarchy themes with bobbing duck, frog, cat, or penguin cards. | DOS VGA animal sidebar | Duck, frog, cat, penguin | Connect btn + theme sync |
| [**SwappyB/herdr-minecraft**](https://github.com/SwappyB/herdr-minecraft) | 1 | Dresses the Herdr app as Minecraft, with an inventory panel listing spaces as worlds and agents with item badges. | — | — | — |

**[All 49 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)

### Herdr app fantasy villages, dungeons and adventuring parties

*33 projects. Layouts that turn agents into adventurers exploring a fantasy setting or members of a party.*

| Project | Stars | What it does |
|---|--:|---|
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 65 | Maps coding agents to hero classes in an isometric fantasy village with activity-hook animations, subagent wisps, and day-night lighting. |
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 51 | Renders eight RPG job sprites with HP/SP context-quota bars, fantasy machine buildings, and git counts for Claude Code, Codex, and OpenCode. |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 30 | Turns agents into Fellowship pixel sprites across seven realms, shifting Shire light to Mordor dark themes with context bars and alert sounds. |
| [**FunnyQ/herdr-layout-p5**](https://github.com/FunnyQ/herdr-layout-p5) | 11 | Restyles Herdr after Persona 5 across ten p5-* mods with slanted headers, cache-HP and context-SP party cards, dialogs, and a command palette. |
| [**davidvgilmore/RuneSpace**](https://github.com/davidvgilmore/RuneSpace) | 7 | Shows agents at work in a medieval village and opens each terminal when you click its character. |
| [**NaufalRozan/herdventure**](https://github.com/NaufalRozan/herdventure) | 3 | Turns agents into island heroes who battle while working and gather at the quest board when they need input. |
| [**cubha/herdr-pixel-quest**](https://github.com/cubha/herdr-pixel-quest) | 3 | Styles Herdr as a Korean-labeled dungeon RPG inventory with gold frames, 48 tiered portraits, 24px animated status icons, and 8-bit alert SFX. |
| [**fboucher/prime-time-dungeon**](https://github.com/fboucher/prime-time-dungeon) | 1 | Casts agents as dungeon game show contestants who wave for attention and rest by a campfire when idle. |
| [**JinHang02/herdr-pokemon**](https://github.com/JinHang02/herdr-pokemon) | 1 | Shows a Pokémon party reacting to agent activity below your Herdr chat. |

**[All 33 projects →](catalog/02-herdr-app-layouts.md#herdr-app-fantasy-villages-dungeons-and-adventuring-parties)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-fantasy-villages-dungeons-and-adventuring-parties)

### Herdr app pixel-art offices, buildings and coworker scenes

*62 projects. Herdr layouts and mods depict coding agents as coworkers, pets, or workers in pixel-art offices, buildings, and towns.*

| Project | Stars | What it does | Scene | Avatars | Animations |
|---|--:|---|---|---|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 127 | Maps spaces to night-office floors and machines to metro lines, seating Claude Code, Codex, OpenCode, and Antigravity as draggable pets. | Night office + metro lines | Pixel pets at MacBook desks | Typing, break, shipped |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 28 | Adds a ctrl-shift-i office strip above terminals that jumps to sessions on click, with chibi staff, animal interns, video calls, and a cat. | Top strip above terminals | Chibis, animal interns, cat | Cooler chat, nap, confetti |
| [**michaellandi/herdr-office-layout**](https://github.com/michaellandi/herdr-office-layout) | 25 | Draws agents and hc run helpers as blob people in a QuickJS/GPUI open-plan office, with lounge breaks and clickable Y/N approval cards. | Open-plan floor above tabs | Blob people + hc helpers | Typing, lounge, raise hand |
| [**funny-it-worked-last-time-gsv/herdr-sit-and-watch**](https://github.com/funny-it-worked-last-time-gsv/herdr-sit-and-watch) | 6 | Adds a sidebar with robot desk workers, judging or sleeping pets, and a red-armchair dev escalating from focus to ovations and confetti. | Sidebar with red armchair | Robots, pets, armchair dev | Armchair hype, confetti |
| [**Skaanning/officetime**](https://github.com/Skaanning/officetime) | 5 | Fills the window with a top-down multi-room office, seven team desk layouts, box departures, HELP!! alerts, confetti, and Waffles the dog. | Full top-down office floor | Coworkers + Waffles the dog | Typing, HELP!!, room wander |
| [**lcalmsky/herdr-cozy-office**](https://github.com/lcalmsky/herdr-cozy-office) | 5 | Displays coding-agent sessions as coworkers at desks in a startup-loft office inside a Herdr app picture-in-picture window. Groups sessions into Needs you, Working, and Done cards with a repository rail and Claude account usage badges. | — | — | — |
| [**s3kzk/herdr-rooms**](https://github.com/s3kzk/herdr-rooms) | 4 | Draws spaces as rooms in 9 buildings and 4 towns with sidebar/top-bar modes, 14 agent sprites, click-to-jump, and right-click space creation. | 9 buildings + 4 towns | 14 costumed agent sprites | Hard hat, !, nightcap |
| [**zuccs/herdr-office-layout**](https://github.com/zuccs/herdr-office-layout) | 4 | Groups spaces onto colored desk rugs with clickable workers, agent-colored shirts, NEEDS YOU and DVD states, a cat, and day-night lighting. | Office floor + space rugs | Custom workers, shirts, cat | Typing, jump !, zZz, DVD |
| [**LexingtonStanley/herdr-mainframe**](https://github.com/LexingtonStanley/herdr-mainframe) | 4 | Turns the Herdr app into a pixel-art city ("The Grid") with one tower per machine, one room per space, and 44 pixel characters for agents, alongside a traditional desk layout and Cyan Matrix theme. Bundles panels for Asks, Files, Changes, To-do, Timeline, Blender MCP viewports, cross-machine resources, dev server screenshots, pull requests, and usage. | — | — | — |
| [**dogancanyildiz/herdr-agent-hq**](https://github.com/dogancanyildiz/herdr-agent-hq) | 4 | Turns the Herdr app into a dark Ayu pixel-art office layout and companion mods with department rooms, project cards, and agents at desks. Switches between work terminals, the office floor, Claude, Codex, and Antigravity quota and cost boards, rtk savings, skillshare inventory, and machine vitals. | — | — | — |
| [**kwonyg/coding-factory-herdr**](https://github.com/kwonyg/coding-factory-herdr) | 3 | Shows agents as pixel factory workers who hammer above your terminals while they work. | — | — | — |
| [**danmin20/herdr-layout-danji**](https://github.com/danmin20/herdr-layout-danji) | 2 | Turns the sidebar into a pixel apartment with one floor per space and agents at desks. | — | — | — |

**[All 62 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-offices-buildings-and-coworker-scenes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-pixel-art-offices-buildings-and-coworker-scenes)

### Herdr app animated pets, creatures and farm scenes

*60 projects. Layouts and mods that render Herdr agents or panels as animated pets, Pokémon, RPG heroes, plants, koi, or sheep.*

| Project | Stars | What it does | Creature / Pet | Status Reactions | Placement |
|---|--:|---|---|---|---|
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Renders agents in a standalone bottom strip as the first 151 pixel-art Pokémon with click-to-jump and an alt-shift-p sprite picker. | First 151 Pokémon | Walk, nap, ! blocked, ✓ | Bottom strip (112px) |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 18 | Maps agents in a standalone mod to 974 Pokémon and 104 forms with Mega Evolution, item/box menus, and drag-to-battle wild encounters. | 974 Pokémon, 104 forms | Walk, nap, ! blocked, Mega | Ground strip + sidebar |
| [**denonmaryland/project-pals**](https://github.com/denonmaryland/project-pals) | 12 | Pairs Herdr spaces with pocket-pet pals in a Linux full layout with topic tabs, git worktrees, systemd/CLI, and multi-harness pal handoffs. | Pocket pets (project pals) | Arrived/work/done/held pose | Space/tab crew + overlay |
| [**mukiwu/herdr-crew-rpg**](https://github.com/mukiwu/herdr-crew-rpg) | 10 | Turns Claude Code and Codex crew=1 terminals into RPG heroes in a standalone mod fighting five bosses with HP/MP quotas and send/stop. | RPG heroes & 5 bosses | Boss fight, campfire, HP/MP | Sidebar + battlefield tab |
| [**jparkerweb/herdr-layout--code-garden**](https://github.com/jparkerweb/herdr-layout--code-garden) | 9 | Installs a full layout, mods, and themes turning agents into 16 growing pixel houseplants with watering-can jumps and 70 clickable sky scenes. | 16 potted pixel houseplants | Grow, droop, bloom, doze | Header, sidebar, status bar |
| [**anthonymq/pokemon-herdr**](https://github.com/anthonymq/pokemon-herdr) | 9 | Restyles Herdr as a full Kanto Pokédex layout with project mascots, LCD cards, and 6-Pokémon party XP from turns, commits, and merges. | 151 Kanto Pokémon & party | Bob, pulse, sparkle, sleep | Pokédex panel, drawer, bar |
| [**kwansing14/herdr-koi-pond**](https://github.com/kwansing14/herdr-koi-pond) | 8 | Places a standalone 124px pixel-art koi pond below the agents list where three koi swim, scatter on click, and shift lighting by system clock. | 3 pixel-art koi fish | — | 124px under agents list |
| [**giuliocapecchi/herdr-pets**](https://github.com/giuliocapecchi/herdr-pets) | 6 | Hatches each agent on first prompt into 18 pixel-art species via a full Pets layout and mods with 5 rarities, 1/50 shinies, and stat cards. | 18 species, 1/50 shiny | Hatch, hop, !, cheer, sleep | Sidebar agents + top row |
| [**JeongSoonMin/herdr-jesomi-cozy**](https://github.com/JeongSoonMin/herdr-jesomi-cozy) | 3 | Places a Maltipoo puppy behind translucent terminals in a watercolor room with day and night scenes. | — | — | — |
| [**JeongSoonMin/herdr-jesomi-diary**](https://github.com/JeongSoonMin/herdr-jesomi-diary) | 3 | Adds a Maltipoo companion to a pastel diary layout with floating sidebar cards. | — | — | — |
| [**minhtriit96/herdr-ant-camp**](https://github.com/minhtriit96/herdr-ant-camp) | 3 | Turns agents into ants on forest trails beneath a tent that houses your terminal. | — | — | — |
| [**adamentwistle/herdr-woolhill**](https://github.com/adamentwistle/herdr-woolhill) | 2 | Draws agents as sheep and stalking wolves in a standalone hillside mod with wool upgrades, time-of-day lighting, and a ctrl-shift-h overlay. | Sheep flock + wolf | Graze, rest, hop+wool, wolf | 144px bottom strip + overlay |

**[All 60 projects →](catalog/02-herdr-app-layouts.md#herdr-app-animated-pets-creatures-and-farm-scenes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-animated-pets-creatures-and-farm-scenes)

### Herdr app cat and kitten companions

*8 projects. Cats that react to agent activity in the desktop app.*

| Project | Stars | What it does |
|---|--:|---|
| [**tomasz-tomczykiewicz/herdr-kitty**](https://github.com/tomasz-tomczykiewicz/herdr-kitty) | 2 | Pairs pixel cats with a Claude Code session panel and keyboard shortcuts. |
| [**qb-bbq-bq/nyaherdr-layout**](https://github.com/qb-bbq-bq/nyaherdr-layout) | 1 | Gives each agent a Nyan Cat that flies through portals beneath the terminal while the agent works. |
| [**itriumid/felterra-deskmate-herdr**](https://github.com/itriumid/felterra-deskmate-herdr) | 0 | Adds a pixel art cat that walks along the dock to the space where an agent needs you. |
| [**nowgnas/herdr-cat-garden**](https://github.com/nowgnas/herdr-cat-garden) | 0 | Switches between a garden of pixel cats and a four-column Kanban board showing agent terminals across spaces. |

**[All 8 projects →](catalog/02-herdr-app-layouts.md#herdr-app-cat-and-kitten-companions)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-cat-and-kitten-companions)

### Herdr app airport, sports and ship scene layouts

*23 projects. Scene layouts map Herdr agents onto airport boards, ATC towers, football and tennis stadiums, and a medieval galley.*

| Project | Stars | What it does | Agent Mapping | Live State Cues | Interactions |
|---|--:|---|---|---|---|
| [**adamentwistle/herdr-departures**](https://github.com/adamentwistle/herdr-departures) | 6 | Renders a top-window airport split-flap board over terminals, flipping yellow-on-black flight rows and promoting blocked agents as DELAYED. | Flight row per coding agent | Drum-flip; DELAYED to top | Press row to jump to agent |
| [**jaredlyon/herdr-sfmta**](https://github.com/jaredlyon/herdr-sfmta) | 2 | Shows each agent as a train moving along a San Francisco railway above your terminals. | — | — | — |
| [**lcalmsky/herdr-control-tower**](https://github.com/lcalmsky/herdr-control-tower) | 2 | Maps Claude Code, Codex, and Gemini as side-view aircraft sliding across four night ATC runways via tower, tower-rail, and pulse mods. | Aircraft across 4 runways | Slides planes; status dot | Pulse switches tmux/Orca |
| [**AnshulKanwar/herdr-atc**](https://github.com/AnshulKanwar/herdr-atc) | 2 | Plots agents as callsigns on a concentric ATC radar with no external scripts or network, flying outer rings and pulsing blocked ones red. | Callsigns (AG1, AG12…) | Outer fly, red pulse, center | LAYOUT button, cmd-shift-l |
| [**OrenTheRed/herdr-themes**](https://github.com/OrenTheRed/herdr-themes) | 2 | Turns Claude Code and Codex into football players across five club packs with classic themes, stadium pitch layouts, and an SVG team generator. | Players; tool shirt sponsor | Dribbles, VAR, GOOOL!, idle | Click player/tab; Cmd+[/] |
| [**xsreality/the-silk-road**](https://github.com/xsreality/the-silk-road) | 1 | Sends agents across a Silk Road map in caravans that stop to camp when work ends. | — | — | — |
| [**ondrapopik/herdr-galley-layout**](https://github.com/ondrapopik/herdr-galley-layout) | 1 | Draws coding agents as pixel-art rowers chained to space-grouped medieval galley benches with hull labels and time-of-day sky lighting. | Rowers; spaces as hull runs | Rowing, broken oar, idle | Click rower; hover note |

**[All 23 projects →](catalog/02-herdr-app-layouts.md#herdr-app-airport-sports-and-ship-scene-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-airport-sports-and-ship-scene-layouts)

### Herdr app color themes and theme generators

*51 projects. Color themes, layout palettes, and system-synced or interactive theme editors and generators for the Herdr app.*

| Project | Stars | What it does | Type | Palettes / Source | Install Format |
|---|--:|---|---|---|---|
| [**hembramnishant50-glitch/omarchy-coppernight-theme**](https://github.com/hembramnishant50-glitch/omarchy-coppernight-theme) | 115 | Extends the Copper Night desktop palette to Herdr and other terminal tools. | — | — | — |
| [**hembramnishant50-glitch/omarchy-lavender-theme**](https://github.com/hembramnishant50-glitch/omarchy-lavender-theme) | 30 | Supplies a lavender terminal palette and matching Herdr accent colors for Omarchy. | — | — | — |
| [**Codesmith28/gruvbox-herdr-app**](https://github.com/Codesmith28/gruvbox-herdr-app) | 6 | Adds 6 Gruvbox light and dark themes (hard, medium, soft), a Ctrl+Alt+G floating palette mod, and monochrome AI program icons. | Theme Pack + Controller Mod | 6 (gruvbox_v2.nvim) | JSON, mods/, keys.json |
| [**alvaroroco/herdr-omarchy-theme**](https://github.com/alvaroroco/herdr-omarchy-theme) | 2 | Generates omarchy.json offline from the active Omarchy 4+ palette on theme changes, recolors open windows, and adds a 242x28 px status pill. | Dynamic Generator Mod | 1 dynamic (Omarchy 4+) | mods/ + writes omarchy.json |
| [**dtellz/dtellz-dark**](https://github.com/dtellz/dtellz-dark) | 2 | Applies a near-black dark theme with white text, #131619 sidebar, and vivid ANSI colors, bundling a no-JS dtellz-for-herdr layout and SVG. | Static Theme + Layout | 1 (custom near-black) | themes + layouts (JSON/SVG) |
| [**pedroparra/herdr-monokai**](https://github.com/pedroparra/herdr-monokai) | 2 | Ships dark Monokai and Monokai Dimmed JSON themes plus a static layout that colors agent states yellow/pink/cyan with an orange focus ring. | Static Theme Pack + Layout | 2 (classic Monokai) | themes + layouts (JSON/SVG) |
| [**MattJColes/herdr-themes**](https://github.com/MattJColes/herdr-themes) | 2 | Installs 13 color themes across eight families (Gruvbox, VS Code, Monokai, Catppuccin, Tokyo Night, Dracula, Nord, and Solarized) for the Herdr desktop app. Supports dark and light system appearance pairs. | — | — | — |
| [**gino2013/baodr-theme-switcher**](https://github.com/gino2013/baodr-theme-switcher) | 1 | Switches the Herdr app’s colors and background image together from a theme picker. | — | — | — |
| [**ramialosmann/omarchy-herdr-theme**](https://github.com/ramialosmann/omarchy-herdr-theme) | 1 | Updates the Herdr desktop color scheme whenever you switch themes in Omarchy. | — | — | — |
| [**erandelax/herdr-doki-theme-ishtar-dark**](https://github.com/erandelax/herdr-doki-theme-ishtar-dark) | 1 | Brings the Ishtar Dark editor palette to Herdr’s desktop theme picker. | — | — | — |
| [**agentic-tool-labs/herdr-theme-studio**](https://github.com/agentic-tool-labs/herdr-theme-studio) | 1 | Bundles 18 themes and imports iTerm2/Ghostty/kitty/Alacritty palettes to edit 16 terminal colors, fonts, cards, glass, and wallpaper blur. | Theme Editor & Gallery Mod | 18 + terminal imports | mods/ + install.sh + JSON |

**[All 51 projects →](catalog/02-herdr-app-layouts.md#herdr-app-color-themes-and-theme-generators)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-color-themes-and-theme-generators)

### Herdr app file-icon themes for the Files panel

*7 projects. Herdr app mods that replace the Files panel with VS Code Material and Symbols file and folder icon themes.*

| Project | Stars | What it does | Icon Set | Icons & Folders | Light / Dark |
|---|--:|---|---|---|---|
| [**amster93/herdr-file-icons**](https://github.com/amster93/herdr-file-icons) | 3 | Swaps the Files panel for 1,184 Material icons and open-folder states, keeping pane tracking, git marks, live refresh, and read-only preview. | VS Code Material Icon Theme | 1,184; named & open folders | Dark + light theme variants |
| [**s16777216/herdr-pierre-tree-files**](https://github.com/s16777216/herdr-pierre-tree-files) | 2 | Bundles 3 mods replacing Files (plus optional editor and tabs) with a Pierre-style tree, Material icons, compact paths, and Ctrl/Cmd+F search. | VS Code Material Icon Theme | Files, ext., named folders | Adapts to light & dark |
| [**atleugim/herdr-symbols-icons**](https://github.com/atleugim/herdr-symbols-icons) | 2 | Replaces the Files panel with 317 full-color Symbols icons resolved by name, extension, or language ID, keeping pane tracking and git marks. | VS Code Symbols (M. Solorio) | 317 icons; named folders | No light-theme variants |
| [**jmoren2/herdr-files-icons**](https://github.com/jmoren2/herdr-files-icons) | 1 | Replaces the Herdr Files panel with VS Code Material file and open/closed folder icons in dark and light variants. | Material Icon Theme | Exact name, ext, open folders | Dark & Light |

**[All 7 projects →](catalog/02-herdr-app-layouts.md#herdr-app-file-icon-themes-for-the-files-panel)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=2&sub=herdr-app-file-icon-themes-for-the-files-panel)

---

## 3. Herdr app mods and panels

*2217 projects in 67 subcategories. Mods that add sidebars, panels, boards and tools to the Herdr desktop app.* Full list: [catalog/03-herdr-app-mods.md](catalog/03-herdr-app-mods.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=3).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,902 | Audits URL installs before writing and two-way syncs skills, agents, MCP configs, plugins, and hooks in a Herdr panel or full layout. |
| [**lusor-ai/lusor**](https://github.com/lusor-ai/lusor) | 3,082 | Docks a live phone screen beside your code so you can tap, swipe and type on connected devices. |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,476 | Searches, edits, and one-click installs skills.sh skills across 25 local and SSH agents from a Herdr toggle and side panel. |
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,219 | Dispatches parallel tasks from per-space coordinator chats in a web control UI with task cards, a Tasks pane, and blocking decision cards. |
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,127 | Maps PLAN.md tasks and Git worktrees on a read-only dot-grid canvas beside Herdr terminals with agent cards, recent files, and live statuses. |
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 365 | Bundles 15 mods and layout with Git graph, side-by-side diffs, file editor, terminal Cmd-click links, search, usage forecasts, and Spotify. |
| [**plannotator/plannotator-tui**](https://github.com/plannotator/plannotator-tui) | 349 | Sends annotated Markdown and diff reviews back to agents in Herdr Core. |
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 215 | Sorts agents across machines into Inbox, Working, and Settled shelves with shared status marks, Snooze, search, and cmd-p Go-to. |
| [**AlphaNoxLuna/herdr-deck**](https://github.com/AlphaNoxLuna/herdr-deck) | 194 | Places a machine sidebar, agent chats and a Git panel around the active terminal in three columns. |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 177 | Prioritizes questions, permission asks, tasks, and bugs via /inbox with recommended quick actions for Claude Code, Codex, and omp. |
| [**crmne/takt**](https://github.com/crmne/takt) | 164 | Tracks Takt builds and tests across machines and explains why queued jobs are waiting in a shared sidebar. |
| [**fatwang2/Pulse · herdr**](https://github.com/fatwang2/Pulse/tree/main/herdr) | 130 | Tracks Yahoo stocks and Binance crypto with intraday sparklines, open/high/low views, ticker add/remove controls, and refresh/pause hotkeys. |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 113 | Flags waiting Claude Code, Codex, and Herdr agents alongside tickets, PRs, CI, and deploys across an app layout, TUI plugin, and 5 mods. |
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 113 | Tracks local tokens, cached counts, streaks, and model rankings for Pi, Codex, Claude Code, OpenCode, and Antigravity across Herdr machines. |
| [**leo-kling/herdr-director**](https://github.com/leo-kling/herdr-director) | 89 | Gives a lead agent one tab to delegate tickets across worktrees, review changes and merge results. |
| [**jordyvanvorselen/herdr-architect**](https://github.com/jordyvanvorselen/herdr-architect) | 79 | Displays D2 diagrams from an agent’s Markdown plan alongside open decisions and review comments. |
| [**victorGPT/loomr**](https://github.com/victorGPT/loomr) | 77 | Displays a lead agent and its workers as a tree beside chat and an inbox for pending decisions. |
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 62 | Draws colored branch lanes, a HEAD ring, and a WIP row with revert/reset menus, remote/branch toggles, and Manygit multi-repo switching. |
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 56 | Groups spaces into colored, collapsible folders above unfiled spaces via drag-and-drop, path globs, or vm-* rules with Option+Up/Down. |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 55 | Captures blocked Claude Code and Codex questions into a cmd-shift-a panel with option clicks, Other answers, Open terminal, and a +N badge. |

### Herdr app developer workbench suites with Git, PR and file panels

*52 projects. Multi-mod Herdr workbench suites combining Git diffs, pull requests, file panels, worktrees, CI, and issue boards.*

| Project | Stars | What it does | Mods | Git & PR | Layout |
|---|--:|---|---|---|---|
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 365 | Bundles 15 mods and layout with Git graph, side-by-side diffs, file editor, terminal Cmd-click links, search, usage forecasts, and Spotify. | 15 modular mods | Git graph, refs, word diffs | Yes (herdr-powertools) |
| [**AlphaNoxLuna/herdr-deck**](https://github.com/AlphaNoxLuna/herdr-deck) | 194 | Places a machine sidebar, agent chats and a Git panel around the active terminal in three columns. | — | — | — |
| [**cybertron288/herdr-mods**](https://github.com/cybertron288/herdr-mods) | 24 | Adds 7 mods and 2 Claude plugins for a Git-status file tree tracking Claude file access, GitHub Actions, session bar, Slack, and YouTube Music. | 7 mods + 2 Claude plugins | Git tree status, diff chips | No (uses herdr-nightfall) |
| [**dougcunha/herdr-mods**](https://github.com/dougcunha/herdr-mods) | 23 | Bundles 19 mod, dock-app, and theme folders with Git client/dash, GitHub Actions, issues, kanban, and image viewer for Claude, AmpCode, Cursor. | 19 app folders | git-client, git-dash, clone | Yes (dock-app, themes) |
| [**kirinchen/herdr-essentials**](https://github.com/kirinchen/herdr-essentials) | 11 | Bundles the VS Code-style k-main layout (9 mods) and 5 standalone packs with persistent tabs, file panes, UI picking, and multi-agent chat. | 9 k-main + 5 standalone | Changes toggle in status bar | Yes (k-main) |
| [**jbped/herdr-mods**](https://github.com/jbped/herdr-mods) | 5 | Bundles twelve standalone mods for grouping spaces, reviewing whole-file diffs, managing worktrees and browsing issue boards. | — | — | — |
| [**kimmojae/herdr-mods**](https://github.com/kimmojae/herdr-mods) | 4 | Bundles side-by-side file diffs, light and dark themes, usage meters and a unified agent sidebar. | — | — | — |
| [**ClydeShen/awsome-herdr**](https://github.com/ClydeShen/awsome-herdr) | 2 | Combines a file tree, editor and Git diff viewer so you can review agent changes inside Herdr. | — | — | — |
| [**speardragon/herdr-ray**](https://github.com/speardragon/herdr-ray) | 2 | Collects the ray-theme Herdr app layout and eleven standalone mods including Ray Chat for hc agent messaging, Ray Usage for Claude, Codex, Antigravity, and Grok quotas, and Ray Mods for managing installed mods. Also bundles custom sidebar, Go To picker, pull-request, space-notes, VS Code-style files and changes, session-resume, and agent-revive mods. | — | — | — |
| [**ionivetech/herdr-sidekick**](https://github.com/ionivetech/herdr-sidekick) | 1 | Keeps Git and editing tools beside your terminals so you can review, correct and commit an agent’s changes. | — | — | — |
| [**chiyan171/herdr-workbench**](https://github.com/chiyan171/herdr-workbench) | 1 | Combines file previews, Git diffs and agent scheduling in a Herdr layout for macOS and Windows. | — | — | — |

**[All 52 projects →](catalog/03-herdr-app-mods.md#herdr-app-developer-workbench-suites-with-git-pr-and-file-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-developer-workbench-suites-with-git-pr-and-file-panels)

### Herdr app workbenches for pull requests and issue trackers

*40 projects. Development suites that bring pull requests, CI results and issue trackers into the workspace.*

| Project | Stars | What it does |
|---|--:|---|
| [**saefty/herdr-corgi**](https://github.com/saefty/herdr-corgi) | 13 | Installs Herdr mods and layout with GitHub/GitLab PR review, risk & blast-radius maps, Cmd+Shift+P Go-to, waiting-agent chat, and dictation. |
| [**allen-hsu/herdr-ranch**](https://github.com/allen-hsu/herdr-ranch) | 10 | Bundles 20 mods and focus layout on macOS with PR/Git-graph panels, nested worktrees, Kanban, Cmd+K bar, and Claude/Codex account switching. |
| [**s3rgiosan/argus**](https://github.com/s3rgiosan/argus) | 10 | Adds 10 mods and the Argus layout with GitHub/GitLab PR reviews/merges, issue-to-worktree panels, a tsk board, and multi-agent job templates. |
| [**VladTemp27/herdr-mods**](https://github.com/VladTemp27/herdr-mods) | 9 | Ships 7 mods adding GitHub issues, Projects, and PR diffs/merges, worktree creation with Claude prompts, live ports, hibernation, and usage. |
| [**PostHog/herdr**](https://github.com/PostHog/herdr) | 9 | Collects 14 PostHog pieces and layouts synced via install.sh for a PR sidebar, Trunk merge queue, review ranking, and inbox worktree launches. |
| [**enchang1017/herdr-mod**](https://github.com/enchang1017/herdr-mod) | 7 | Bundles ten Herdr app mods and a unified sidebar layout covering agent attention alerts, GitLab merge requests and diffs, session history, team templates, Jira, Kubernetes logs, Orbit environments, and IDE launching. |
| [**filippoliverani/sheep-it**](https://github.com/filippoliverani/sheep-it) | 3 | Links Jira, Linear and GitHub tickets to their worktrees and highlights pull requests awaiting your review. |
| [**andostronaut/herdr-mods**](https://github.com/andostronaut/herdr-mods) | 3 | Groups worktrees under their checkout in a collapsible sidebar with each branch and pull request. |
| [**Kai-Finds/OhMyHerdr**](https://github.com/Kai-Finds/OhMyHerdr) | 3 | Bundles the agents-first Crew layout and 25 Herdr app mods under one installer for Claude Code and Codex workflows. Adds attention-grouped agent lists, cost and quota tracking, a Git and CI dashboard, fuzzy file search, session recaps, and a theme gallery. |

**[All 40 projects →](catalog/03-herdr-app-mods.md#herdr-app-workbenches-for-pull-requests-and-issue-trackers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-workbenches-for-pull-requests-and-issue-trackers)

### Herdr app agent inbox, session, quota and workspace suites

*64 projects. Herdr mod suites bundle agent attention inboxes, session recovery, quota tracking, and workspace or sidebar layouts.*

| Project | Stars | What it does | Inbox & Attention | Quota & Usage | Session & Sidebar |
|---|--:|---|---|---|---|
| [**Danipulok/herdr-kai**](https://github.com/Danipulok/herdr-kai) | 27 | Organizes spaces into colored rule folders, sorts Claude Code agents by attention, and filters finish toasts via 3 mods and the my-t3 layout. | — | — | — |
| [**iviq/herdr-missing-parts**](https://github.com/iviq/herdr-missing-parts) | 4 | Groups agents by feature across repositories and adds panels for answering questions and annotating agent replies. | — | — | — |
| [**rnijhara/herdr-app-mods**](https://github.com/rnijhara/herdr-app-mods) | 2 | Combines an adaptive desktop layout with worker templates for herdr-core. | — | — | — |
| [**iml885203/herdr-mods**](https://github.com/iml885203/herdr-mods) | 2 | Adds 7 mods and an Orbit link for Kubernetes pods, Claude Code and Codex session search, cross-repo diffs, tab renames, and attention jumps. | attn-next (cmd-shift-j) | — | History, changes, tab-name |
| [**aglowinthefield/herdr.garden**](https://github.com/aglowinthefield/herdr.garden) | 1 | Combines spaces and agents in one sidebar tree and counts blocked agents on the Dock icon. | — | — | — |
| [**giovannizhu/herdr-works**](https://github.com/giovannizhu/herdr-works) | 1 | Organizes agents by machine, repository and branch in Arbor and adds tools for switching accounts and resuming sessions. | — | — | — |
| [**FrankXuL/herdr-loom**](https://github.com/FrankXuL/herdr-loom) | 1 | Pins projects beside a shared agent chat where you can delegate work with an @mention. | — | — | — |
| [**KONFeature/herdr-konf**](https://github.com/KONFeature/herdr-konf) | 1 | Keeps pinned spaces available after closing and lists Pi subagent runs under their parent agents. | — | — | — |
| [**zhuconv/herdr-config**](https://github.com/zhuconv/herdr-config) | 1 | Groups remote sessions by project across Macs, Linux servers and Slurm clusters. | — | — | — |
| [**scarrillo/herdr-mods**](https://github.com/scarrillo/herdr-mods) | 1 | Extends the main-icons layout via 4 packages with a Lucide/Simple/Material icon picker, scratch-shell and lazygit popups, and a Finder opener. | — | — | Icon sidebar, shell/lazygit |
| [**edaywalid/herdr-setup**](https://github.com/edaywalid/herdr-setup) | 0 | Groups project spaces by folder in a frosted sidebar and moves agents awaiting your input to the top. | — | — | — |
| [**ShaeMyName/herdr-mods**](https://github.com/ShaeMyName/herdr-mods) | 0 | Bookmarks project folders and restores snapshots of spaces with their tabs, splits and Claude Code conversations. | — | — | — |

**[All 64 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-inbox-session-quota-and-workspace-suites)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-agent-inbox-session-quota-and-workspace-suites)

### Herdr app workspace suites with usage and quota gauges

*30 projects. Suites that track provider limits, token spending or remaining context alongside workspace tools.*

| Project | Stars | What it does |
|---|--:|---|
| [**speardragon/herdr-app-config**](https://github.com/speardragon/herdr-app-config) | 10 | Combines machine tabs, worker conversations and usage gauges in the Ray layout. |
| [**jchen0824/herdr-mods**](https://github.com/jchen0824/herdr-mods) | 2 | Provides 7 standalone mods for an OpenLens Kubernetes panel, artifact inbox, 4-CLI session search and revival, and a 6-provider usage strip. |
| [**vtinev/herdr-setup**](https://github.com/vtinev/herdr-setup) | 1 | Groups agents and helpers by project in an amber workspace with shortcuts to plan limits and past chats. |
| [**PsyChaos/herdr-mods**](https://github.com/PsyChaos/herdr-mods) | 1 | Combines 4 mods and a team CLI to add an 8-tab Deck console for host stats, swarm tasks, PR/CI, usage limits, browser panes, and file attach. |
| [**JacobAtchley/herdr-addons**](https://github.com/JacobAtchley/herdr-addons) | 1 | Pairs 7 addons, 3 layouts, and Catppuccin themes with an orchestrator inbox, cc-usage tracking, kanban board, village map, and ADO/Datadog. |
| [**DarkoKuzmanovic/herdr-mods**](https://github.com/DarkoKuzmanovic/herdr-mods) | 1 | Collects Herdr app mods for agent session IDs and terminal addresses with copy-on-click, AI provider quota, CPU and memory stats, a markdown opener, session search and an enhanced Spaces list. |
| [**progamesigner/shepherd**](https://github.com/progamesigner/shepherd) | 0 | Shows blocked agents and remaining account quota for each machine in a shared Herdr sidebar. |
| [**ThayalanGR/herdr-kit**](https://github.com/ThayalanGR/herdr-kit) | 0 | Adds notes beside Herdr’s Files panel and tracks Claude and Codex plan limits on macOS. |

**[All 30 projects →](catalog/03-herdr-app-mods.md#herdr-app-workspace-suites-with-usage-and-quota-gauges)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-workspace-suites-with-usage-and-quota-gauges)

### Herdr app small standalone mod packs without layouts

*49 projects. Standalone Herdr app mod packs adding panels, previews, and utilities to existing layouts without platform bridges.*

| Project | Stars | What it does | Mods | UI Surfaces | Requirements |
|---|--:|---|---|---|---|
| [**linziyanleo/herdr-mods**](https://github.com/linziyanleo/herdr-mods) | 8 | Bundles three standalone mods (Files Plus, Preview Plus, Mods Plus) for multi-root workspaces, @ references, editing, and Mermaid/PDF previews. | Files Plus, Preview Plus +1 | — | — |
| [**pedrohb88/herdr-mods**](https://github.com/pedrohb88/herdr-mods) | 3 | Adds a notes panel, a terminal list and controls for resuming Claude Code sessions in Herdr. | — | — | — |
| [**vinaytiparadi/herdr-mods**](https://github.com/vinaytiparadi/herdr-mods) | 3 | Pairs two install.sh mods: session-diff for non-git baseline diffs and sessions to resume, fork, or delete Claude Code, Codex, and Kiro. | Diff, Sessions | Tab bar, side panel +2 | sh, python3>=3.9, git, CLIs |
| [**nakamotosai/herdr-agent-panels**](https://github.com/nakamotosai/herdr-agent-panels) | 2 | Runs four Win/macOS/Linux JS/gpui-kit mods (token-usage, convo-log, task-sched, panel-buttons) for omp metrics, terminal logs, and cron tasks. | token-usage, convo-log +2 | Docked stack, toggle bar +1 | omp store, agent/cron config |
| [**posquit0/herdr-mods**](https://github.com/posquit0/herdr-mods) | 2 | Provides two layout-preserving macOS mods: Floatterm (Alt+S zsh/JSON floating shells) and Analytics (Claude Code/Codex tokens and quotas). | Floatterm, Analytics | Floating overlay, dashboard | macOS, zsh, Node >=22.15 |
| [**corbanbrook/herdr-setup**](https://github.com/corbanbrook/herdr-setup) | 1 | Combines a pull request review queue with a daily spending indicator. | — | — | — |
| [**cunderw/herdr-mods**](https://github.com/cunderw/herdr-mods) | 1 | Collects two RECIPE.md mods, visible-files (open terminal-named files) and projects (jump to repo spaces), and links to external branch-review. | visible-files, projects | — | — |
| [**obrunogonzaga/herdr-mods**](https://github.com/obrunogonzaga/herdr-mods) | 1 | Packages github-panel, servers-panel, and ideas-panel (plus aifbr) for issue worktree agents, CI badges, CPU/Docker stats, and Markdown ideas. | github-panel +2 (+aifbr) | Popups, side panel, CI badge | gh CLI, Markdown file |
| [**latuannetnam/my-herdr-mods**](https://github.com/latuannetnam/my-herdr-mods) | 1 | Ships two gpui-kit mods (no layouts/): my-files for live Markdown browsing and agent-quota for zero-token Antigravity and OpenAI Codex quotas. | my-files, agent-quota | File browser, pills, popup | None (zero-token registry) |
| [**cifilaci/herdr-mods**](https://github.com/cifilaci/herdr-mods) | 1 | Collects two standalone Herdr app mods: agent-restore to automatically type resume commands for Claude Code and Codex after a restart, and claude-sessions to list and reopen local Claude Code conversations. | — | — | — |
| [**mulatta/hmods**](https://github.com/mulatta/hmods) | 1 | Sends annotated Mermaid diagram references to agents and tracks prompt cache expiration alongside Claude and Codex limits. | — | — | — |

**[All 49 projects →](catalog/03-herdr-app-mods.md#herdr-app-small-standalone-mod-packs-without-layouts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-small-standalone-mod-packs-without-layouts)

### Herdr app mod packs for tabs and panes

*24 projects. Small mod bundles that change tab controls, pane navigation or terminal headers.*

| Project | Stars | What it does |
|---|--:|---|
| [**g00rek/herdr-powrpack**](https://github.com/g00rek/herdr-powrpack) | 3 | Adds three Linux Python mods (Browsr, Spacr, Switchr) in a Powr panel for Chrome tabs, worktrees, and Claude Code or Codex account switching. |
| [**shyo21/herdr-custom**](https://github.com/shyo21/herdr-custom) | 1 | Packages session recovery, desktop notifications and tab controls for Mac and Windows. |
| [**victor-falcon/herdr-mods**](https://github.com/victor-falcon/herdr-mods) | 1 | Holds six mods (some needing RECIPE.md edits) for agent-wall panes, smart-split, reading-width, machine-icons, claude-usage, and agent-tasks. |
| [**kadaliao/herdr-mods**](https://github.com/kadaliao/herdr-mods) | 0 | Bundles automatic tab naming, a file explorer with Git markers and a system monitor for the tab bar. |
| [**MarkVDD/herdr-tools**](https://github.com/MarkVDD/herdr-tools) | 0 | Adds a handoff button for fresh OpenCode sessions and asks before closing tabs with active agents. |
| [**Vitalini/herdr-mods**](https://github.com/Vitalini/herdr-mods) | 0 | Moves running tabs between spaces and restores the last closed tab with keyboard shortcuts. |
| [**andidev30/herdr-glance-files**](https://github.com/andidev30/herdr-glance-files) | 0 | Pairs a file explorer with preview tabs and a pixel office showing Claude Code and its subagents. |

**[All 24 projects →](catalog/03-herdr-app-mods.md#herdr-app-mod-packs-for-tabs-and-panes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-mod-packs-for-tabs-and-panes)

### Herdr app Windows, WSL, remote and TUI-bridged mod suites

*37 projects. Mod suites adapt the Herdr app for Windows, remote machines, TUI bridges, and non-English setups.*

| Project | Stars | What it does | Target & Locale | Mods & Layout | Bridge / Transport |
|---|--:|---|---|---|---|
| [**n1mb3/herdr-mods**](https://github.com/n1mb3/herdr-mods) | 3 | Adds nine Portuguese mods and a herdr-conversas TUI plugin for Claude Code resume, four-way splits, themes, and cmd + dir file listing. | Win, Mac, remote (PT) | 9 mods, 1 TUI; JSON layout | TUI plugin; cmd + dir (Win) |
| [**bheadwei/herdr-config**](https://github.com/bheadwei/herdr-config) | 2 | Displays agents from different machines side by side and raises Windows completion alerts. | — | — | — |
| [**adembilge/herdr-adam**](https://github.com/adembilge/herdr-adam) | 2 | Assembles 22 Windows PowerShell mods and 6 themes into ADAM layout with Claude Code and Cursor bars, Git, Ports, Notes, Spotify, and Lichess. | Win, macOS Ports (EN) | 22 mods; ADAM + 6 themes | Windows PowerShell (local) |
| [**Dot-Fun/herdr-mods**](https://github.com/Dot-Fun/herdr-mods) | 1 | Connects desktop to Herdr TUI agents via tui-bridge and ships five mods for tab-drag, ctrl-b keys, machine toggles, and macOS reboot revival. | Cross-plat, macOS (EN) | 5 mods; main-dnd layout | TUI bridge (machine list) |
| [**Dmitiry1921/herdr-mods**](https://github.com/Dmitiry1921/herdr-mods) | 1 | Manages Mac and remote Claude Code and Codex sessions in a Russian ygg layout with seven mods, herdr-chat-host, PR/limits, and voice dictation. | macOS + remotes (RU) | 7 mods; ygg layout + themes | herdr-chat-host + LiteLLM |
| [**dfx1822375/herdr-anywhere**](https://github.com/dfx1822375/herdr-anywhere) | 0 | Connects Windows and WSL workspaces to T3 so you can continue Codex sessions on your phone. | — | — | — |
| [**tino926/herdr-anygrid**](https://github.com/tino926/herdr-anygrid) | 0 | Combines panes from different machines and spaces in a single tab with nested splits. | — | — | — |
| [**usehomemade/herdr-mods**](https://github.com/usehomemade/herdr-mods) | 0 | Opens SSH tabs for Homemade sandboxes and lets you hide saved machines without stopping their agents. | — | — | — |
| [**thesaifpasha/refined-herdr**](https://github.com/thesaifpasha/refined-herdr) | 0 | Adds draggable tabs, grouped spaces and an integrated editor to the Windows Herdr app. | — | — | — |

**[All 37 projects →](catalog/03-herdr-app-mods.md#herdr-app-windows-wsl-remote-and-tui-bridged-mod-suites)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-windows-wsl-remote-and-tui-bridged-mod-suites)

### Herdr app status-column boards such as Needs you, Working and Done

*28 projects. Herdr layouts and mods grouping agent cards in status columns like Needs you, Working, and Done, often across machines.*

| Project | Stars | What it does | Board Columns | Multi-Machine | Reply / Jump |
|---|--:|---|---|---|---|
| [**PickleHik3/herdr-nightglass**](https://github.com/PickleHik3/herdr-nightglass) | 50 | Adds a dark-glass Tokyo Night board quoting waiting questions with machine colors/glyphs, usage rings, and a Termux X11 phone inbox layout. | Needs you, Work, Done, Idle | Yes (color & glyph markers) | Phone: 1-tap reply / term |
| [**zztalker/herdr-agent-deck**](https://github.com/zztalker/herdr-agent-deck) | 8 | Adds Overview (Cmd+Shift+O) and Harness (Cmd+Shift+H) boards for Claude Code with role/task chips, terminal output, and CPU/memory/disk stats. | Agent lanes; custom Harness | Yes (across machines) | Answer on Harness; resume |
| [**martinkozle/herdr-corral**](https://github.com/martinkozle/herdr-corral) | 6 | Groups Claude Code and Codex agents in task cards with git worktrees, Claude cache timers, PR/Jira links, and a standalone board mod. | Custom + Inbox & Archive | Yes (another machine) | — (launch/resume & links) |
| [**Estebang17-a/herdr-medieval-board**](https://github.com/Estebang17-a/herdr-medieval-board) | 1 | Sorts agents into three status columns on a medieval board beside the selected terminal. | — | — | — |
| [**gyula-s/kanbarn**](https://github.com/gyula-s/kanbarn) | 1 | Turns terminal tabs into session cards with pending questions and branch details in lanes you name. | — | — | — |
| [**TJbarros/herdboard**](https://github.com/TJbarros/herdboard) | 1 | Places Claude Code and Cursor CLI cards above live terminals with inline Yes/No/More… prompt buttons and a Status unavailable fallback lane. | Needs you..Idle (+Unavail.) | — | Yes/No/More… card buttons |
| [**JohnWom/herdr-kanban**](https://github.com/JohnWom/herdr-kanban) | 1 | Sorts Claude Code and non-agent tabs into reorderable columns with Waiting state for active subagents/shells, machine/space lanes, and search. | Needs..Waiting..Idle +Term | Yes (lanes & filter) | Click to open tab & tree |
| [**lukevers/herdr-veroboard**](https://github.com/lukevers/herdr-veroboard) | 1 | Connects Claude Code hooks and Codex to a patch-cable board with sub-agent rows, context bars, block reasons, and a queued ? approval dialog. | Blocked, Wait, Work, Done | — | Top-bar ? dialog |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-status-column-boards-such-as-needs-you-working-and-done)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-status-column-boards-such-as-needs-you-working-and-done)

### Herdr app multi-agent orchestration and supervisor panels

*67 projects. Layouts and supervisor panels for dispatching, queuing, comparing, and monitoring multi-agent runs in Herdr.*

| Project | Stars | What it does | Agents | Worktrees | Human Controls |
|---|--:|---|---|---|---|
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,219 | Dispatches parallel tasks from per-space coordinator chats in a web control UI with task cards, a Tasks pane, and blocking decision cards. | herdr-core | Auto worktree per task | Decision cards, merge review |
| [**simoncrypta/bercail**](https://github.com/simoncrypta/bercail) | 23 | Routes coding jobs from non-coding orchestrator Shep to desk agents, pausing at staged changes with Desks, Decisions, and Routines panels. | Pi (Claude Opus, GPT judge) | 1 worktree & space per desk | Decisions, tuicr, LGTM gate |
| [**meengi07/herdr-bots**](https://github.com/meengi07/herdr-bots) | 11 | Runs persistent bots in floating chat windows and @mention multi-bot rooms with scheduled runs, SOUL.md personas, and MEMORY.md reflections. | Claude Code, Codex, Herdr | — | Chat, room host, permissions |
| [**CiprianSpiridon/herdr-mission-control**](https://github.com/CiprianSpiridon/herdr-mission-control) | 10 | Aggregates Jira, GitHub, and GitLab issues, PRs/MRs, and sessions into one queue with one-click agent launches and PR/MR review/fix triggers. | Claude Code, Codex, Grok | Auto issue (<repo>-<KEY>) | Click launch, resume, swap |
| [**Lakris2407/herdr-mods**](https://github.com/Lakris2407/herdr-mods) | 9 | Queues per-space prompt notes, screenshots, and file drops for free agents, plus an Agents sidebar, runners, quota, and PR delivery stats. | Claude Code, Codex, Herdr | — | Manual Send, undo, binding |
| [**dmazlum/herdr-arena**](https://github.com/dmazlum/herdr-arena) | 6 | Runs one or A/B prompts across up to five parallel lanes with overview diff cards to pick the best run or combine results via judge fusion. | Claude Code, Herdr CLIs | Per-lane, setup cmd, refs | Keep best, fuse, live diff |
| [**bunyonline/LangHerdr**](https://github.com/bunyonline/LangHerdr) | 4 | Runs LangGraph agent workflows from a visual panel inside Herdr. | — | — | — |
| [**adamentwistle/herdr-territory**](https://github.com/adamentwistle/herdr-territory) | 4 | Maps Claude Code transcripts to a live file block map above terminals, flashing collision warnings when two agents touch the same written file. | Claude Code | — | — |
| [**Ramanan-Bala/herdr-ranch**](https://github.com/Ramanan-Bala/herdr-ranch) | 3 | Adds the Ranch layout, ten Herdr app mods, and the ranch-tasks bridge to organize multi-agent sessions across local and remote machines by space and git checkout. Displays live task plans, attention queues, git diffs, pull-request checks, subscription limits, and per-space CPU and memory stats. | — | — | — |
| [**swarmcns/herdr-swarmcns**](https://github.com/swarmcns/herdr-swarmcns) | 3 | Adds a native Herdr app cockpit mod, desktop layout, terminal link handler, and herdr-core bridge for coordinating multi-agent Git worktrees and task boards. Displays live Epics, worktree Races, Board feeds, and Fleet status standalone, with OSC 7501/7577 status and resume hooks plus hc worker templates. | — | — | — |
| [**ucouerbe/polyphem**](https://github.com/ucouerbe/polyphem) | 3 | Turns the Herdr app into a product-manager cockpit for Claude Code with a repo and worktree sidebar, conversation summary cards, side-by-side diffs, pull-request controls, and scheduled routines. Bundles the pm layout, a warm theme, and ten companion mods. | — | — | — |
| [**bollekski/oxolotl**](https://github.com/bollekski/oxolotl) | 2 | Runs Claude Code and Codex through build, test and review steps for each story in a Herdr tab. | — | — | — |

**[All 67 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-agent-orchestration-and-supervisor-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-multi-agent-orchestration-and-supervisor-panels)

### Herdr app agent teams and role assignment panels

*46 projects. Panels for assigning agents to teams, defining roles and following lead and worker relationships.*

| Project | Stars | What it does |
|---|--:|---|
| [**leo-kling/herdr-director**](https://github.com/leo-kling/herdr-director) | 89 | Gives a lead agent one tab to delegate tickets across worktrees, review changes and merge results. |
| [**victorGPT/loomr**](https://github.com/victorGPT/loomr) | 77 | Displays a lead agent and its workers as a tree beside chat and an inbox for pending decisions. |
| [**catundercar/dudu**](https://github.com/catundercar/dudu) | 18 | Pairs a manager agent and persistent ledger with Threads, Library, Memory, and Board panels to verify worker changes and surface blockers. |
| [**adamentwistle/orchi-build**](https://github.com/adamentwistle/orchi-build) | 10 | Plans Legwork, GitHub, Linear, or Markdown tickets and supervises Claude Code workers via Orchi and Herd panels with optional Haiku review. |
| [**jonathan-fielding/herdr-project-coordinator**](https://github.com/jonathan-fielding/herdr-project-coordinator) | 9 | Assigns a non-coding coordinator per worktree in a Projects sidebar to split features into worker branches, track 7 statuses, and auto-merge. |
| [**egagofur/herdr-pzn-template**](https://github.com/egagofur/herdr-pzn-template) | 5 | Pairs a coordinator with worker agents, a shared inbox and Kanban board. |
| [**automagik-si/automagik**](https://github.com/automagik-si/automagik) | 5 | Adds the Automagik layout and nine-mod pack to the Herdr app for running multi-agent bot teams and workers across Claude Code, Codex, Antigravity, Kimi, and Oh My Pi. Pairs with the Automagik desktop app to switch between DeepSeek Harness chat bots and Herdr coding spaces. |
| [**dsmailes/stampede**](https://github.com/dsmailes/stampede) | 3 | Lets a lead agent coordinate parallel workers from different coding tools through a Herdr panel. |
| [**apache261/herdr-coderwriter**](https://github.com/apache261/herdr-coderwriter) | 2 | Runs coding agents in a Herdr app layout as a writer/reviewer pair or a multi-role team (PM, coder, tester, and reviewer) in isolated Git worktrees. Includes test gates, Ponytail quality and Cloudflare security checks, git integrity guards, and review and usage panels. |
| [**dunhlee/Agents_Workflow**](https://github.com/dunhlee/Agents_Workflow) | 1 | Sets up a lead agent and implementers from installed coding tools and generates instructions for each role. |

**[All 46 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-teams-and-role-assignment-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-agent-teams-and-role-assignment-panels)

### Herdr app panels for external agent supervisors

*31 projects. Sidebars, task boards, and dashboards connecting the Herdr app to standalone external agent supervisors.*

| Project | Stars | What it does | Supervisor | Sync & Updates | Panel Actions |
|---|--:|---|---|---|---|
| [**crmne/takt**](https://github.com/crmne/takt) | 164 | Tracks Takt builds and tests across machines and explains why queued jobs are waiting in a shared sidebar. | — | — | — |
| [**itsOmidKarami/kraft**](https://github.com/itsOmidKarami/kraft) | 18 | Lists Kraft tasks that need a decision first and explains why each task stopped. | — | — | — |
| [**ainova-systems/operator-autopilot**](https://github.com/ainova-systems/operator-autopilot) | 5 | Shows running Operator jobs and unanswered questions across connected machines in a project panel beside your terminals. | — | — | — |
| [**w4rc0n/herdrig**](https://github.com/w4rc0n/herdrig) | 4 | Embeds an OpenRig sidebar, rig graph, and Scopes in Herdr with pulsing seat status and tabs to answer requests, message seats, or edit specs. | OpenRig | Live topology & seat pulse | Answer/message/attach seats |
| [**FlitCatz/herdr-firstmate**](https://github.com/FlitCatz/herdr-firstmate) | 2 | Adds a Firstmate Kanban board, Focus mode, Chains inspector, and read-only Files/Changes viewers in Herdr to draft answers and open workers. | Firstmate | Scripts, hc CLI, files | Drafts, worker, RO Files |
| [**kovarit/caliper-herdr-ui**](https://github.com/kovarit/caliper-herdr-ui) | 1 | Displays Caliper pipelines and the results of automated checks alongside tiled agent terminals in English or Chinese. | — | — | — |
| [**littleq0903/herdr-omp-panel**](https://github.com/littleq0903/herdr-omp-panel) | 1 | Shows running tools and task progress in a Herdr side panel with links to OMP subagents. | — | — | — |
| [**os-factory/herdr-har-ui**](https://github.com/os-factory/herdr-har-ui) | 1 | Shows HAR agent slots, verification progress and OpenTelemetry costs beside your terminals. | — | — | — |

**[All 31 projects →](catalog/03-herdr-app-mods.md#herdr-app-panels-for-external-agent-supervisors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-panels-for-external-agent-supervisors)

### Herdr app Spaces sidebars with worktrees, branches and agent status

*56 projects. Herdr Spaces sidebar layouts and mods that organize repos and worktrees with branch, agent, PR, and CI status.*

| Project | Stars | What it does | Tree & Grouping | Git & PR/CI | Agent Status |
|---|--:|---|---|---|---|
| [**AkaraChen/2code**](https://github.com/AkaraChen/2code) | 48 | Nests worktrees under projects in the 2code light/dark layout with setup/teardown scripts, +/× buttons, file editor, and diff range comments. | Project -> worktrees | Top bar branch/PR; git tree | — |
| [**VladTemp27/herdr-orca**](https://github.com/VladTemp27/herdr-orca) | 26 | Displays projects, worktrees, agents, and sub-agents in the orca layout with sleep/wake resume, hover cards, issue/PR badges, and usage limits. | Proj->wt->agent->sub-agent | Branch, issue & PR badges | Sub-agents; sleep/wake |
| [**felixsjoberg/herdr-mods**](https://github.com/felixsjoberg/herdr-mods) | 3 | Adds the Vantage dark card layout and repo-spaces/agent-prs mods, collapsing repo spaces with Claude/Antigravity titles and GraphQL PR/CI dots. | Repo -> collapsed spaces | Repo branch; PR & CI dots | Claude/Antigravity titles |
| [**maxjkfc/herdr-max**](https://github.com/maxjkfc/herdr-max) | 2 | Merges Spaces and worktrees with agent pills, needs-you alerts, GitHub Issue links, Ctrl+A prefix, multi-account quota meters, and Git Graph. | Space->worktrees->agent rows | Branch chips, Issue, PRs/CI | 4 states + red 'needs you' |
| [**himanhsugusain/herdr-github-spaces**](https://github.com/himanhsugusain/herdr-github-spaces) | 2 | Splits the sidebar into colored space bars with attention counts above agent PR/CI/review rows and a bottom branch and watcher-health bar. | Colored space bars + agents | Bar branch; PR #, CI, review | Attention, activity, totals |
| [**Licoy/herdr-mttnb**](https://github.com/Licoy/herdr-mttnb) | 2 | Organizes spaces in folding groups with 5×5 identicons, dirty/push/pull branch counts, right-click Pull/Push, and agents/changes panels. | Folding groups + identicons | Branch, ●n dirty, ↑n/↓n | Agent list; working count |
| [**A-BigTree/herdr-modes**](https://github.com/A-BigTree/herdr-modes) | 1 | Replaces the sidebar with a Multi-Repo requirement/repo/agent tree, local-only Powerlevel10k git counts, and a priority-sorted Agents view. | — | — | — |
| [**carlosray/herdr-task-spaces-refined**](https://github.com/carlosray/herdr-task-spaces-refined) | 1 | Arranges the sidebar by host, repo, task, and worktree with manager links, GitHub/GitLab Requests (gh/glab), changes, and session recovery. | Host->repo->task->worktree | GitHub PR & GitLab MR tab | Native sessions & managers |
| [**curfew-herdr/curfew**](https://github.com/curfew-herdr/curfew) | 1 | Runs Claude Code tasks in per-task worktrees via project + buttons, sorting waiting agents first beside a right PR, CI, changes, and files pane. | Per-task worktrees + agents | Right pane PRs & CI checks | Waiting 1st; work/wait/done |
| [**ytxing/herdr-custom**](https://github.com/ytxing/herdr-custom) | 1 | Adds the Good Agent Info Herdr app layout and nine mods built around a sidebar with Spaces, Tabs, and Status views that nest Git worktrees, show subagent trees and pull-request badges, and group dormant sessions. Includes a scrolling tab bar, agent-aware pane headers, Files and Changes panels, and macOS notification banners with custom sound pools. | — | — | — |
| [**FadhelHaidar/herdr-ade**](https://github.com/FadhelHaidar/herdr-ade) | 1 | Combines Orca navigation with project search, a Git graph and an editor for local and remote files. | — | — | — |

**[All 56 projects →](catalog/03-herdr-app-mods.md#herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)

### Herdr app one-list sidebars merging Spaces, tabs and agents

*47 projects. Layouts and mods that combine separate Spaces, Agents, and tab lists into one unified Herdr app sidebar.*

| Project | Stars | What it does | Tree Hierarchy | Attention Badges | Layout vs Mod |
|---|--:|---|---|---|---|
| [**shellscape/herdr-whitby**](https://github.com/shellscape/herdr-whitby) | 28 | Nests Claude Code, Codex, hc run sub-agents, and terminals per space in a light sidebar with folding, live counts, and a blue attention bell. | Space > Agents/Terms > Sub | Status dots, bell, counts | Layout + 1 mod + 2 themes |
| [**treemiddle/herdr-spaces-tree**](https://github.com/treemiddle/herdr-spaces-tree) | 6 | Expands spaces into terminals and agents, nesting subagents and worktrees under the agent that created them. | — | — | — |
| [**lealdacunha/herdr-compact**](https://github.com/lealdacunha/herdr-compact) | 6 | Stacks spaces, current tabs (Cmd+1-9), and agents (Ctrl+1-9) in a 268px translucent sidebar, stripping title bar, tab bar, and pane headers. | Spaces, current tabs, Agents | 2-line rows: time & status | Layout + compact-* mods |
| [**pavlo-petrychenko/herdr-config**](https://github.com/pavlo-petrychenko/herdr-config) | 4 | Installs selectable mods via npx herdr-kit: flat space-agent list, waiting queue, Claude Code usage bar, PRs view, and cmd-shift-n worktrees. | Spaces > agents + queue | Wait queue, Claude hooks | Layout + selectable mods |
| [**korolr/herdr-nerd-tree**](https://github.com/korolr/herdr-nerd-tree) | 4 | Builds a NERDTree-style tree of spaces, tabs, and terminals with Vim keys (j/k/h/l/g/G, cmd-shift-e), agents below, and no transcript polling. | Space > Tabs > Terms; Agents | Right-aligned status slot | Layout + mods (herdr-layout) |
| [**alexfazio/session-sidebar**](https://github.com/alexfazio/session-sidebar) | 2 | Collects shells and agents across projects and remote machines in one sidebar. | — | — | — |
| [**adamentwistle/herdr-space-agents**](https://github.com/adamentwistle/herdr-space-agents) | 2 | Merges Spaces and Agents into one sidebar block, pinning waiting agents oldest-first above foldable spaces (Needs you, Done, Working, Idle). | Wait pin + Space > Status | Pinned wait list + 4 states | Mod-only (herdr-mod) |
| [**horobryh22/herdr-mods**](https://github.com/horobryh22/herdr-mods) | 1 | Combines machines, repositories and worktrees into one sidebar tree with subagents nested under their parent agents. | — | — | — |
| [**webtom-ux/herdr-shepherd-layout**](https://github.com/webtom-ux/herdr-shepherd-layout) | 1 | Merges all spaces into a borderless list with starred rows, 8-line previews, Claude Code context/cache/cost metrics, and a pixel-art shepherd. | Space > term/agent (+N sub) | Top state counts & row | Layout + mod (shepherd) |
| [**rdurica/herdr-agents-first**](https://github.com/rdurica/herdr-agents-first) | 1 | Drops Spaces to stack Needs you, Working, Done, and Idle agents above plain terminals, with pins, sub-agents, and ctrl-shift-a launch dialog. | Agents (state) > Terminals | Needs-you top, pins, settle | Layout + 3 mods (herdr-mod) |

**[All 47 projects →](catalog/03-herdr-app-mods.md#herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)

### Herdr app sidebars grouped by machine and host

*18 projects. Herdr app layouts and sidebar mods grouping spaces and agents under the local, SSH, or WSL host they run on.*

| Project | Stars | What it does | Host Grouping | Host Indicators | Multi-Host Actions |
|---|--:|---|---|---|---|
| [**emoss08/herdr-wsl**](https://github.com/emoss08/herdr-wsl) | 8 | Connects a main-wsl layout and 2 mods to WSL 2 over OpenSSH ed25519 with herdr-core, routing '+' and Ctrl+Shift+N to WSL spaces. | Windows + WSL 2 via SSH | WSL status & hc reconnect | WSL space, redirect_local |
| [**jwu/herdr-sidebar-mods**](https://github.com/jwu/herdr-sidebar-mods) | 6 | Groups spaces by machine and moves parent agents up the priority list when a child needs your reply. | Local & remote header bands | CPU/mem, ports, Dock | Drag headers, copy ports |
| [**VedangP57/herdr-tui-layout**](https://github.com/VedangP57/herdr-tui-layout) | 3 | Adds a layout, mods, and theme grouping Local/SSH spaces and Claude Code into foldable worktree blocks with a 40px rail and ctrl-b keys. | Local + SSH folded blocks | Health state, urgent agent | Fold, drag spaces, ctrl-b |
| [**jenthous/herdr-machine-rail**](https://github.com/jenthous/herdr-machine-rail) | 3 | Adds a layout and mods grouping herdr-core sessions into a Slack-style computer rail with filter chips and a Cmd+Shift+S Sessions window. | Computer rail + hc sessions | Agent dots, offline, CPU/mem | Switch hosts, connect/rm hc |
| [**azaeldrm/harns**](https://github.com/azaeldrm/harns) | 3 | Groups hosts by OS in a harns layout and mods with CPU/RAM/per-GPU rings, Home launcher, Past Sessions, and Claude Code, Codex, Pi, OpenCode. | Win/macOS/Linux machines | CPU/RAM/GPU rings & disks | Launch, jump, reopen hosts |
| [**HugoFMiranda/herdr-falconherd**](https://github.com/HugoFMiranda/herdr-falconherd) | 2 | Provides the Falconherd Herdr app layout and seven individually installable mods for machine- and folder-grouped spaces, needs-you-first agent queues, account-colored tabs and headers, files, diffs, and a usage status bar. | — | — | — |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-sidebars-grouped-by-machine-and-host)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-sidebars-grouped-by-machine-and-host)

### Herdr app automatic tab and space namers

*20 projects. Mods that automatically name Herdr app tabs, spaces, and panes from terminal titles, programs, or Claude sessions.*

| Project | Stars | What it does | Targets | Naming Source | Update Trigger |
|---|--:|---|---|---|---|
| [**SaifHarding/herdr-space-names**](https://github.com/SaifHarding/herdr-space-names) | 2 | Renames Herdr spaces from active or first-tab agent terminal titles after 12s stability, skipping generic titles with a pause switch. | Spaces | Agent terminal title | 12s title stability |
| [**longwave/herdr-auto-tabs**](https://github.com/longwave/herdr-auto-tabs) | 2 | Replaces Herdr's tab bar to name Claude Code tabs by conversation and terminal tabs by program or folder, widening truncation to 280px. | Tabs | Claude / program / folder | — |
| [**jenthous/herdr-app-auto-tab-titles**](https://github.com/jenthous/herdr-app-auto-tab-titles) | 1 | Draws live terminal titles on unnamed tabs for Claude Code, Codex, pi, and other agents without mutating names, capping at 48 chars or 240px. | Tabs (display label only) | Terminal / program / folder | Live (tab bar draw) |
| [**lesliebiubiubiu/herdr-autoname**](https://github.com/lesliebiubiubiu/herdr-autoname) | 0 | Renames agent tabs after their current tasks and shows terminal IDs in the sidebar. | — | — | — |
| [**taufique74/herdr-auto-name**](https://github.com/taufique74/herdr-auto-name) | 0 | Names untitled panes and single-pane tabs from up to four words of the conversation title. | — | — | — |
| [**mdiloreto/herdr-agent-names**](https://github.com/mdiloreto/herdr-agent-names) | 0 | Names tabs and pane headers automatically across local and remote machines. | — | — | — |
| [**KennethDale/herdr-tab-namer**](https://github.com/KennethDale/herdr-tab-namer) | 0 | Names tabs after the active agent or most recent shell command. | — | — | — |

**[All 20 projects →](catalog/03-herdr-app-mods.md#herdr-app-automatic-tab-and-space-namers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-automatic-tab-and-space-namers)

### Herdr app space folders, groups and tab groups

*51 projects. Mods and layouts that organize Herdr spaces into foldable folders, workspaces, project groups, and tab trees.*

| Project | Stars | What it does | Grouping Model | Drag & Auto-Rules | Collapse & Persist |
|---|--:|---|---|---|---|
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 56 | Groups spaces into colored, collapsible folders above unfiled spaces via drag-and-drop, path globs, or vm-* rules with Option+Up/Down. | Colored folders + unfiled | Drag + path/VM rules | Foldable; ~/.config JSON |
| [**madtocc/herdr-workspaces**](https://github.com/madtocc/herdr-workspaces) | 22 | Scopes the sidebar with a workspace switcher that matches spaces by folder path and passes AGENTS.md and BRIEF.md to new agents. | Workspace switcher | Auto-joins by folder path | — |
| [**choam2426/herdr-paddock**](https://github.com/choam2426/herdr-paddock) | 6 | Organizes each machine's spaces under git repos, worktrees, or custom projects with a nested agent tree, status lights, and elapsed time. | Project groups + agent tree | Drag + git repo auto-match | Foldable; stay when empty |
| [**cmg8431/herdr-crest**](https://github.com/cmg8431/herdr-crest) | 4 | Renders a Spaces sidebar with owner or colored folders, project favicons, host avatars, tile artwork, busy-agent marks, and git state. | Owner/custom folders | Drag + auto owner group | Foldable; closed summary |
| [**AlexJoom/herdr-space-lists**](https://github.com/AlexJoom/herdr-space-lists) | 3 | Replaces the Spaces sidebar with foldable named lists, top pinned spaces, and Open in file manager for Nautilus, Finder, or Explorer. | Named lists + top pinned | Drag to list/Pinned; manual | Foldable lists; saved keys |
| [**pixeline/herdr-projects-mod**](https://github.com/pixeline/herdr-projects-mod) | 2 | Groups spaces across machines via projects.json, adding branch and agent status, shell/URL/dev-server buttons, and ctrl-shift-j jump. | Cross-machine projects | projects.json match rules | Persists in projects.json |
| [**suppa-duppa-labs/herdr-space-groups**](https://github.com/suppa-duppa-labs/herdr-space-groups) | 2 | Adds manual, foldable, nestable per-machine groups with drag-and-drop for spaces and headers, persisted across restarts. | Nested per-machine groups | Drag spaces/groups; manual | Foldable; survives restarts |
| [**masahosono/herdr-chrome-tab-groups**](https://github.com/masahosono/herdr-chrome-tab-groups) | 2 | Arranges spaces into colored Chrome-style tab groups with a nested tab tree, split-pane pills, drag/right-click assignment, and Cmd+Shift+L. | Colored groups + tab tree | Drag or right-click menu | Foldable; ~/.config JSON |
| [**apoStyLEE/herdr-space-profiles**](https://github.com/apoStyLEE/herdr-space-profiles) | 2 | Separates spaces and agents into switchable profiles while keeping hidden sessions running and signaling when they need attention. | — | — | — |
| [**oocr/Hmux**](https://github.com/oocr/Hmux) | 1 | Stacks agents, session groups, and an SSH/branch footer in a 232px glass sidebar with pane tab drag swap/split and light/dark crossfade. | Agents + session rows | Manual groups; drag panes | Agents section folds |
| [**chrisggraham/herdr-folders**](https://github.com/chrisggraham/herdr-folders) | 1 | Adds nested folders to the Herdr app Spaces sidebar that hold spaces, remote machines and other folders to any depth, each with an icon and color. | — | — | — |

**[All 51 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-folders-groups-and-tab-groups)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-space-folders-groups-and-tab-groups)

### Herdr app space icons, avatars and sidebar branding

*25 projects. Mods that replace Herdr letter space tiles with pixel art, favicons, Git avatars, custom images, emoji, or icon packs.*

| Project | Stars | What it does | Visual Type | Auto-Detection | Picker & Upload |
|---|--:|---|---|---|---|
| [**rgonek/Kolczyk**](https://github.com/rgonek/Kolczyk) | 4 | Adds collapsible folders, compact rail, and a GPUI picker with Lucide/Feather/Hugeicons, favicons, emoji, initials, images, and 18 swatches. | Favicons, icon libs, emoji | Local project favicon | Emoji, initials, custom img |
| [**pilmokim/herdr-pixel-spaces**](https://github.com/pilmokim/herdr-pixel-spaces) | 3 | Replaces letter tiles via 3 mods with 15 8x8 pixel sprites, 9x9 Claude Code and Codex SVG icons, and a 46px header bell for waiting agents. | 15 8x8 sprites + 9x9 icons | — | Cycle 15, cmd-p; no upload |
| [**sockiplastsmurfen/herdr-space-icons**](https://github.com/sockiplastsmurfen/herdr-space-icons) | 3 | Scans git, web roots, and themes every 10 min for local or remote hc favicons, app icons, and logos with 18px tiles and letter fallback. | Favicons, app icons, logos | Git, web roots & themes | Right-click + file + color |
| [**jmcarry/pixel-sessions**](https://github.com/jmcarry/pixel-sessions) | 2 | Styles spaces with 15 pixel sprites and 39 Clawd mascots, adding short terminal IDs, Files and Preview panes, session history, and Tailscale. | 15 sprites + 39 mascots | — | Cycle 15 + picker; no img |
| [**juliorr/herdr-space-avatars**](https://github.com/juliorr/herdr-space-avatars) | 1 | Adds a right-click Set icon menu to paste or drop PNG/JPG/GIF/WebP/SVG avatars, keeping the 31px header and space-icons/<repo> fallback. | Custom images + fallback | space-icons/<repo>.<ext> | Right-click paste/drop img |
| [**balcsida/herdr-profile-pictures**](https://github.com/balcsida/herdr-profile-pictures) | 1 | Fetches repo or owner avatars from GitHub, GHE, GitLab, Forgejo, and Gitea via git origin, caching locally and supporting gh or ~/.netrc auth. | Git host owner/repo avatars | Git origin via git & ssh -G | No (remote avatars only) |
| [**F0xhopper/signa**](https://github.com/F0xhopper/signa) | 0 | Finds project logos for sidebar spaces and substitutes two initials when a project has no logo. | — | — | — |
| [**taufique74/herdr-workspace-characters**](https://github.com/taufique74/herdr-workspace-characters) | 0 | Replaces sidebar dots with bouncing characters that stay with their spaces through renames and reordering. | — | — | — |

**[All 25 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-icons-avatars-and-sidebar-branding)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-space-icons-avatars-and-sidebar-branding)

### Herdr app pane headers, terminal IDs and agent labels

*27 projects. Mods that display terminal IDs, session titles, agent status and info cards in Herdr pane headers, tabs and rows.*

| Project | Stars | What it does | Metadata Shown | Placement | Quick Actions |
|---|--:|---|---|---|---|
| [**dendenlarin/herdr-terminal-ids**](https://github.com/dendenlarin/herdr-terminal-ids) | 9 | Adds clickable terminal IDs (t51, vps/t51), status age and sub-agent IDs to sidebar and pane headers with click-to-copy addresses. | ID, workspace, age, status | Agents sidebar, pane header | Copy ID, split/zoom/close |
| [**choam2426/herdr-session-titles**](https://github.com/choam2426/herdr-session-titles) | 4 | Extracts conversation titles without hooks via three mods for agent rows, headers and tabs (Pi, Claude Code, Codex, OpenCode, Gemini CLI). | Title, tab, program, folder | Agents row, header, tab bar | — |
| [**juliorr/herdr-cursor-status**](https://github.com/juliorr/herdr-cursor-status) | 3 | Reports Cursor Agent CLI states via Cursor hooks and OSC 7501 escapes, showing Cursor's name and icon in Agents rows, tab and space dots. | App name, icon, live status | Agents row, tab/space dots | — |
| [**justincrich/herdr-ids**](https://github.com/justincrich/herdr-ids) | 1 | Adds right-click Copy IDs, path and GitHub URL menus plus a pane-rename modal, copying structured ID blocks and hc read commands. | Custom pane name; ID block | Header, sidebar, tabs, menu | Copy IDs/path/URL, rename |
| [**cszhe/herdr-terminal-id-header**](https://github.com/cszhe/herdr-terminal-id-header) | 1 | Prepends each terminal's $HC_TERMINAL_ID (such as t16) before framed pane titles for hc scripting and includes a RECIPE.md rebuild brief. | Terminal ID & pane title | Each framed pane header | — |
| [**prillcode/rotom**](https://github.com/prillcode/rotom) | 1 | Adds pane headers with folder, git branch and machine badges plus pinnable agent info cards ordered by Need you, Done, Working and Idle. | Dir, branch, machine, state | Pane, cards, tab, status bar | Pin, fold, login, copy path |
| [**smartycoder/herdr-pane-names**](https://github.com/smartycoder/herdr-pane-names) | 1 | Syncs pane names with Claude Code session titles in both directions and makes them searchable in Go To. | — | — | — |
| [**kevin-nous/herdr-mods**](https://github.com/kevin-nous/herdr-mods) | 0 | Marks agent status on Herdr tabs and pane headers and groups agents by whose turn it is. | — | — | — |

**[All 27 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-headers-terminal-ids-and-agent-labels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-pane-headers-terminal-ids-and-agent-labels)

### Herdr app closing, pinning and archiving spaces and tabs

*24 projects. Mods that confirm closes, reopen closed tabs and spaces, pin items, and add click shortcuts to open or close tabs.*

| Project | Stars | What it does | Core Actions | Trigger | Applies To |
|---|--:|---|---|---|---|
| [**werlang/herdr-space-actions**](https://github.com/werlang/herdr-space-actions) | 3 | Pins spaces with placeholder tabs, shows inline git branch and push/pull counts, and opens folders in local/SSH VS Code or file manager. | Pin / Unpin spaces | Right-click space menu | Spaces |
| [**Hariketsu/herdr-confirm-close**](https://github.com/Hariketsu/herdr-confirm-close) | 3 | Prompts Enter/Esc confirmation on cmd-w, cmd-shift-w, and cmd-q quit, reporting space/terminal counts and warning on a space's last pane/tab. | Confirm close & quit | cmd-w, cmd-shift-w, cmd-q | Panes, Tabs, App quit |
| [**mustafaTokmak/herdr-reopen-tab**](https://github.com/mustafaTokmak/herdr-reopen-tab) | 2 | Reopens closed tabs, spaces, and remote tabs via a multi-step Cmd+Shift+T, CLI, or MCP stack, resuming Claude Code and Codex in old folders. | Reopen closed tabs & spaces | Cmd+Shift+T, CLI, MCP, API | Tabs, Spaces, Panes |
| [**dmazlum/herdr-doubletap**](https://github.com/dmazlum/herdr-doubletap) | 1 | Opens a terminal, + chooser, or installed agent tab on tab-bar double-click, saving single-click or mod.open:doubletap config across restarts. | New tab on bar double-click | Double-click, click, key | Tabs |
| [**ayayaQ/herdr-quick-close**](https://github.com/ayayaQ/herdr-quick-close) | 1 | Closes tabs on middle-click over top tabs or agent rows and adds an × row button across two mods via tab.close, keeping native tab behavior. | Close via native tab.close | Middle-click & row × button | Tabs, Agent rows |
| [**klekanger/herdr-agent-close-guard**](https://github.com/klekanger/herdr-agent-close-guard) | 0 | Asks for confirmation before a keyboard shortcut closes a tab or pane containing an agent. | — | — | — |
| [**SemonCat/herdr-tab-steward**](https://github.com/SemonCat/herdr-tab-steward) | 0 | Tracks idle shells across machines and lets you hide them without closing their terminals. | — | — | — |

**[All 24 projects →](catalog/03-herdr-app-mods.md#herdr-app-closing-pinning-and-archiving-spaces-and-tabs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-closing-pinning-and-archiving-spaces-and-tabs)

### Herdr app interface tweaks and translations

*31 projects. Mods that mask screenshots, smooth scrolling, hide or rename sidebar items, persist panel state, or translate Herdr.*

| Project | Stars | What it does | Tweak Type | Target UI | Layout Compat |
|---|--:|---|---|---|---|
| [**funny-it-worked-last-time-gsv/herdr-screenshot-mode**](https://github.com/funny-it-worked-last-time-gsv/herdr-screenshot-mode) | 1 | Hides or aliases matching spaces, machines, tabs, and branches via Cmd+Shift+H, adds tinted rows, and includes a 4-space, 7-agent Demo mode. | Hide, Rename & Color | Sidebar/tabs/headers/status | Any; Sit & Watch demo |
| [**mdrmono/herdr-ui-scroll-tweaks**](https://github.com/mdrmono/herdr-ui-scroll-tweaks) | 1 | Adds 80/150/220 ms ease-out wheel scrolling and synced scrollbar thumbs to stock panels while keeping trackpad gestures and reduced motion. | Smooth Scroll | Panels, tabs, diff, settings | ui-scroll-tweaks or clone |
| [**yzj160212/herdr-zh**](https://github.com/yzj160212/herdr-zh) | 1 | Translates 25 UI modules into Simplified Chinese, adding main-zh and terminals-zh layouts, 6 keys.json bindings, and locked apply.sh patches. | i18n (zh-CN) | 25 mods (no peek/toast) | main-zh/terminals-zh 0.1.10 |
| [**KonradM97/herdr-claudia-assistant**](https://github.com/KonradM97/herdr-claudia-assistant) | 0 | Suggests shortcuts in a speech bubble when the focused Claude Code session hides output or runs low on context. | — | — | — |
| [**iMofas/herdr-window-title**](https://github.com/iMofas/herdr-window-title) | 0 | Adds the active space and tab to the window title so time trackers can distinguish projects. | — | — | — |
| [**jerviscui/herdr-sheet-tabs-wrap**](https://github.com/jerviscui/herdr-sheet-tabs-wrap) | 0 | Wraps tabs into two rows and scrolls them vertically while keeping window controls in place. | — | — | — |
| [**yasuoeto/herdrhint**](https://github.com/yasuoeto/herdrhint) | 0 | Shows shortcuts and commands for the active terminal program in a searchable English or Japanese pane. | — | — | — |
| [**minigold92/herdr-key-hints**](https://github.com/minigold92/herdr-key-hints) | 0 | Shows the matching keyboard shortcut when you click an action in the Herdr app. | — | — | — |

**[All 31 projects →](catalog/03-herdr-app-mods.md#herdr-app-interface-tweaks-and-translations)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-interface-tweaks-and-translations)

### Herdr app inboxes of agents waiting on you

*60 projects. Inboxes, unread marks, and reply panels inside the Herdr app for tracking waiting agents and answering questions.*

| Project | Stars | What it does | Waiting Detection | Answer / Approve | UI Placement |
|---|--:|---|---|---|---|
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 215 | Sorts agents across machines into Inbox, Working, and Settled shelves with shared status marks, Snooze, search, and cmd-p Go-to. | Attention, unread, Settle | — | Inbox/Lists sidebar + marks |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 177 | Prioritizes questions, permission asks, tasks, and bugs via /inbox with recommended quick actions for Claude Code, Codex, and omp. | Questions & permission asks | Quick & recommended actions | Beside terminal (/inbox) |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 113 | Flags waiting Claude Code, Codex, and Herdr agents alongside tickets, PRs, CI, and deploys across an app layout, TUI plugin, and 5 mods. | Flags waiting-for-answer | — | App layout inbox + sidebar |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 55 | Captures blocked Claude Code and Codex questions into a cmd-shift-a panel with option clicks, Other answers, Open terminal, and a +N badge. | Blocked status + screen read | Option click or Other box | Right panel (⌘⇧A) + badge |
| [**digitaltracer/herdr-plugins**](https://github.com/digitaltracer/herdr-plugins) | 38 | Unifies blocked agents, Slack asks, failed CI, and GitHub review requests in a ⌘⌥I Inbox with Linear links, a ⌘⌥2 Board, and usage bars. | Blocked/done + CI/PR/Slack | — | Inbox (⌘⌥I), sidebar, Board |
| [**mrolafsson/herdr-recap**](https://github.com/mrolafsson/herdr-recap) | 20 | Generates forked /recap summaries for Claude Code across machines in counted stage tabs (app and TUI) with Tab replies and Enter jumps. | Stage tab counts + blocked | Tab, type, Enter inline | App view / TUI popup + tabs |
| [**ergunozyurt/herdr-super-agent**](https://github.com/ergunozyurt/herdr-super-agent) | 15 | Nests lead-agent decision requests in the Agents sidebar with unread dots, toasts, and a threaded option/reply dialog with request IDs. | Lead request; dot + toast | Threaded options & reply box | Sidebar tree, dialog, toast |
| [**JinJieBeWater/herdr-t3-inbox**](https://github.com/JinJieBeWater/herdr-t3-inbox) | 11 | Renders newest-first attention cards in a left sidebar with cmd-shift-s settling, auto-restore on resume, snoozing, and ↑/↓ + Enter search. | Cards + Settle/Snooze labels | — | Left sidebar + Settled list |
| [**sgomez/herdr-triage**](https://github.com/sgomez/herdr-triage) | 9 | Pins blocked/failed local and remote agents with a 40-line Reply panel, ⌘⇧J jump to next, worktrees, Git history, PRs/CI, and issues. | Blocked/failed, wait, Seen | Reply box, Enter, Interrupt | Inbox sidebar + Reply panel |
| [**sachin-philip/herdr-marks-as-unread**](https://github.com/sachin-philip/herdr-marks-as-unread) | 9 | Flags agents with a red unread badge via Cmd+Shift+M, hover icon, or hc label for desktop mod and TUI plugin, clearing on focus or click. | Manual flag; clears on focus | — | Red badge in Agents sidebar |
| [**shoaibkhanz/emergence**](https://github.com/shoaibkhanz/emergence) | 7 | Adds the Emergence Herdr app layout and mods featuring a needs-you inbox sidebar, an agent and subagent step graph, side chats with busy agents, and an Excalidraw diagramming view. Includes inline-comment PR review, a skills and plugins library, cross-harness cost and usage analytics, and per-agent CPU gauges. | — | — | — |
| [**johnny4young/herdr-relevo**](https://github.com/johnny4young/herdr-relevo) | 6 | Adds a Herdr app layout with Claude account quotas, an agent and pull-request inbox, and a review pane for sending comments to agents. | — | — | — |

**[All 60 projects →](catalog/03-herdr-app-mods.md#herdr-app-inboxes-of-agents-waiting-on-you)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-inboxes-of-agents-waiting-on-you)

### Herdr app desktop and phone alerts for finished agents

*20 projects. Herdr mods send desktop, Telegram, or in-app alerts when agents finish, error, or need input, with DND and click-to-focus.*

| Project | Stars | What it does | Alert Channels | Quiet / Filtering | Click-to-Focus |
|---|--:|---|---|---|---|
| [**benjaminsicard/herdr-mods**](https://github.com/benjaminsicard/herdr-mods) | 7 | Bundles 2 mods to send macOS/Linux alerts for needs-you and finished agents, plus universal-auto-tabs for tab, space, and agent-list naming. | macOS / Linux daemon | — | Yes (jumps to agent) |
| [**jankeesvw/herdr-omarchy-notifications**](https://github.com/jankeesvw/herdr-omarchy-notifications) | 5 | Routes finished, needs-you, and mod notify() alerts to Omarchy 4 with title, space/tab, icon, and status dot, plus login-command copy. | Omarchy + Herdr sounds | Omarchy DND & fullscreen | Yes (focus/launch Herdr) |
| [**JeongSoonMin/herdr-agent-notify**](https://github.com/JeongSoonMin/herdr-agent-notify) | 3 | Sends Slack, Discord or Telegram alerts when an agent finishes or needs your response. | — | — | — |
| [**adamentwistle/herdr-pageme**](https://github.com/adamentwistle/herdr-pageme) | 2 | Connects Claude Code and Codex to a Python Telegram bot with inline buttons to answer, approve, or prompt from a phone while masking secrets. | Telegram bot (phone) | Done/machine/approve toggles | — |
| [**underdmpd/herdr-windows-alerts**](https://github.com/underdmpd/herdr-windows-alerts) | 1 | Sends Windows notifications for pending Codex questions and focuses the right tab when you click. | — | — | — |
| [**Horacehxw/herdr-smart-notifications**](https://github.com/Horacehxw/herdr-smart-notifications) | 1 | Sends clickable macOS notifications that take you to the space and tab where an agent needs help. | — | — | — |
| [**AlekseyBeketov/herdr-app-notifier**](https://github.com/AlekseyBeketov/herdr-app-notifier) | 1 | Compiles a universal macOS Swift helper with no third-party notifiers, scanning agents() every 1s for done, blocked, and Pi idle alerts. | macOS Notification (Swift) | Defers focused; silent seed | — |

**[All 20 projects →](catalog/03-herdr-app-mods.md#herdr-app-desktop-and-phone-alerts-for-finished-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-desktop-and-phone-alerts-for-finished-agents)

### Herdr app go-to popups and number shortcuts for spaces, tabs and agents

*22 projects. Jump between Herdr spaces, tabs, panes, agents, and marked terminals with go-to popups, boards, and number shortcuts.*

| Project | Stars | What it does | Jump Mode | Targets | Default Shortcut |
|---|--:|---|---|---|---|
| [**shihyuho/herdr-recall**](https://github.com/shihyuho/herdr-recall) | 8 | Opens a ⌘E recent-and-fzf popup for spaces, tabs, panes, and agents, jumping back on Enter and ranking agents needing input first. | Recent + fzf fuzzy popup | Spaces, tabs, panes, agents | ⌘E (Enter for previous) |
| [**Codesmith28/herdr-telescope**](https://github.com/Codesmith28/herdr-telescope) | 6 | Opens an 82%x85% Telescope overlay filtering spaces, tabs, and panes by ordered words with agent status and an hc/perl color terminal preview. | Fuzzy overlay + hc preview | Spaces, tabs, panes | cmd-p / ctrl-shift-k |
| [**jeffarese/herdr-bar-mod**](https://github.com/jeffarese/herdr-bar-mod) | 3 | Switches between Herdr agents, panes and spaces across machines from one search bar. | — | — | — |
| [**younesehb/agent-key-modifier**](https://github.com/younesehb/agent-key-modifier) | 3 | Replaces the Agents list across 2 variants with alt+1..9 jumps, alt+0 or held-Alt badges, and agents-grouped icons, aliases, and drag groups. | Digit keys on Agents list | Agents (+grouped variant) | alt+1..9; alt+0 / hold Alt |
| [**ibrahimawadhamid/herdr-tab-finder**](https://github.com/ibrahimawadhamid/herdr-tab-finder) | 2 | Subsequence-searches tabs, spaces, notes, machines, and 8 coding agents, sorting blocked agents and Ctrl+S favorites first to jump or add tabs. | Searchable popup / board | Tabs, agents, spaces, notes | — |
| [**veetase/herdr-finder-mod**](https://github.com/veetase/herdr-finder-mod) | 1 | Finds spaces and Git worktrees by keyboard with live agent previews. | — | — | — |
| [**GuillemSerra/herdr-switcher**](https://github.com/GuillemSerra/herdr-switcher) | 1 | Jumps to any Herdr agent, tab or space with Command-K. | — | — | — |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)

### Herdr app pane focus, movement and resize keys

*41 projects. Mods that control pane focus, hover targeting, Neovim splits, resizing, moving panes, and focus history.*

| Project | Stars | What it does | Key Actions | Navigation Style | Keybinding Config |
|---|--:|---|---|---|---|
| [**Tuuxic/herdr-whistle**](https://github.com/Tuuxic/herdr-whistle) | 21 | Adds a Ctrl+Space TYPE/WHISTLE mode to focus panes, spaces, tabs, and agents via hjkl, trigger splits/palette, and show whistle-ui hints. | Focus panes/lists, split | Vim modal (Ctrl+Space, hjkl) | keys.json + whistle-ui |
| [**dawidope/herdr-nav-history**](https://github.com/dawidope/herdr-nav-history) | 10 | Tracks up to 50 focus steps across panes, tabs, spaces, and Files/Changes panels for mouse/key back-forward and a Ctrl+Shift+H search overlay. | Back/forward + history list | Side buttons + keys + list | keys.json + nav-history.json |
| [**jankeesvw/herdr-focus-to-hover**](https://github.com/jankeesvw/herdr-focus-to-hover) | 7 | Focuses the hovered pane on pointer move when Herdr is active, adding an optional delay while ignoring panes growing under a still cursor. | Focus pane under pointer | Mouse hover (opt. delay) | — |
| [**monorkin/herdr-app-hoverfocus**](https://github.com/monorkin/herdr-app-hoverfocus) | 3 | Triggers pane.focus on hover by replacing a layout's pane header slot with an invisible height-5000 overlay that passes mouse events through. | Focus pane (pane.focus) | Mouse hover (layout header) | — |
| [**sebcbi1/herdr-app-edge-nav**](https://github.com/sebcbi1/herdr-app-edge-nav) | 2 | Maps ctrl-arrows in Lua to wrap focus past pane edges into tabs horizontally and spaces vertically, stepping through Neovim windows if inside. | Focus, wrap tabs/spaces | Directional arrows + Neovim | keys.json (edge-nav.*) |
| [**dgmora/herdr-jumplist**](https://github.com/dgmora/herdr-jumplist) | 1 | Moves backward and forward through previously focused panes across tabs and spaces with Vim-style shortcuts. | — | — | — |
| [**okcid92/herdrEnhancer**](https://github.com/okcid92/herdrEnhancer) | 1 | Adds keyboard pane navigation help and checks Herdr shortcuts for conflicts. | — | — | — |
| [**justn-hyeok/herdr-rectangle**](https://github.com/justn-hyeok/herdr-rectangle) | 1 | Previews pane arrangements and undoes layout changes per Herdr tab on macOS. | — | — | — |
| [**TaterDoge/herdr-mods**](https://github.com/TaterDoge/herdr-mods) | 1 | Navigates and resizes Herdr panes and Neovim splits via local TCP using ctrl/alt+hjkl, with a cmd+shift+s conflict-checking keybind dialog. | Focus/resize (ctrl/alt+hjkl) | Vim directional + Neovim TCP | keys.json + GUI rebind |
| [**islee23520/herdr-move-to**](https://github.com/islee23520/herdr-move-to) | 1 | Opens a 560px filterable picker via alt-m or context menu to move a running pane or tab into an existing or new tab or space. | Move pane/tab to tab/space | Dialog filter + context menu | keys.json + terminal_menu |

**[All 41 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-focus-movement-and-resize-keys)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-pane-focus-movement-and-resize-keys)

### Herdr app dialogs that open a repository or branch as a new space

*28 projects. Dialogs, presets, and menu mods that pick Git repositories, worktrees, or coding agents to launch new spaces.*

| Project | Stars | What it does | Repo & Worktrees | Agent & Model | Default Shortcut |
|---|--:|---|---|---|---|
| [**thomasschafer/kiosk**](https://github.com/thomasschafer/kiosk) | 4 | Fuzzy-finds local Git repos or folders via a Rust binary to open spaces, create branch worktrees on Tab/Enter, and remove checkouts on ctrl+x. | Creates branch & worktree | — | User-bound (e.g. cmd-k) |
| [**jeremyhiggs/worktree-launcher**](https://github.com/jeremyhiggs/worktree-launcher) | 4 | Creates local or remote worktrees through Worktrunk and launches agents after an optional dry run. | — | — | — |
| [**Izzy2024/More-Agent-Mod**](https://github.com/Izzy2024/More-Agent-Mod) | 3 | Adds 19 agents from a 25-agent catalog (Goose, Aider, Droid) or custom commands to programs.json via npx, with PATH checks and status bridges. | — | 25-agent catalog + custom | Alt+Shift+A (--with-key) |
| [**ddvleeuwen/mittens**](https://github.com/ddvleeuwen/mittens) | 1 | Launches OpenCode on your chosen branch and creates a fresh Git worktree when needed. | — | — | — |
| [**cgill27/project-presets**](https://github.com/cgill27/project-presets) | 1 | Scans folders 3 levels deep and .herdr/project-presets.json files to fuzzy-open checkouts or worktrees with preset agents, prompts, and tabs. | Optional (always/ask/never) | Per-project agent & prompt | ctrl-alt-p / cmd-alt-p |
| [**amster93/herdr-agent-menu**](https://github.com/amster93/herdr-agent-menu) | 1 | Replaces the tab bar + menu with agents installed on the active space's machine, adding inline pin/hide editing and dynamic ⌘1–⌘9 shortcuts. | Shipped New worktree… item | Installed only, pin & hide | ⌘1–⌘9, ⌘T, ⌘N (+ menu) |
| [**zylbeyondlimits/herdr-launch-menu**](https://github.com/zylbeyondlimits/herdr-launch-menu) | 1 | Customizes the tab bar’s agent launcher with reordered entries, command flags and optional permission skipping per agent. | — | — | — |
| [**frostbun/herdr-folder-picker**](https://github.com/frostbun/herdr-folder-picker) | 0 | Opens the system folder picker whenever you create a space from a shortcut, menu or sidebar button. | — | — | — |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)

### Herdr app docks, floating terminals and command launchers

*39 projects. Floating windows, icon rails, pinned panes, and launchers that run saved commands, tools, and layouts in Herdr.*

| Project | Stars | What it does | UI Form | Commands / Tools | Space Scope |
|---|--:|---|---|---|---|
| [**thuanlm215/herdr-float-space**](https://github.com/thuanlm215/herdr-float-space) | 9 | Toggles a 50%×60% floating window (Ctrl+Shift+Space) holding up to 12 persistent terminal tabs, 5 autosaved notes, and agent toast alerts. | Floating 50%×60% window | ≤12 terminals + 5 notes | Global win; shared notes |
| [**doanhthong/herdr-atd-launcher**](https://github.com/doanhthong/herdr-atd-launcher) | 8 | Opens a ⌘T command palette that fuzzy-searches running agents and launches Claude, Codex, Pi, space commands, global scripts, and folders. | Centered command palette | Agents, space cmds, scripts | Per-space + global |
| [**dendenlarin/herdr-quick-terminal**](https://github.com/dendenlarin/herdr-quick-terminal) | 4 | Toggles a centered global or per-folder herdr-core shell overlay (Ctrl+`) that keeps output, cwd, and input across hides and restarts. | Centered shell overlay | Persistent herdr-core shell | Global or per-folder |
| [**NebulaTris/herdr-harness-hq**](https://github.com/NebulaTris/herdr-harness-hq) | 1 | Shows coding agents as pixel pets at desks with controls to install, launch or visit each one. | — | — | — |
| [**ernestjsf/herdr-pins**](https://github.com/ernestjsf/herdr-pins) | 1 | Pins lazygit, shells, custom starters, or existing terminals in a layout pane that tracks spaces by space > machine > global precedence. | Pinned pane + picker | lazygit, shell, starters | Space > machine > global |
| [**riyhs/herdr-tool-rail**](https://github.com/riyhs/herdr-tool-rail) | 1 | Adds a 40px right icon rail and 2-slot side dock toggling 9 panels, hiding disabled mods, and saving drag-and-drop slots per space. | 40px rail + 2-slot dock | 9 panel toggles | Per-space layout & slots |
| [**JinJieBeWater/herdr-t3-actions**](https://github.com/JinJieBeWater/herdr-t3-actions) | 1 | Adds a top-bar run button and dropdown editor to re-run, add, or edit sh -c commands in new tabs or right/down splits via shared.json. | Top-bar run btn + menu | Editable sh -c commands | Shared; focused or own cwd |
| [**lforato/herdr-workspaces**](https://github.com/lforato/herdr-workspaces) | 1 | Saves, edits, and launches multi-tab, split-pane layouts with per-pane startup commands as projects and profiles in a 1080×85% Cmd+O modal. | 1080×85% modal dialog | Layouts, profiles & cmds | — |
| [**cirog/herdr-workbench-bar**](https://github.com/cirog/herdr-workbench-bar) | 0 | Adds shortcuts for VS Code and the prompt queue above the tabs alongside a live Prometheus readout. | — | — | — |

**[All 39 projects →](catalog/03-herdr-app-mods.md#herdr-app-docks-floating-terminals-and-command-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-docks-floating-terminals-and-command-launchers)

### Herdr app agent restart, resume and session restore

*42 projects. Mods and tools that restore agent sessions after restarts, suspend idle agents, or import Herdr TUI workspaces.*

| Project | Stars | What it does | Agents | Resume Mode | Idle Sleep / TUI |
|---|--:|---|---|---|---|
| [**dmazlum/herdr-revive**](https://github.com/dmazlum/herdr-revive) | 41 | Restores sessions with matching models and flags for 8 agents via hooks after restarts, and forks live conversations into adjacent panes. | Claude, Codex, pi (+5) | Auto return; manual fork | — |
| [**Heretikio/herdr-wake**](https://github.com/Heretikio/herdr-wake) | 25 | Starts herdr-core at boot on macOS and Linux to resume sessions, and adds a Sessions panel and CLI to reopen or fork closed sessions. | Claude, Codex/Pi/OpenCode* | Auto at boot + panel/CLI | — |
| [**thuanlm215/herdr-agent-resume**](https://github.com/thuanlm215/herdr-agent-resume) | 13 | Records session IDs via a hook and types resume commands into restored shells for 6 agents using Ctrl+Shift+R or --auto with toast alerts. | Claude, Codex, Pi, Grok +2 | Ctrl+Shift+R or --auto | — |
| [**sodam-ai/SoDam-Herdr-Session-Keeper**](https://github.com/sodam-ai/SoDam-Herdr-Session-Keeper) | 7 | Polls Windows panes every minute to restore Claude Code and Codex via auto-resume or a Ctrl+Shift+R picker, with rollback-safe app updates. | Claude Code, Codex | Auto + Ctrl+Shift+R picker | — |
| [**CiprianSpiridon/herdr-migration**](https://github.com/CiprianSpiridon/herdr-migration) | 4 | Imports Herdr TUI workspaces, tabs, folders, and splits into the Herdr app via a 4-step wizard with backup, verification, and a Resume step. | — | Manual wizard + Resume | TUI import + backup |
| [**plopoyop/herdr-agent-sleep**](https://github.com/plopoyop/herdr-agent-sleep) | 4 | Quits Claude Code and Codex after 5-60 min idle to free memory, lists them in a Sleeping sidebar section, and wakes them on click or 1s focus. | Claude Code, Codex | Click or 1s wake-on-focus | Auto-quit idle (5-60 min) |
| [**fakie-dev/herdr-suspender**](https://github.com/fakie-dev/herdr-suspender) | 4 | Suspends Claude Code and Codex tabs via pill or Alt+Shift+S, adds a Sessions panel showing freed memory, and preserves sleep state on restart. | Claude Code, Codex | Auto running; manual wake | Manual sleep (Alt+Shift+S) |
| [**arhen/herdr-import**](https://github.com/arhen/herdr-import) | 2 | Imports Herdr TUI workspaces from session.json via a Shift+P dialog, resuming pi, Claude Code, and Codex in place while blocking live tabs. | pi, Claude Code, Codex | Manual (Shift+P -> Import) | TUI import (session.json) |
| [**aolmosj/herdr-claude-resume**](https://github.com/aolmosj/herdr-claude-resume) | 2 | Remembers which Claude Code session each Herdr app terminal held and types the command to resume it after a reboot, WSL restart or herdr-core restart. | — | — | — |
| [**lukeed/hcm**](https://github.com/lukeed/hcm) | 2 | Migrates local Herdr TUI snapshots to herdr-core and resumes Claude Code or Codex after the TUI stops. | — | — | — |

**[All 42 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-restart-resume-and-session-restore)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-agent-restart-resume-and-session-restore)

### Herdr app past-session search and history browsers

*28 projects. Popups and panels that search, browse, and resume earlier coding-agent sessions in the Herdr app.*

| Project | Stars | What it does | Agents | Storage Source | Resume Action |
|---|--:|---|---|---|---|
| [**atuinsh/herdr-atuin-threads**](https://github.com/atuinsh/herdr-atuin-threads) | 41 | Lists Atuin-captured agent threads by repo or all spaces, syncing missing transcripts to resume in a new tab or fork on Shift-click. | Atuin-captured agents | Atuin local sync threads | New tab; Shift-click fork |
| [**inlet/herdr-sessions**](https://github.com/inlet/herdr-sessions) | 18 | Adds a side panel for closed Claude Code, Codex, Grok, OpenCode, and Pi sessions with summaries, costs, and PRs, resuming in original mode. | 5: Claude, Codex, Grok +2 | Transcripts + Claude recaps | New tab (original mode) |
| [**avgvi/herdr-hopback**](https://github.com/avgvi/herdr-hopback) | 10 | Opens a Cmd+Shift+R hopback popup to search titles, messages, and folders, pin or rename sessions, focus or resume tabs, and fork via Ctrl+F. | 6: Claude, Codex, Gemini +3 | hopback (hb) 0.2.0+ index | Focus/new tab; Ctrl+F fork |
| [**NebulaTris/herdr-agent-threads**](https://github.com/NebulaTris/herdr-agent-threads) | 2 | Searches local conversations across coding agents and resumes the selected session in a Herdr tab. | — | — | — |
| [**chetan/herdr-opencode-panel**](https://github.com/chetan/herdr-opencode-panel) | 2 | Docks a 360px right panel tracking OpenCode 2.x project sessions live over a Bun or Node 22+ bridge to resume in a new tab or start fresh. | OpenCode only | OpenCode 2.x HTTP bridge | New tab or start fresh |
| [**lucasmen9527/herdr-session-search**](https://github.com/lucasmen9527/herdr-session-search) | 2 | Opens a Cmd+Shift+H SQLite FTS5 trigram popup searching six agents with CJK matching, Tab folder scoping, and live-terminal focus or tab resume. | 6: Claude, Codex, OMP +3 | SQLite FTS5 + JSONL/DBs | Focus terminal or new tab |
| [**rozium/herdr-agent-search**](https://github.com/rozium/herdr-agent-search) | 1 | Searches conversations across local and remote Herdr terminals and jumps to the agent that mentioned a phrase. | — | — | — |
| [**maulvialf/herdr-agent-search-rs**](https://github.com/maulvialf/herdr-agent-search-rs) | 1 | Searches running agents and resumes closed Claude Code sessions by transcript content. | — | — | — |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-past-session-search-and-history-browsers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-past-session-search-and-history-browsers)

### Herdr app plan-usage gauges in the status bar

*43 projects. Status-bar gauges and panels tracking Claude, Codex, and other plan quotas, reset countdowns, pace, and spend.*

| Project | Stars | What it does | Providers | Metrics | Placement |
|---|--:|---|---|---|---|
| [**nozikov/herdr-usage-limits**](https://github.com/nozikov/herdr-usage-limits) | 20 | Shows 5h/weekly and per-model bars with pace ticks for Claude, Codex, Antigravity, OpenCode, and Pi, plus a context and spend hover panel. | Claude, Codex, OpenCode +2 | 5h/wk, pace, reset, context | Status bar + hover panel |
| [**dev-gvs/herdr-claude-usage**](https://github.com/dev-gvs/herdr-claude-usage) | 3 | Displays 5h and weekly Claude meters with pace fills and a reset popup, querying api.anthropic.com via local Claude credentials JSON. | Claude Code | 5h/wk, pace fill, resets | Status bar + click popup |
| [**werlang/herdr-usage-status**](https://github.com/werlang/herdr-usage-status) | 3 | Shows one 28px gauge turning yellow at 70%+ and red at 90%+ for the fullest of 5 providers, plus a panel to redeem banked Codex resets. | Claude, Codex, Copilot +2 | 5h/7d/mo, % left, resets | Bottom 28px bar + panel |
| [**goul4rt/herdr-costusage**](https://github.com/goul4rt/herdr-costusage) | 2 | Tracks multi-account quotas and $USD costs for 9 providers via a 28px bar and costusage layout with a 35d heatmap and CPU/RAM/port popover. | Claude, Codex, Cursor +6 | Quotas, $USD, 35d heatmap | 28px bar + 840x616 popover |
| [**shentry/herdr-line**](https://github.com/shentry/herdr-line) | 2 | Collects quotas, cache timers, TTFT, git, and cost passively across 7 agents from local logs and DBs, with 6 presets and a visual configurator. | Claude, Codex, Devin, Pi +3 | 5h/7d, cost, cache, context | 28-48px bar + configurator |
| [**kurifumi/herdr-usage-bar-and-pane**](https://github.com/kurifumi/herdr-usage-bar-and-pane) | 1 | Shows Claude Code and Antigravity usage in the footer and opens a pane for details. | — | — | — |
| [**gino2013/baodr-quota-bar**](https://github.com/gino2013/baodr-quota-bar) | 1 | Shows remaining Claude Code, Codex and Antigravity quotas with reset times along the bottom of Herdr. | — | — | — |
| [**Abrahamism/herdr-opencode-go-usage**](https://github.com/Abrahamism/herdr-opencode-go-usage) | 1 | Shows monochrome OpenCode Go and Claude 5h usage in a bottom bar, opening a 440x460 dialog with weekly/monthly windows and Claude $ spent. | OpenCode Go, Claude Code | 5h/wk/mo, $ spent, resets | Bottom bar + 440x460 dialog |
| [**illegalstudio/herdr-lazyagent**](https://github.com/illegalstudio/herdr-lazyagent) | 1 | Reads Claude, Codex, Grok, Kimi Code, and Cursor from lazyagent (>= 0.15), showing max % in a 220x28 block and pace in a 560x610 panel. | Claude, Codex, Grok +2 | Max used %, pace, resets | Right 28px + 560x610 panel |
| [**berkeatac/herdr-usage-bar**](https://github.com/berkeatac/herdr-usage-bar) | 1 | Shows Codex, Claude, and Cursor usage plus credits on the left bar, with countdown toggles and a picker that stops polling hidden providers. | Codex, Claude, Cursor | Current/wk, cycle, credits | Left bar + provider popups |

**[All 43 projects →](catalog/03-herdr-app-mods.md#herdr-app-plan-usage-gauges-in-the-status-bar)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-plan-usage-gauges-in-the-status-bar)

### Herdr app per-provider quota and rate-limit panels

*56 projects. Panels, popups, and sidebar blocks monitor per-provider quota windows, reset countdowns, and gateway limits.*

| Project | Stars | What it does | Providers | UI Placement | Data Source |
|---|--:|---|---|---|---|
| [**Delemangi/sandglass**](https://github.com/Delemangi/sandglass) | 5 | Tracks remaining quotas, pace bars, and countdowns for Claude, Codex, Copilot, Cursor, OpenCode Go, and Antigravity using existing CLI logins. | 6 (Claude, Codex, Copilot+) | Right-side panel or dialog | Local CLI logins -> APIs |
| [**dorokuma/herdr-magpie**](https://github.com/dorokuma/herdr-magpie) | 4 | Visualizes Magpie LLM gateway routing, multi-account quotas, cache hit rates, and tok/s with flow themes, account masking, and an offline demo. | Via Magpie (87 icons) | Layout, panel & Routing tab | Magpie traces + offline demo |
| [**JeongSoonMin/herdr-ai-limits**](https://github.com/JeongSoonMin/herdr-ai-limits) | 3 | Shows remaining Claude Code, Codex and Antigravity quotas in the sidebar with reset countdowns in a detail window. | — | — | — |
| [**adamentwistle/limit-runway · herdr**](https://github.com/adamentwistle/limit-runway/tree/main/herdr) | 3 | Plots Claude Code and Codex limits as aircraft on a reset-horizon runway, shows first-out times, and pauses or resumes agents via runway CLI. | Claude Code, Codex | Side panel (320px+) to tab | runway CLI |
| [**KentaKasuya/herdr-usage-glance**](https://github.com/KentaKasuya/herdr-usage-glance) | 2 | Places Claude Code, Codex and Antigravity plan limits beside CPU and memory readings in the sidebar. | — | — | — |
| [**0xRowdy/herdr-cliproxy**](https://github.com/0xRowdy/herdr-cliproxy) | 2 | Monitors a CLIProxyAPI v8+ server in two floating windows showing health, throughput, Anthropic/OpenAI/xAI quotas, logs, and account actions. | Anthropic, OpenAI, xAI | 2 floating (Ctrl+Shift+X) | CLIProxyAPI /v8/management |
| [**iyk2h/herdr-remaining**](https://github.com/iyk2h/herdr-remaining) | 2 | Shows Claude Code and Codex limits, countdowns, and Codex reset tickets with Bars/Rings styles, multi-account ordering/pausing, and 5m refresh. | Claude Code, Codex | Sidebar (132px, min 112px) | CLI logins & Codex RPC (5m) |
| [**AlonsoSG0/herdr-opencode-usage**](https://github.com/AlonsoSG0/herdr-opencode-usage) | 1 | Monitors OpenCode Go 5h/wk/mo bars, month-end projections, 30-day spend, and Zen balance with native alerts via opencode.db credentials. | OpenCode Go, Zen | Floating window (232x236px) | opencode.db + Go endpoint |
| [**sjennings/herdr-quota**](https://github.com/sjennings/herdr-quota) | 1 | Displays quota-axi reports for 11+ providers with tightest window, burn pace, and countdown on a timer, folding expired or unconfigured lines. | 11+ (Claude, Codex, +) | Pane, tab, or 34px bar | Timer via quota-axi CLI |
| [**FlitCatz/herdr-token-viewer**](https://github.com/FlitCatz/herdr-token-viewer) | 1 | Tracks Claude, Gemini, Fable and multiple Codex accounts in a collapsible sidebar with reset countdowns. | — | — | — |
| [**geekz-reno/herdr-mod-codexbar**](https://github.com/geekz-reno/herdr-mod-codexbar) | 1 | Adds a CodexBar-inspired sidebar mod to the Herdr app tracking quotas, pace meters, credits, and 31-day local spend across multiple accounts. Supports Codex, Antigravity, Claude Code, Cursor, OpenRouter, and Tavily. | — | — | — |

**[All 56 projects →](catalog/03-herdr-app-mods.md#herdr-app-per-provider-quota-and-rate-limit-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-per-provider-quota-and-rate-limit-panels)

### Herdr app Claude Code usage and quota panels

*9 projects. Panels focused on Claude account usage, subscription windows and remaining capacity.*

| Project | Stars | What it does |
|---|--:|---|
| [**gabriel-mend/herdr-claude-plan-usage**](https://github.com/gabriel-mend/herdr-claude-plan-usage) | 5 | Displays collapsible 5h and 7d Claude Pro/Max usage bars and countdowns via a Claude Code status-line hook, pairing with herdr-claude-accounts. |
| [**cunderw/herdr-claude-usage**](https://github.com/cunderw/herdr-claude-usage) | 2 | Tracks 5h, weekly, and per-model Claude usage from ~/.claude JSONL logs with run-out forecasts, a 7-day cost chart, and top-spender interrupt. |
| [**broken-byte/herdr-usage-dials**](https://github.com/broken-byte/herdr-usage-dials) | 0 | Displays five-hour, weekly and per-model Claude usage as a row of sidebar dials. |
| [**akhilnalliboina/herdr-claude-profiles-usage**](https://github.com/akhilnalliboina/herdr-claude-profiles-usage) | 0 | Shows a popup in the Herdr app with the remaining plan limits of every Claude Code profile it finds, next to CPU, memory and GPU load. |
| [**wrmroot/herdr-mod-claude-usage**](https://github.com/wrmroot/herdr-mod-claude-usage) | 0 | Adds a Herdr app sidebar block displaying Claude Code 5-hour session and weekly plan usage. Reads local Claude Code credentials to query usage directly from Anthropic. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-claude-code-usage-and-quota-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-claude-code-usage-and-quota-panels)

### Herdr app multi-account switchers and profile launchers

*21 projects. Herdr mods switch between Claude Code or Codex accounts and launch isolated sessions from panels, chips, or dialogs.*

| Project | Stars | What it does | Agents | Isolation | Quick Switch UI |
|---|--:|---|---|---|---|
| [**gabriel-mend/herdr-claude-accounts**](https://github.com/gabriel-mend/herdr-claude-accounts) | 6 | Adds a Claude Code Accounts sidebar with initial avatars and top-bar badge to run claude auth login, open agents, or remove profiles. | Claude Code | CLAUDE_CONFIG_DIR folders | Sidebar & top-bar badge |
| [**luigiplr/herdr-claude-profiles**](https://github.com/luigiplr/herdr-claude-profiles) | 3 | Adds Claude Code profiles to the launch menu and remembers a default account for each space. | — | — | — |
| [**sidhanthapoddar99/claude-swap-rs**](https://github.com/sidhanthapoddar99/claude-swap-rs) | 2 | Adds account choices to Herdr launch menus and labels running agents by account. | — | — | — |
| [**maskshell/herdr-provider-menu**](https://github.com/maskshell/herdr-provider-menu) | 2 | Opens Claude Code and Codex terminals using cc-switch SQLite provider IDs via a 280px panel or + menu and copies sessions to remote machines. | Claude Code, Codex | cc-switch provider ID | + submenu & 280px panel |
| [**hdoria/herdr-cc-accounts**](https://github.com/hdoria/herdr-cc-accounts) | 2 | Adds a tab-bar button and 360px side panel grouping Claude Code accounts by status to track panes, fork sessions, and remove Keychain logins. | Claude Code | CLAUDE_CONFIG_DIR folders | Tab-bar & 360px side panel |
| [**yigitkonur/swap**](https://github.com/yigitkonur/swap) | 1 | Switches Claude Code and Codex accounts from a Herdr desktop panel. | — | — | — |
| [**kevin-nous/claude-pick**](https://github.com/kevin-nous/claude-pick) | 0 | Shows Claude Code account limits in the Herdr sidebar and recommends an account for your next session via the CLI. | — | — | — |

**[All 21 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-account-switchers-and-profile-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-multi-account-switchers-and-profile-launchers)

### Herdr app token, cost and context usage dashboards

*36 projects. Herdr app dashboards, overlays, and panels that track agent tokens, cost, prompt-cache status, and context usage.*

| Project | Stars | What it does | Agents | Metrics | UI & Visuals |
|---|--:|---|---|---|---|
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 113 | Tracks local tokens, cached counts, streaks, and model rankings for Pi, Codex, Claude Code, OpenCode, and Antigravity across Herdr machines. | Pi, Codex, Claude, AGY, +1 | Tokens, cached, streaks | Stacked chart, heatmap |
| [**NathanWu8343/Argus**](https://github.com/NathanWu8343/Argus) | 19 | Shows the focused Claude Code session’s context, costs and active tools beside Files. | — | — | — |
| [**coldtatooine/brutal-metrics**](https://github.com/coldtatooine/brutal-metrics) | 15 | Adds a brutalist Herdr layout with 24-segment context bars, cache hits, Codex plan use, live hc flow, pixel avatars, and /COMPACT or /CLEAR. | Claude, Codex (+subagents) | Tokens, cache, ctx %, plan | 24-seg bar, hc flow, layout |
| [**gabriel-mend/herdr-claude-context**](https://github.com/gabriel-mend/herdr-claude-context) | 5 | Adds a collapsible Context sidebar for Claude Code with 60%/85% threshold bars, space names, account profiles, click-to-focus, and /compact. | Claude Code | Tokens, context % fill | Sidebar 60%/85% ctx bars |
| [**JeongSoonMin/herdr-agent-stats**](https://github.com/JeongSoonMin/herdr-agent-stats) | 3 | Charts twelve weeks of coding agent activity alongside usage and cost figures in a read-only dashboard. | — | — | — |
| [**namastex888/worthit**](https://github.com/namastex888/worthit) | 3 | Prices local Claude Code, Codex, and Antigravity logs at API rates in a CLI and Herdr dialog to track weekly plan value and cost per merged PR. | Claude, Codex, Antigravity | Tokens, API USD, allowance | CLI, dialog, share card |
| [**adamentwistle/herdr-wrapped**](https://github.com/adamentwistle/herdr-wrapped) | 2 | Opens a 940x680 macOS Herdr overlay (ctrl-shift-g) turning Claude Code transcripts into a PNG of cost, busiest day, peak agents, and wait time. | Claude Code | Tokens, cost, tools, wait | 940x680 PNG overlay card |
| [**e-kotov/herdr-cache-hit**](https://github.com/e-kotov/herdr-cache-hit) | 2 | Tracks prompt-cache alarm, active, and cold countdowns across Codex, AGY, Claude Code, and OpenCode in Herdr TUI and an experimental app mod. | Codex, AGY, Claude, OpenCode | Cache hit/expiry, tokens | TUI + app mod cache HUD |
| [**artur-faizov/AI-sessions-dashboard**](https://github.com/artur-faizov/AI-sessions-dashboard) | 2 | Reads local session files to chart token usage, context growth, subagents and estimated costs. | — | — | — |

**[All 36 projects →](catalog/03-herdr-app-mods.md#herdr-app-token-cost-and-context-usage-dashboards)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-token-cost-and-context-usage-dashboards)

### Herdr app machine vitals and resource monitors

*33 projects. Panels, status bars, and popups tracking CPU, memory, GPU, disk, and network load across local or remote machines.*

| Project | Stars | What it does | UI Placement | Multi-Host / SSH | OS Support |
|---|--:|---|---|---|---|
| [**mrolafsson/herdr-vitals**](https://github.com/mrolafsson/herdr-vitals) | 10 | Monitors per-core CPU, memory, swap, GPU, disk, and network in Go over agentless SSH with a live equalizer, 24h graphs, and threshold alerts. | Window, pane & TUI popup | Multi-host SSH (no daemon) | macOS, Linux |
| [**JeongSoonMin/herdr-macmon**](https://github.com/JeongSoonMin/herdr-macmon) | 3 | Uses macmon to show Apple Silicon power draw, temperatures and processor load in the sidebar across spaces. | — | — | — |
| [**JeongSoonMin/herdr-llmon**](https://github.com/JeongSoonMin/herdr-llmon) | 3 | Lists loaded local models in the sidebar and lets you unload them to free memory. | — | — | — |
| [**riyhs/herdr-bottom-bar-stats**](https://github.com/riyhs/herdr-bottom-bar-stats) | 2 | Displays active-space host CPU, memory, disk (2s), and ping (5s) numerically in a 28px bar with fixed amber and red thresholds. | 28px bottom status bar | Active space remote hosts | macOS, Linux, Windows |
| [**ananjaemin/herdr-health-watch**](https://github.com/ananjaemin/herdr-health-watch) | 2 | Watches CPU, memory pressure, swap growth, disk, and processes via Vitals 0.3.1 in a 4-tab dialog with alerts, exclusions, and 4 UI languages. | Panel & 780x680 dialog | Selector (untested Linux) | macOS (Linux probe, no Win) |
| [**bryan-duarte/herdwatch**](https://github.com/bryan-duarte/herdwatch) | 2 | Runs a btop-style SSH console tracking CPU, memory, GPU, disk, Docker, ports, Git worktrees, and Claude Code/Codex agent states. | Side panel & tab pill | Multi-host SSH (no daemon) | macOS, Linux |
| [**DonPandos/herdr-agents-resources**](https://github.com/DonPandos/herdr-agents-resources) | 1 | Lists processes and Docker containers started by agents with their ports, CPU usage and memory consumption. | — | — | — |
| [**FoxCreate/herdr-vitals-windows**](https://github.com/FoxCreate/herdr-vitals-windows) | 1 | Ports herdr-vitals to Windows 10/11 using a 2s PowerShell sampler and 4s nvidia-smi GPU polling in a floating window or docked side panel. | Floating window & side panel | Win + connected macOS/Linux | Windows 10/11 (+macOS/Linux) |
| [**jeffarese/herdr-stats-mod**](https://github.com/jeffarese/herdr-stats-mod) | 1 | Tracks macOS P/E cores, memory, GPU, disk, network, battery, fans, and SMC/HID temps while attributing usage to Herdr terminals and agents. | Sidebar, bar, drawer, dialog | Local machine only | macOS |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-machine-vitals-and-resource-monitors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-machine-vitals-and-resource-monitors)

### Herdr app live diagrams of agents and their helpers

*29 projects. Herdr app panels, overlays, and sidebar views that show agents, subagents, and helpers as live trees, diagrams, or lists.*

| Project | Stars | What it does | Diagram Type | Detection | Agents |
|---|--:|---|---|---|---|
| [**MarcozVD/herdr-agent-flow**](https://github.com/MarcozVD/herdr-agent-flow) | 13 | Plots space agents, in-process subagents, and sibling edges across 5 Map modes or a Timeline with lit active paths and running/finished bars. | Map (5 modes) & Timeline | hc run + in-proc subagents | Claude, opencode, Codex, omp |
| [**LeaveMyYard/herdr-panorama**](https://github.com/LeaveMyYard/herdr-panorama) | 3 | Renders Claude and Codex transcripts as an Argo-style graph in a Python/Rust TUI and Herdr sidebar/graph mods with spinners and blinking edges. | Argo graph, sidebar & TUI | Claude/Codex transcripts | Claude Code, Codex |
| [**enrey/herdr-work-map**](https://github.com/enrey/herdr-work-map) | 2 | Lights up a radial map for each tool call while showing the model and context usage at its center. | — | — | — |
| [**adamentwistle/herdr-herd**](https://github.com/adamentwistle/herdr-herd) | 2 | Tracks Claude Code session workers in a Herd panel with a radial orbit map, 30-minute history rows, red alert cards, and a tab badge. | Radial orbit + 30m rows | Focused Claude Code workers | Claude Code |
| [**fedorovvvv/herdr-omp-progress**](https://github.com/fedorovvvv/herdr-omp-progress) | 2 | Displays space-grouped Agents sidebar rows with subagent counts, todo/task progress bars, and mission chips via four omp hc-label extensions. | Space-grouped sidebar list | omp extensions via hc label | Oh My Pi (omp) |
| [**sanshansss/herdr-routing-layout**](https://github.com/sanshansss/herdr-routing-layout) | 2 | Animates live Magpie agent-to-model JSONL streams and context-window breakdowns in a toggleable Routing panel while keeping Skillshare. | Routing flow + context view | Magpie routing JSONL logs | Magpie |
| [**universalmind303/herdr-network**](https://github.com/universalmind303/herdr-network) | 2 | Connects agents, terminals and GitHub pull requests on a zoomable canvas where cards expand into live terminals. | — | — | — |
| [**lunaticscode/agent-prism**](https://github.com/lunaticscode/agent-prism) | 1 | Displays Herdr terminals and Claude Code subagents in one tree and highlights tasks waiting for your answer. | — | — | — |

**[All 29 projects →](catalog/03-herdr-app-mods.md#herdr-app-live-diagrams-of-agents-and-their-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-live-diagrams-of-agents-and-their-helpers)

### Herdr app chat views for agent terminals

*32 projects. Herdr app mods that turn coding-agent terminals into chat interfaces with tool cards, side panes, or reply composers.*

| Project | Stars | What it does | Agents | Input & Steering | Terminal Toggle |
|---|--:|---|---|---|---|
| [**ChmaraX/herdr-chat**](https://github.com/ChmaraX/herdr-chat) | 54 | Streams Pi, Claude, Codex, and Antigravity sessions into chat with zoomable Mermaid diagrams, diff/exit-code cards, and key-driven approvals. | Pi, Claude, Codex, Agy | Enter steer, ⌥Enter queue | /tui & Continue as chat |
| [**naruse/herdr-chat**](https://github.com/naruse/herdr-chat) | 10 | Reads Claude Code and Codex session logs into markdown chat with folded tool calls, images, side chats, and clickable permission buttons. | Claude Code, Codex | Queue, side chat, file drop | One-click or split terminal |
| [**AIPIXZ/herdr-chat-plus**](https://github.com/AIPIXZ/herdr-chat-plus) | 9 | Renders Claude, Codex, and Antigravity chat with a file/diff sidebar, zoomable images, multi-route SSH switching, and Catppuccin themes. | Claude, Codex, Antigravity | Queue, instant send, retry | Chat / TUI view switcher |
| [**ryanrozich/herdr-agent-threads**](https://github.com/ryanrozich/herdr-agent-threads) | 6 | Displays transcripts for Claude, Codex, OpenCode, Pi, Cursor, and Antigravity in a side pane with bubbles, subagents, Mermaid, and Turn cards. | 6 (Claude, Codex, Pi, +3) | Read-only (q quotes reply) | Side pane (Cmd-Shift-T) |
| [**tackcrypto1031/tackbear-herdr-mod**](https://github.com/tackcrypto1031/tackbear-herdr-mod) | 5 | Adds a composer-only card under terminals with per-terminal drafts, Windows 11 PowerShell file paths, and model/reasoning switching. | Claude Code, Codex, Grok | Composer, /model & /effort | Esc or Ctrl+Shift+L layout |
| [**erikfrish/herdr-omp-native**](https://github.com/erikfrish/herdr-omp-native) | 3 | Gives each Oh My Pi session a tab with a conversation transcript, tool cards and a docked composer. | — | — | — |
| [**adamentwistle/herdr-claude-chat**](https://github.com/adamentwistle/herdr-claude-chat) | 3 | Toggles a Claude Code tab into chat with user bubbles, formatted replies, expandable tool lines, copyable code cards, and permission prompts. | Claude Code | Footer box, permission cards | Tab icon or ctrl-shift-j |
| [**Thrillcrazyer/herdr-tern**](https://github.com/Thrillcrazyer/herdr-tern) | 2 | Opens native ACP chats for Claude Code, Codex and Antigravity with collapsible tool activity, diffs and approvals. | — | — | — |

**[All 32 projects →](catalog/03-herdr-app-mods.md#herdr-app-chat-views-for-agent-terminals)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-chat-views-for-agent-terminals)

### Herdr app prompt history, turn summaries and agent timelines

*28 projects. Panels and overlays that map agent plans, jump to sent prompts, format conversation logs, or replay past runs.*

| Project | Stars | What it does | Views | Agents | Data Source |
|---|--:|---|---|---|---|
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,127 | Maps PLAN.md tasks and Git worktrees on a read-only dot-grid canvas beside Herdr terminals with agent cards, recent files, and live statuses. | Project map & task trail | Claude Code, Cursor | PLAN.md, Git worktrees |
| [**dendenlarin/herdr-agent-plans**](https://github.com/dendenlarin/herdr-agent-plans) | 11 | Tracks approved Claude Code and Codex plan stages in a per-space panel using agent hooks, manual stage toggles, and plan clearing. | Plan stages panel | Claude Code, Codex | Hooks (per-terminal JSON) |
| [**alessandrolamberti/herdr-timeline**](https://github.com/alessandrolamberti/herdr-timeline) | 6 | Shows Claude Code activity in a Herdr timeline and compares screenshots before and after changes. | — | — | — |
| [**JeongSoonMin/herdr-agent-cmdlog**](https://github.com/JeongSoonMin/herdr-agent-cmdlog) | 3 | Combines shell commands from OpenCode, Claude Code, Hermes and Antigravity transcripts into one searchable history. | — | — | — |
| [**adamentwistle/herdr-timelapse**](https://github.com/adamentwistle/herdr-timelapse) | 2 | Replays Claude Code runs at 30s, 60s, or 2m in a draggable timeline overlay with agent states, tool sparks, idle compression, and HTML export. | Replay overlay, tool sparks | Claude Code | Claude Code transcripts |
| [**doominkim/herdr-prompt-jump**](https://github.com/doominkim/herdr-prompt-jump) | 1 | Lists user prompts oldest-first in a side panel with multi-word search, reply hover previews, and click or Cmd-Shift-Up/Down terminal jumps. | Prompt list, reply preview | Claude Code, Codex, omp | Sessions + terminal screen |
| [**doanhthong/herdr-atd-convo-readmode**](https://github.com/doanhthong/herdr-atd-convo-readmode) | 1 | Renders conversations as Markdown in an overlay or docked sidebar with a click-to-jump prompt TOC, collapsed tool logs, and clipboard reflow. | Prompt TOC, Markdown, tools | Claude Code, any terminal | Session, hc read, clipboard |
| [**iankressin/herdr-agent-summary**](https://github.com/iankressin/herdr-agent-summary) | 1 | Summarizes only new agent activity with Claude Haiku and highlights questions awaiting your response. | — | — | — |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-prompt-history-turn-summaries-and-agent-timelines)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-prompt-history-turn-summaries-and-agent-timelines)

### Herdr app Git sidebar for staging, stashing and branch switching

*46 projects. Sidebars and lazygit launchers for reviewing diffs, staging, committing, stashing, and switching branches in Herdr.*

| Project | Stars | What it does | VCS & Remotes | Diff Preview | UI & Engine |
|---|--:|---|---|---|---|
| [**XicuM/herdr-smart-git**](https://github.com/XicuM/herdr-smart-git) | 26 | Replaces Changes with a lazygit-style card covering files, worktrees, submodules, conflict links, interactive rebase, bisect, and reflog undo. | — | — | — |
| [**LaiqianDS/herdr-mods**](https://github.com/LaiqianDS/herdr-mods) | 14 | Adds a theme-aware VS Code-style Git sidebar with a commit graph, branch switching, diffs, and a bundled Material Icon Theme file-icons mod. | Stage, commit, branch switch | Diffs (hunk/line unspec.) | Native JS (VS Code UI) |
| [**sangit0/herdr-code-review**](https://github.com/sangit0/herdr-code-review) | 9 | Replaces Changes with a VS Code-style panel adding ↑/↓ push/pull, multibuffer diffs, and inline review comments routed to idle Herdr agents. | Stage, branch; push/pull ↑↓ | Tabbed/split; line comments | Native JS (VS Code UI) |
| [**aBER0724/herdr-git-changes**](https://github.com/aBER0724/herdr-git-changes) | 6 | Replaces Changes with a Zed-style Changes/History panel adding folder checkbox staging, amend, stash, commit graph, and push/pull/publish. | Stage/stash/amend; pull/push | 1/2-col diff in main area | Native JS (Zed UI) |
| [**JeHwanYoo/herdr-git-mods**](https://github.com/JeHwanYoo/herdr-git-mods) | 3 | Opens a ⌘G TypeScript right pane with 5 tabs, Workspaces box, Fetch/Pull/Push/Stash toolbar, interactive rebase, lane graph, and blame. | Stash/rebase+fetch/pull/push | Side-by-side Before/After | Native TS (right pane) |
| [**arvi/herdr-mod-git-in-changes**](https://github.com/arvi/herdr-mod-git-in-changes) | 3 | Replaces Changes with a cmd-shift-g lazygit-keybound sidebar adding hunk staging, commit graph, GitHub/GitLab PRs, and L lazygit launch. | Commit, branch, push, PRs | Side-by-side; hunk staging | Native JS + lazygit (L) |
| [**daniell0gda/surrogo**](https://github.com/daniell0gda/surrogo) | 2 | Replaces Herdr's Changes panel with Git staging, commit amendments and stash controls. | — | — | — |
| [**o101k/herdr-lazygit**](https://github.com/o101k/herdr-lazygit) | 2 | Adds a top-bar Lazygit toggle next to Files/Changes for persistent per-space and remote-space lazygit panels with saved per-space open state. | Full lazygit TUI; TUI sync | Lazygit TUI diff pane | Lazygit CLI (right panel) |
| [**ausema/herdr-changes-diff**](https://github.com/ausema/herdr-changes-diff) | 2 | Replaces the Herdr app Changes panel with an IntelliJ-style Git sidebar and adds a side-by-side Diff tab. Supports checked-file commits, unpushed commit groups, multi-repository folders, and keyboard diff navigation. | — | — | — |
| [**prayogateguh/source-control**](https://github.com/prayogateguh/source-control) | 1 | Opens changed files in an editable side-by-side diff so you can revise them before staging. | — | — | — |

**[All 46 projects →](catalog/03-herdr-app-mods.md#herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)

### Herdr app branch-graph overlays with merge and rebase actions

*15 projects. Herdr panels and overlays for commit or change graphs, diff inspection, and merge, rebase, or history actions.*

| Project | Stars | What it does | History Actions | Diff Inspection | UI Surface |
|---|--:|---|---|---|---|
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 62 | Draws colored branch lanes, a HEAD ring, and a WIP row with revert/reset menus, remote/branch toggles, and Manygit multi-repo switching. | Merge, rebase, cherry-pick | Details drawer & file diff | Focused side panel |
| [**timlu33/herdr-kraken**](https://github.com/timlu33/herdr-kraken) | 4 | Draws a GitKraken-style graph of the focused repository’s commit history. | — | — | — |
| [**TomiXRM/git-grapher**](https://github.com/TomiXRM/git-grapher) | 4 | Plots colored commit lanes with worktree WIP and stash rows, toolbar staging, and commit-message generation for Herdr, Claude Code, and Codex. | Pull, push, stash, commit | Split diff & file history | Tab or split pane |
| [**sonirahul/herdr-git**](https://github.com/sonirahul/herdr-git) | 3 | Adds an interactive Git graph to Herdr and sends selected lines from a diff to a running agent. | — | — | — |
| [**TomatoSoup0126/herdr-merge-tracker**](https://github.com/TomatoSoup0126/herdr-merge-tracker) | 0 | Tracks which release branches contain your commits, matching rebased and cherry-picked changes by patch ID. | — | — | — |
| [**blckfalcon/herdr-gitlog**](https://github.com/blckfalcon/herdr-gitlog) | 0 | Graphs Git branches, remotes and tags beside Files and Changes. | — | — | — |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)

### Herdr app code-review panes with inline comments and threads

*50 projects. Herdr panes show agent diffs, walkthroughs, or outputs with inline comments and threads, then send feedback to agents.*

| Project | Stars | What it does | Review UX | Diff & Scope | Send-Back Flow |
|---|--:|---|---|---|---|
| [**iampedii/herdr-redline**](https://github.com/iampedii/herdr-redline) | 43 | Checks out GitHub PRs and GitLab MRs into worktrees beside an agent pane with pipeline dots, inline comments, PR/MR threads, and AI findings. | Comments, threads, findings | PR/MR diffs (worktree) | Side-by-side pane; Ask AI |
| [**vytasgavelis/herdr-reviewer**](https://github.com/vytasgavelis/herdr-reviewer) | 18 | Replaces Herdr's Changes panel with syntax-colored diffs, folded context, full-file toggle, and four scopes, sending inline drafts to agents. | Line/range/hunk/file drafts | Hunk/full-file; 4 scopes | Builds msg -> send dialog |
| [**jakub-tucek/herdr-annotator**](https://github.com/jakub-tucek/herdr-annotator) | 15 | Reviews local and SSH worktrees in unified or split diffs, sending inline comments, questions, and GitHub PR threads to the source agent. | Comments, GitHub PR threads | Unified & Split; 3 scopes | Review/ask to source agent |
| [**dmazlum/herdr-walkthrough**](https://github.com/dmazlum/herdr-walkthrough) | 14 | Generates ordered diff walkthroughs, Recap blueprints, and Contracts pages via Claude Code or pi CLI, with Codex and OpenCode turn support. | Walkthrough (no comments) | Step-grouped; Last turn | — |
| [**ECaxala/herdr-redpen**](https://github.com/ECaxala/herdr-redpen) | 6 | Collects annotations on agent replies and project files into one numbered message for the agent. | — | — | — |
| [**rgonek/Juhas**](https://github.com/rgonek/Juhas) | 5 | Switches across local and VS Code workspace repos in unified or split view, batching multi-commit line/range/file comments for a selected agent. | Line, range & file drafts | Unified & Split; 3 scopes | Editable/copyable batch msg |
| [**jobace78/herdr-hunk-pane**](https://github.com/jobace78/herdr-hunk-pane) | 4 | Opens an auto-reloading hunk.dev pane for uncommitted multi-repo diffs, sending notes via hunk-pane to Claude Code/Codex for threaded replies. | Hunk pane notes & threads | Uncommitted (hunk.dev) | Notes to repo-adding agent |
| [**Mantiq-com/herdr-commit-review**](https://github.com/Mantiq-com/herdr-commit-review) | 3 | Opens a wide reader pane with Viewed ticks and line threads preserved across rebases, plus a bundled herdr-review CLI for agent replies. | Line threads, Viewed ticks | Branch, commits, working | Batch msg + herdr-review CLI |
| [**momo-gg/herdr-markr**](https://github.com/momo-gg/herdr-markr) | 2 | Attaches comments to selected code, diagrams or agent replies and displays responses below each selection. | — | — | — |
| [**yycholla/herdr-easel-mod**](https://github.com/yycholla/herdr-easel-mod) | 2 | Renders GPUI artifact previews with versions, source view, element marks, drawing, and chat via a Rust helper and gpui-artifacts-mcp server. | Element marks, draw, chat | Artifact versions & source | In-pane chat & MCP socket |
| [**chandrasekharan98/herdr-ez-annotate**](https://github.com/chandrasekharan98/herdr-ez-annotate) | 2 | Shows a pointer bar on terminal output to mark lines as looks good, comment, or delete, saving Annotate sidebar cards to send or copy. | Terminal line tags & cards | — | Compact msg to pane or copy |

**[All 50 projects →](catalog/03-herdr-app-mods.md#herdr-app-code-review-panes-with-inline-comments-and-threads)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-code-review-panes-with-inline-comments-and-threads)

### Herdr app Plannotator, Roborev and plan-review panes

*10 projects. Herdr mods that surface Plannotator reviews, inbox threads, and Roborev job queues in panes beside your agent.*

| Project | Stars | What it does | Bridged Tool | Reviewed Items | Agent Roundtrip |
|---|--:|---|---|---|---|
| [**plannotator/plannotator-tui**](https://github.com/plannotator/plannotator-tui) | 349 | Sends annotated Markdown and diff reviews back to agents in Herdr Core. | — | — | — |
| [**jordyvanvorselen/herdr-architect**](https://github.com/jordyvanvorselen/herdr-architect) | 79 | Displays D2 diagrams from an agent’s Markdown plan alongside open decisions and review comments. | — | — | — |
| [**iuliansafta/herdr-plannotator**](https://github.com/iuliansafta/herdr-plannotator) | 1 | Redirects PLANNOTATOR_BROWSER sessions into a right, down, or tab pane to annotate plans, Markdown, and diffs and send HTTP feedback. | Plannotator CLI & HTTP API | Plans, Markdown, code diffs | HTTP API approve & feedback |
| [**takeaship/herdr-mod-plannotator-thread**](https://github.com/takeaship/herdr-mod-plannotator-thread) | 0 | Opens the current session’s Plannotator Inbox thread from Herdr. | — | — | — |
| [**atayarani/herdr-plannotator-inbox**](https://github.com/atayarani/herdr-plannotator-inbox) | 0 | Polls Plannotator Inbox on 127.0.0.1 every 3s into a side panel (⌘⇧I) with status-bar counts to answer choice/text cards and reply. | Plannotator Inbox 127.0.0.1 | Threads & question cards | Card choices & Inbox reply |

**[All 10 projects →](catalog/03-herdr-app-mods.md#herdr-app-plannotator-roborev-and-plan-review-panes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-plannotator-roborev-and-plan-review-panes)

### Herdr app GitHub and GitLab pull request panels

*61 projects. Panels, status strips, and tabs that track GitHub pull requests and GitLab merge requests with CI, diffs, and actions.*

| Project | Stars | What it does | CI & Checks | Reviews & Diffs | Quick Actions |
|---|--:|---|---|---|---|
| [**jjangsky/herdr-pr-flow**](https://github.com/jjangsky/herdr-pr-flow) | 11 | Tracks GitHub PRs for active Herdr agent and worktree branches via gh with CI, post-merge Actions steps, linked issues, and diff-line comments. | CI + post-merge Actions | Review state, diff comments | Opt. merge, open diff/issue |
| [**ashrodan/ship-it**](https://github.com/ashrodan/ship-it) | 4 | Pins a GitHub status strip under the tab bar with uncommitted and main diffs, commits, review threads, PR filters, and worktree checkout. | Pass/fail/running + detail | Threads, branch/HEAD diffs | Create/merge PR, worktree |
| [**noah4520/herdr-pr-list**](https://github.com/noah4520/herdr-pr-list) | 4 | Adds a read-only GitHub PR panel and tab-bar button via gh CLI for the focused branch PR, 20 open or review PRs, and 2-30 min auto-refresh. | Per-PR checks + conflicts | Review state (read-only) | Open in browser (read-only) |
| [**rafael-adcp/herdr-personal-cockpit**](https://github.com/rafael-adcp/herdr-personal-cockpit) | 4 | Splits cross-repo GitHub PRs into collapsible left and right sidebars with status groups, optional Jira, Kraken Tasks, and Routines. | Build state + CI checks | Unresolved threads, PR size | — |
| [**rem-aster/herdr-gitlab**](https://github.com/rem-aster/herdr-gitlab) | 3 | Connects GitLab MRs, issues, and pipelines in a side panel via glab CLI with job logs, inline approve/merge, diffs, and worktree agent launch. | Pipelines, job logs, retry | Reply/resolve threads, diffs | Worktree+agent, merge, open |
| [**lw396/herdr-plugin-github**](https://github.com/lw396/herdr-plugin-github) | 2 | Opens current-repo GitHub issues and PRs from a side panel into native tabs via per-host gh CLI with file trees, unified diffs, and discussions. | Checks & commit statuses | Discussions, unified diffs | Comment, close, ready, merge |
| [**NikosTsompanides/herdr-pr-reviews**](https://github.com/NikosTsompanides/herdr-pr-reviews) | 2 | Lists GitHub review-requested PRs with a BOTS section, checks PRs and forks into worktrees, and runs Claude Code with custom prompts. | — | +/− line counts only | Worktree+agent, open GitHub |
| [**jeffarese/herdr-prs**](https://github.com/jeffarese/herdr-prs) | 2 | Groups cross-repo GitHub PRs in a right sidebar by CI state with repo tabs, search, status filters, size badges, avatars, and check squares. | CI groups + check squares | Review status + size badges | — |
| [**Srv-02/herdr-ghchecker**](https://github.com/Srv-02/herdr-ghchecker) | 2 | Follows the focused repository’s GitHub issues and pull requests and lets you inspect failure logs and rerun workflows. | — | — | — |
| [**dgmora/herdr-hubboard**](https://github.com/dgmora/herdr-hubboard) | 1 | Groups GitHub pull requests by who needs to act next on a keyboard-driven board accessible from the sidebar. | — | — | — |
| [**omriza/herdr-review**](https://github.com/omriza/herdr-review) | 1 | Starts a Claude review in a new tab using pasted pull request, Jira and design links. | — | — | — |
| [**NazzarenoGiannelli/herdr-roundup**](https://github.com/NazzarenoGiannelli/herdr-roundup) | 1 | Aggregates GitHub PRs and issues for picked users and orgs via gh CLI with 5 status groups, threads, blocking checks, and two-click merge. | Check list + blocker names | Conversation + post comment | Copy, open, update, merge |

**[All 61 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-and-gitlab-pull-request-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-github-and-gitlab-pull-request-panels)

### Herdr app worktree setup and per-worktree helpers

*23 projects. Herdr mods to create and track Git worktrees, copy ignored files, run setup scripts, and launch spaces or agents.*

| Project | Stars | What it does | Worktree UX | Copy & Setup | Launch & Cleanup |
|---|--:|---|---|---|---|
| [**berkedenizbozyigit/conflict-radar**](https://github.com/berkedenizbozyigit/conflict-radar) | 2 | Flags files that could cause merge conflicts between agent worktrees and suggests a merge order. | — | — | — |
| [**BowgartField/herdr-layout-worktree-bootstrap**](https://github.com/BowgartField/herdr-layout-worktree-bootstrap) | 2 | Copies ignored files via .herdr/worktree-copy.list, runs POSIX sh setup and teardown hooks, and gates the first tab with sidebar progress. | Sidebar spinner & progress | .herdr/ copy + setup JSON | Gates tab; teardown hooks |
| [**giusfds/herdr-config**](https://github.com/giusfds/herdr-config) | 1 | Starts agents in new Git worktrees and nests their spaces under each repository. | — | — | — |
| [**saefty/herdr-corgi-worktrees**](https://github.com/saefty/herdr-corgi-worktrees) | 1 | Monitors worktrees in a read-only panel with branch-lane trees, merged-branch flags, and links to spaces, VS Code, Cursor, Zed, or IntelliJ. | Read-only panel (no create) | — | Space/IDE; flags merged |
| [**SentioLabs/herdr-wt**](https://github.com/SentioLabs/herdr-wt) | 1 | Wraps worktrunk in a ⌘⇧G dialog to create, open, and batch-remove local or remote worktrees with path templates and --yes hooks. | ⌘⇧G worktrunk (wt) dialog | wt hooks (auto --yes) | Local/remote; batch remove |
| [**meperdev/herdr-localtrees**](https://github.com/meperdev/herdr-localtrees) | 0 | Shows services, URLs, tasks and a live console for the selected LocalTrees worktree. | — | — | — |
| [**Otard95/herdr-worktrunk**](https://github.com/Otard95/herdr-worktrunk) | 0 | Lists local branches and pull requests in Herdr and creates Git worktrees through Worktrunk. | — | — | — |

**[All 23 projects →](catalog/03-herdr-app-mods.md#herdr-app-worktree-setup-and-per-worktree-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-worktree-setup-and-per-worktree-helpers)

### Herdr app file explorers and Files panel upgrades

*54 projects. Replace or extend the Herdr Files panel with trees, tabs, previews, git marks, SSH transfers, line wrap, and context menus.*

| Project | Stars | What it does | Views & Previews | Git & Context Menu | File Ops & Remote |
|---|--:|---|---|---|---|
| [**hta218/herdr-setup**](https://github.com/hta218/herdr-setup) | 18 | Adds file and folder icons to the Herdr Files panel and bundles a Markdown viewer. | — | — | — |
| [**Srv-02/herdr-filerpro**](https://github.com/Srv-02/herdr-filerpro) | 16 | Follows local or SSH folders in dual trees with FS events, in-place editing, Mac-SSH file transfers, and Markdown/Mermaid/PDF/HTML previews. | 2 trees; MD/Mermaid/PDF/img | M/A/U/D; row & folder menus | Local/SSH transfer & rename |
| [**werlang/herdr-file-editor**](https://github.com/werlang/herdr-file-editor) | 9 | Replaces the Files panel with a tabbed code editor adding minimap, repo search, split panes, and MD/CSV/Excel/SVG/zoomable image previews. | Tabs, split; MD/CSV/XLS/SVG | A/M/D/U; open/pane/ren/del | Rename & delete (no upload) |
| [**treemiddle/herdr-files-tree**](https://github.com/treemiddle/herdr-files-tree) | 5 | Displays the focused project as an IntelliJ-style tree with Gradle modules and distinct colors for source and test folders. | — | — | — |
| [**vladimiryakimenko/herdr-files-transfer**](https://github.com/vladimiryakimenko/herdr-files-transfer) | 4 | Replaces the Files panel with 1,184 Material icons, scp downloads, Finder drag/Cmd+V uploads, MD/image previews, and Trash/SSH delete menus. | In-panel MD & img previews | No git; file/transfer menu | SSH scp dl, drag/Cmd+V up |
| [**chenweil/herdr-along**](https://github.com/chenweil/herdr-along) | 4 | Adds abs/rel/bare path-copy menus to Files/Changes and a herdr-core Machines dialog, as standalone mods or a layout with floating controls. | Float split/zoom (layout) | Copy abs/rel/bare name menu | Path copy; Machines toggle |
| [**JeongSoonMin/herdr-files-editor**](https://github.com/JeongSoonMin/herdr-files-editor) | 3 | Adds inline text editing and image previews to a file tree with Git status markers. | — | — | — |
| [**samucars/herdr-files-plus**](https://github.com/samucars/herdr-files-plus) | 3 | Adds drag-and-drop file management, tabbed editing and local or SSH content search to the Herdr Files panel. | — | — | — |
| [**amirhmoradi/herdr-file-transfer**](https://github.com/amirhmoradi/herdr-file-transfer) | 2 | Adds upload and download controls to the file tree for the active local or remote terminal. | — | — | — |
| [**Sooodx/herdr-file-md**](https://github.com/Sooodx/herdr-file-md) | 1 | Adds Markdown previews with offline Mermaid diagrams and local images to a searchable, read-only Files panel. | — | — | — |
| [**younesehb/herdr-explorer**](https://github.com/younesehb/herdr-explorer) | 1 | Pairs a remote SSH file tree with a local one so you can copy files between machines. | — | — | — |

**[All 54 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-explorers-and-files-panel-upgrades)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-file-explorers-and-files-panel-upgrades)

### Herdr app Markdown readers and file previewers

*59 projects. Panes, panels, and overlays that render Markdown, PDFs, images, HTML, and agent artifacts in Herdr.*

| Project | Stars | What it does | File Types | Live Reload | Open & Links |
|---|--:|---|---|---|---|
| [**ryanthedev/herdr-md**](https://github.com/ryanthedev/herdr-md) | 22 | Displays Markdown in a Herdr pane with MathJax, Mermaid diagrams, gutter change marks, vim navigation, and a Telescope-style file picker. | MD, inline images | Yes (glides to edit) | .md links open in place |
| [**jgrecoarroyo/herdr-markdown**](https://github.com/jgrecoarroyo/herdr-markdown) | 7 | Routes Cmd-clicked .md paths into a split viewer pane with a local/remote terminal path picker, code copy buttons, and Source/Preview toggle. | MD, images | Yes (reloads on edit) | Cmd-click .md; web->browser |
| [**gsydler/herdr-cria · file-preview**](https://github.com/gsydler/herdr-cria/tree/main/file-preview) | 7 | Previews Markdown, PDFs, SVGs, images, CSV/TSV tables, JSON trees, and code read-only in a tab or split with Back history and $EDITOR handoff. | MD, PDF, Img/SVG, CSV, JSON | Yes (on disk change) | Local in-pane; web->browser |
| [**markaljhon/herdr-inline-images**](https://github.com/markaljhon/herdr-inline-images) | 2 | Displays images beneath Claude Code replies and opens a full-size view when you click the filename. | — | — | — |
| [**ohneda/herdr-markdown-browser**](https://github.com/ohneda/herdr-markdown-browser) | 2 | Browses repo .md/.mdx files in a docked or top-bar panel across local and remote Herdr machines, stripping front matter and MDX imports. | MD (.md/.mdx/.markdown) | Yes (reloads on change) | Panel click -> preview pane |
| [**kissmikijr/herdr-markdown-reader**](https://github.com/kissmikijr/herdr-markdown-reader) | 2 | Launches Markdown in a 920 px dialog, tab, or split pane via 2 mods with a file tree, 50-result search, and drag-or-paste loading. | MD | Yes (live refresh) | Drop/paste path; tree/search |
| [**giacolees/herdr-reader**](https://github.com/giacolees/herdr-reader) | 2 | Opens selectable Markdown in a TextView split pane, rendering images and Mermaid via Node.js 22+ with source editing and explicit save. | MD (.md/.markdown), Img | Yes (3s auto + manual) | Drop/path; optional Files |
| [**sahksas/herdr-image-view**](https://github.com/sahksas/herdr-image-view) | 2 | Shows clicked or Ctrl+clicked local and SSH images (via hc exec) in a dimmed overlay with claude-show-image Open links for Claude Code. | Images | — | Click/Ctrl+click -> overlay |
| [**shelmecha/herdr-markdown-viewer**](https://github.com/shelmecha/herdr-markdown-viewer) | 1 | Displays Markdown beside code in Herdr and switches between rendered previews and source editing. | — | — | — |
| [**vampik33/herdr-html-preview**](https://github.com/vampik33/herdr-html-preview) | 1 | Previews HTML as rendered pages, source code or headless Chrome snapshots. | — | — | — |
| [**jmoyers/herdr-artifacts**](https://github.com/jmoyers/herdr-artifacts) | 1 | Lists claude.ai artifacts and agent links from Claude Code conversations or spaces in a searchable Artifacts panel beside Files and Changes. | — | — | Click row -> artifact/link |
| [**TanviirDev/herdr-preview**](https://github.com/TanviirDev/herdr-preview) | 1 | Adds a Preview panel beside Files and Changes for cross-platform Markdown and interactive HTML or localhost pages in a macOS WebKit view. | MD, HTML, localhost web | Yes (MD reloads on save) | Panel; Cmd-click .md (macOS) |

**[All 59 projects →](catalog/03-herdr-app-mods.md#herdr-app-markdown-readers-and-file-previewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-markdown-readers-and-file-previewers)

### Herdr app file and content search dialogs

*11 projects. Fuzzy and ripgrep dialogs that search the active terminal folder, preview hits, and open matches in editors or panes.*

| Project | Stars | What it does | Search Modes | Fuzzy & Preview | Open Target |
|---|--:|---|---|---|---|
| [**napalmpapalam/herdr-find-in-files**](https://github.com/napalmpapalam/herdr-find-in-files) | 2 | Queries the active git root or folder with ripgrep, regex/glob toggles, and VS Code ±5-line previews, opening $EDITOR in a right split. | Ripgrep: literal/regex/glob | No fuzzy; colored ±5 lines | $EDITOR in right split |
| [**Mantiq-com/herdr-telescope**](https://github.com/Mantiq-com/herdr-telescope) | 2 | Searches filenames and ripgrep hits via fzf, exact, or regex, previews code, PDF, media, and hex, and opens 6 CLI editors, Zed, or VS Code. | Filename & ripgrep content | Fuzzy; code/media/PDF/hex | CLI pane or Zed / VS Code |
| [**ryderstorm/herdr-global-search**](https://github.com/ryderstorm/herdr-global-search) | 1 | Searches recent terminal output across local spaces, tabs and panes and jumps to matching lines. | — | — | — |
| [**arjunmahishi/herdr-file-picker**](https://github.com/arjunmahishi/herdr-file-picker) | 1 | Invokes fzf on Cmd+O in the active folder with your config and runs file-picker.json {file} key maps in an auto-closing split or popup. | Filename search via fzf | User fzf fuzzy & previews | Command in split or popup |
| [**ReidenXerx/herdr-quick-open**](https://github.com/ReidenXerx/herdr-quick-open) | 1 | Finds local or remote files by fuzzy search and inserts paths into agent terminals or opens files for editing. | — | — | — |

**[All 11 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-and-content-search-dialogs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-file-and-content-search-dialogs)

### Herdr app editors and open-in-editor actions

*30 projects. Herdr mods that embed an editor pane, target Neovim panes, or open folders and files in external editors and apps.*

| Project | Stars | What it does | Mode | Editors | Trigger |
|---|--:|---|---|---|---|
| [**CacaoRick/herdr-open-vscode**](https://github.com/CacaoRick/herdr-open-vscode) | 7 | Opens the focused terminal folder in VS Code (local, Remote-SSH, SSH WSL) via cmd-g/ctrl-shift-g, + menu, or CLI with no persistent panel. | Open-In External | VS Code (local, SSH, WSL) | Shortcut, + menu, CLI |
| [**ReidenXerx/herdr-editor**](https://github.com/ReidenXerx/herdr-editor) | 6 | Adds editor and files-editor mods for tabbed editing with conflict-safe saves, syntax highlight, formatters, Markdown preview, and open-in. | Embedded + Open-In | Built-in, VS Code/Zed/etc. | Files click, ⌘Enter, ⌃G |
| [**mcnaveen/herdr-vscode**](https://github.com/mcnaveen/herdr-vscode) | 3 | Opens VS Code inside a Herdr tab through terminal-code with an optional keyboard shortcut. | — | — | — |
| [**tomislavpet/herdr-files-open-with**](https://github.com/tomislavpet/herdr-files-open-with) | 2 | Extends the macOS Files panel with a right-click Open With menu (VS Code, Preview, Quick Look, Finder, Copy path) and items.js custom apps. | Open-In External | VS Code, Preview, custom | Files right-click menu |
| [**underdmpd/herdr-markdown-editor**](https://github.com/underdmpd/herdr-markdown-editor) | 1 | Opens terminal file paths in a split editor with live Markdown and image previews across local, WSL and SSH sessions. | — | — | — |
| [**XEric7/herdr-vscode-bridge**](https://github.com/XEric7/herdr-vscode-bridge) | 1 | Opens terminal folders or clicked file:line:col links in VS Code (Windows, WSL2 wsl+, Remote-SSH) via status button, Ctrl+Shift+G, or palette. | Open-In External | VS Code (local, WSL2, SSH) | Button, Ctrl+Shift+G, link |
| [**nsudhanva/herdr-zed**](https://github.com/nsudhanva/herdr-zed) | 1 | Adds a Zed button next to Files and Changes in the Herdr app tab bar that opens the active space's repository in Zed. | — | — | — |
| [**EduardoBllc/herdr-env-editor**](https://github.com/EduardoBllc/herdr-env-editor) | 0 | Turns a project’s .env.example into an editable form with help text from each variable’s comment. | — | — | — |

**[All 30 projects →](catalog/03-herdr-app-mods.md#herdr-app-editors-and-open-in-editor-actions)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-editors-and-open-in-editor-actions)

### Herdr app note-taking panes and scratchpads

*27 projects. Note-taking mods add Obsidian vaults, Markdown folder editors, scoped scratchpads, and agent reading lists to Herdr.*

| Project | Stars | What it does | Scope & Storage | Key Features | Send to Agent |
|---|--:|---|---|---|---|
| [**anderssonq/herdsidian**](https://github.com/anderssonq/herdsidian) | 6 | Browses and edits Obsidian Markdown in a glass Notes sidebar with a local graph, linked notes, and @path prompt insertion (Claude Code, Codex). | Obsidian vault | Local graph, linked notes | Yes (@paths to prompt) |
| [**vrwolf1004/herdr-obsidian**](https://github.com/vrwolf1004/herdr-obsidian) | 2 | Opens an Obsidian vault in Herdr so you can search and edit Markdown notes in place. | — | — | — |
| [**dmkelly/herdr-project-notes**](https://github.com/dmkelly/herdr-project-notes) | 1 | Switches the Markdown notes panel to the current space’s own note, including separate notes for worktrees. | — | — | — |
| [**rgonek/Sakwa**](https://github.com/rgonek/Sakwa) | 1 | Saves Markdown notes per tab, per space, and globally as you type, with checklists, detached tabs or panes, All notes search, and Send to agent. | Per-tab, space, global | Checklists, All notes search | Yes (Send to agent) |
| [**pbleisch/herdr-reading-list**](https://github.com/pbleisch/herdr-reading-list) | 1 | Collects agent-submitted files and URLs with notes via rl add, previewing Markdown, HTML, PDF, media, glTF, and code with search and Quick Look. | — | In-file search, Quick Look | No (agent adds via rl) |
| [**Artunn/notepad**](https://github.com/Artunn/notepad) | 1 | Edits ~/Notes .md files in Apple Notes-style folders with .Trash, checklists, and live reload, running selections or full notes in Claude Code. | Global (~/Notes tree) | Folders, checklists, trash | Yes (selection / full note) |
| [**edusu/notion-herdr**](https://github.com/edusu/notion-herdr) | 0 | Links each space to a Notion page you can edit as blocks or Markdown beside your terminal. | — | — | — |
| [**victorhsb/herdr-ai-memory**](https://github.com/victorhsb/herdr-ai-memory) | 0 | Shows saved decisions and handoffs for the focused project and lets you reference an item in an agent prompt. | — | — | — |

**[All 27 projects →](catalog/03-herdr-app-mods.md#herdr-app-note-taking-panes-and-scratchpads)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-note-taking-panes-and-scratchpads)

### Herdr app embedded browsers and window viewers

*22 projects. Mods that embed Chromium, terminal browsers, or live agent-browser sessions inside Herdr panes, tabs, and overlays.*

| Project | Stars | What it does | Browser / Target | Placement & UI | Agent Integration |
|---|--:|---|---|---|---|
| [**DeevsDeevs/deevs-herdr-kit**](https://github.com/DeevsDeevs/deevs-herdr-kit) | 8 | Bundles 4 Herdr mods (agent-browser, agent-files, agent-images, agent-tower) to watch/take over local/remote sessions and copy zoomed images. | Live agent-browser views | 1 multi-host window; zoom | Watch/take over sessions |
| [**Abrahamism/herdr-browser**](https://github.com/Abrahamism/herdr-browser) | 7 | Launches an isolated Chromium window (Brave default) for CDP automation, screenshots, and HAR 1.2, plus a read-only browser-tabs Herdr panel. | Chromium / Brave (CDP) | Own window; tab list panel | CDP clicks/typing/shots |
| [**irrg/herd-me-closer-tiny-browser**](https://github.com/irrg/herd-me-closer-tiny-browser) | 3 | Opens web links from the terminal in a small floating browser when you Command-click them. | — | — | — |
| [**Stormxftw/herdr-webtab**](https://github.com/Stormxftw/herdr-webtab) | 3 | Renders Chromium/Chrome/Brave/Edge in a GPUI tab with console/HTTP strip, observe-only toggle, and CDP/MCP for Claude Code, Codex, and Pi. | Chromium/Chrome/Brave/Edge | GPUI tab; tab + URL/nav bar | CDP + MCP (Claude/Codex/Pi) |
| [**hastella/herdr-live-browser**](https://github.com/hastella/herdr-live-browser) | 2 | Embeds Chromium in a Windows pane to test desktop and phone views side by side. | — | — | — |
| [**vedovato/terminal-browser-qa-walk**](https://github.com/vedovato/terminal-browser-qa-walk) | 2 | Opens terminal-browser in a right/bottom split, tab, or float via a saved-state URL popup, exposing herdr-app do and CLI snapshot commands. | terminal-browser | Popup URL; split/tab/float | herdr-app do + CLI snapshot |
| [**NebulaTris/herdr-pixel-browser**](https://github.com/NebulaTris/herdr-pixel-browser) | 1 | Opens terminal links in an embedded browser where you can point out page elements to agents. | — | — | — |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-embedded-browsers-and-window-viewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-embedded-browsers-and-window-viewers)

### Herdr app diagram, drawing and generated-UI panes

*29 projects. Render Mermaid flowcharts, codebase maps, shared whiteboards, and agent-built UI inside Herdr app panes.*

| Project | Stars | What it does | Visual Type | Editing & Export | Agents |
|---|--:|---|---|---|---|
| [**chappse6/herdr-blueprint-app**](https://github.com/chappse6/herdr-blueprint-app) | 27 | Draws agent Mermaid flowcharts linked to file lines with yellow/check step states, sending clicked-box notes back via the E key. | Mermaid flowcharts | Read-only; E-notes to agent | Claude, Codex, Gemini, +2 |
| [**lukachi/openGPUI**](https://github.com/lukachi/openGPUI) | 4 | Renders 86 native gpui-kit components and 6 diagram types from streaming OpenUI Lang files, sending JSON form/button events via hc or CLI. | OpenUI UI, charts, diagrams | Forms/clicks -> JSON events | Codex, omp |
| [**exolottl/herdr-lens**](https://github.com/exolottl/herdr-lens) | 2 | Maps code architecture and shows branch changes as a function graph. | — | — | — |
| [**MarcozVD/herdr-pizarra**](https://github.com/MarcozVD/herdr-pizarra) | 2 | Adds a shared whiteboard across Herdr app, TUI, and Claude Code that syncs ~1s agent drawings and sends PNG, scene JSON, and edit diffs. | Shared whiteboard | Full draw; PNG, JSON & diff | Claude Code, Herdr agents |
| [**petertornstrand/herdr-app-diagrams**](https://github.com/petertornstrand/herdr-app-diagrams) | 2 | Draws Mermaid flowcharts prompted via + with pan, zoom, and macOS PNG export, routing edit-mode (e) box notes to update code or plans. | Mermaid flowcharts (subset) | Read-only; notes, macOS PNG | Claude Code |
| [**julio-rocketchat/Contour**](https://github.com/julio-rocketchat/Contour) | 1 | Keeps a D2 drawing beside the terminal across tab switches and lets you edit the diagram visually. | — | — | — |
| [**zengjie/herdr-floorplan**](https://github.com/zengjie/herdr-floorplan) | 1 | Generates and explores native GPUI codebase maps in floorplan/graph.json via Codex CLI with endpoint cards, call paths, and HTML export. | Codebase architecture maps | Explore/edit; HTML & Codex | Codex |
| [**cheahhl814/sidecard**](https://github.com/cheahhl814/sidecard) | 0 | Lets agents collect answers in forms and present results as charts or maps beside the terminal. | — | — | — |

**[All 29 projects →](catalog/03-herdr-app-mods.md#herdr-app-diagram-drawing-and-generated-ui-panes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-diagram-drawing-and-generated-ui-panes)

### Herdr app copy, quote, selection and dictation helpers

*51 projects. Herdr mods that copy terminal text, edit multi-line prompts, sync pane typing, dictate speech, or read agent replies.*

| Project | Stars | What it does | Mode & Engine | Default Shortcut | OS & Privacy |
|---|--:|---|---|---|---|
| [**blakesteve/herdr-kessel**](https://github.com/blakesteve/herdr-kessel) | 4 | Turns an agent’s handoff into a notification with a copy button for each command. | — | — | — |
| [**korolr/herdr-prompt-editor**](https://github.com/korolr/herdr-prompt-editor) | 4 | Replaces the external $VISUAL editor for Claude Code, Codex, and Pi with a docked multi-line pane editor keeping unsent drafts and undo/redo. | Multi-line prompt editor | Ctrl+G / Enter / Esc | Local only (no network) |
| [**willfish/herdr-copy-mode**](https://github.com/willfish/herdr-copy-mode) | 4 | Adds tmux-style Vim keyboard selection and copy mode directly inside the active Herdr app terminal pane, including scrollback navigation and text objects for words, lines, URLs, and agent resume commands. | — | — | — |
| [**dafrick/herdr-voice**](https://github.com/dafrick/herdr-voice) | 2 | Transcribes speech locally on Linux so you can dictate prompts to agents in Herdr. | — | — | — |
| [**jspoynor/herdr-copy-on-select**](https://github.com/jspoynor/herdr-copy-on-select) | 2 | Copies terminal text to the clipboard on mouse release with double-click word, triple-click line selection, and a Copied notification. | Copy on select | Mouse release (2x/3x click) | — |
| [**wangsoft/herdr-copy-as**](https://github.com/wangsoft/herdr-copy-as) | 1 | Copies terminal selections as Markdown or HTML while preserving lists, headings and tables drawn with box characters. | — | — | — |
| [**ryderstorm/herdr-pane-reference**](https://github.com/ryderstorm/herdr-pane-reference) | 1 | Copies a neighboring pane’s ID and terminal ID from a visual picker without disturbing your draft. | — | — | — |
| [**ohneda/herdr-sync-panes**](https://github.com/ohneda/herdr-sync-panes) | 1 | Broadcasts keystrokes and Cmd-V paste across all tab terminals via a Sync pill that pauses on pane click or stops on tab switch. | Tab broadcast (Python 3) | ctrl-t e (toggle), ctrl-t a | Tried macOS (Win/Lin); local |
| [**saefty/herdr-corgi-dictate**](https://github.com/saefty/herdr-corgi-dictate) | 1 | Records speech with ffmpeg, transcribes locally via parakeet-mlx, pastes single-line text without Enter, and restores previous clipboard. | Dictation: parakeet-mlx | Cmd+Shift+M (toggle) | macOS only; 100% local |
| [**RoverWillemars/Herdr-Voice-Agent**](https://github.com/RoverWillemars/Herdr-Voice-Agent) | 1 | Reads Claude Code replies aloud in a floating banner with Piper TTS, optionally summarizes via Claude Haiku, and dictates prompts locally. | Piper TTS + STT (+Haiku) | Talk / Send / Read selection | Linux; local except Haiku |
| [**apkaisaw/herdr-rich-input**](https://github.com/apkaisaw/herdr-rich-input) | 1 | Adds a multiline prompt composer with image previews and file attachments to agent panes in the Herdr T3 layout on macOS. Transfers pasted screenshots and local files to remote herdr-core spaces over the existing Herdr connection. | — | — | — |

**[All 51 projects →](catalog/03-herdr-app-mods.md#herdr-app-copy-quote-selection-and-dictation-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-copy-quote-selection-and-dictation-helpers)

### Herdr app Linear issue panels

*15 projects. Herdr panels, boards, and overlays to browse, filter, and edit Linear issues and launch coding agents on them.*

| Project | Stars | What it does | Issue Actions | Agent & Worktree | UI Placement |
|---|--:|---|---|---|---|
| [**solveitag/herdr-ops-desktop**](https://github.com/solveitag/herdr-ops-desktop) | 14 | Places a Linear board above the terminal alongside GitHub checks and live Claude Code and Codex assignments. | — | — | — |
| [**dantech99/herdr-linear**](https://github.com/dantech99/herdr-linear) | 3 | Ships 2 mods to filter assigned Linear issues by state or ID via personal API key and run Claude Code, Codex, OpenCode, or Pi in worktrees. | List, filter, open URL | 4 agents + git worktree | Popup/panel (ctrl-shift-y) |
| [**jdbsevilla30/crewdesk**](https://github.com/jdbsevilla30/crewdesk) | 1 | Places a Linear board beside the terminal and starts a coding agent when you accept a ticket. | — | — | — |
| [**jenthous/herdr-app-linear**](https://github.com/jenthous/herdr-app-linear) | 1 | Displays Linear issues via API key with token search, filter presets, GitHub PR status, images, threaded comments, and 1-key tab launch. | List, search, comment/react | 1-key new-tab launch | 980px overlay (cmd-i) |
| [**nu0ma/herdr-linear-board**](https://github.com/nu0ma/herdr-linear-board) | 1 | Fetches Linear issues via claude -p and Linear MCP without an API key into a cached Kanban board with project filters and live agent status. | Kanban board, filter, open | Claude Code + git worktree | 94%x90% popup (ctrl-shift-y) |
| [**MujiDipto/herdr-agent-dashboard**](https://github.com/MujiDipto/herdr-agent-dashboard) | 0 | Pairs Claude Code and Codex in a ticket workspace with a Linear board. | — | — | — |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-linear-issue-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-linear-issue-panels)

### Herdr app GitHub, Jira and self-hosted issue panels

*38 projects. Panels that surface GitHub, GitLab, Jira, Fizzy, Codebase HQ, and Tuix issues in Herdr and start agents on tickets.*

| Project | Stars | What it does | Trackers | Ticket Actions | Start Agent |
|---|--:|---|---|---|---|
| [**jankeesvw/herdr-issues**](https://github.com/jankeesvw/herdr-issues) | 19 | Adds a gh CLI side panel pinning terminal-mentioned GitHub issues first, with a timeline to comment, label, self-assign, and close. | GitHub | Comment, assign, close | — |
| [**greenflagged/herdr-forge**](https://github.com/greenflagged/herdr-forge) | 13 | Displays GitHub and self-hosted GitLab issues, PRs/MRs, pipelines, and charts via ctrl-shift-f or pane, with merge and triage-agent buttons. | GitHub, self-hosted GitLab | Edit issues, merge PRs/MRs | Issue/PR/MR + triage agent |
| [**demirelio/herdr-fizzy**](https://github.com/demirelio/herdr-fizzy) | 3 | Embeds Fizzy Board, Mine, Inbox, and Pins views via fizzy CLI to create, move, and comment on cards and insert card refs into Claude Code. | Fizzy | Create, move, tag, comment | Inserts card ref (manual) |
| [**dfunq/herdr-mods**](https://github.com/dfunq/herdr-mods) | 2 | Sends Jira and GitHub items from a Herdr panel to coding agents. | — | — | — |
| [**sockiplastsmurfen/herdr-codebasehq**](https://github.com/sockiplastsmurfen/herdr-codebasehq) | 2 | Connects Codebase HQ via git remote to list tickets, drag Kanban cards, view linked commits, create or edit tickets, and launch agents. | Codebase HQ | Create, reply, edit, Kanban | Starts coding agent |
| [**rammicz/herdr-github-kanban**](https://github.com/rammicz/herdr-github-kanban) | 1 | Groups the current repository’s GitHub issues into Kanban columns based on status labels. | — | — | — |
| [**hilmimuktitama/herdr-app-jira-peek**](https://github.com/hilmimuktitama/herdr-app-jira-peek) | 1 | Watches the focused terminal for allowlisted Jira keys and displays strictly read-only issue details in a Rust-backed JS/GPUI panel. | Jira | Read-only | No (read-only) |
| [**mbaljeetsingh/herdr-tasks**](https://github.com/mbaljeetsingh/herdr-tasks) | 1 | Lists GitHub Projects cards via gh CLI, moves cards, spawns git worktrees for Claude Code or Codex, and runs a What's next? planning agent. | GitHub Projects | Move to Todo / In Progress | Worktree + Claude/Codex |
| [**Bjorn-Pettersson/herdr-project-map**](https://github.com/Bjorn-Pettersson/herdr-project-map) | 0 | Maps GitHub milestones and issues beside review requests you can approve or return to Claude. | — | — | — |

**[All 38 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-jira-and-self-hosted-issue-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-github-jira-and-self-hosted-issue-panels)

### Herdr app spec, plan-file and ticket-file panels

*29 projects. Herdr panels display and act on repo specs, plans, and file-based tickets such as OpenSpec, Concord, kata, and Wayfinder.*

| Project | Stars | What it does | Spec Format | Read / Edit | Agent Handoff |
|---|--:|---|---|---|---|
| [**MomoChenisMe/speclink**](https://github.com/MomoChenisMe/speclink) | 36 | Adds Rust Speclink mods to track MD/YAML specs, discussions, and review stamps, launch agents in worktrees, and run 1-click verify or archive. | Speclink (MD + YAML) | Track + verify/archive | Worktree launch (5 agents) |
| [**yacoubb/herdr-app-mods**](https://github.com/yacoubb/herdr-app-mods) | 8 | Graphs read-only Wayfinder Markdown maps and tickets from a fixed ROOT dir, starting them in Claude Code tabs or opening notes in Obsidian. | Wayfinder Markdown | Read-only (skill edits) | 1-click Claude Code tab |
| [**AshMcConnell/herdr-openspec**](https://github.com/AshMcConnell/herdr-openspec) | 5 | Lists OpenSpec changes across repos and worktrees with a Tokyo Night viewer, clickable tasks.md checkboxes, archiving, and 5 AI commands. | OpenSpec Markdown | Tick tasks.md + archive | 5 AI cmds + /opsx-propose |
| [**koscoder/herdr-powertrack**](https://github.com/koscoder/herdr-powertrack) | 1 | Links Superpowers specs to active Claude Code sessions so you can jump from a plan to its Herdr terminal. | — | — | — |
| [**ancsingabor/specforge.nvim**](https://github.com/ancsingabor/specforge.nvim) | 1 | Opens the SpecForge Neovim dashboard in a pane to track Spec Kit features and their agents across repositories. | — | — | — |
| [**tvq/herdr-vademecum**](https://github.com/tvq/herdr-vademecum) | 1 | Displays the active project’s Vademecum specification in a Herdr side panel. | — | — | — |
| [**ank-corp/ank-herdr**](https://github.com/ank-corp/ank-herdr) | 1 | Adds an ank layout and side panel to the Herdr app showing open tasks, blocked-by trees, ratification queues, and folder constraints for the focused repository. Lets you start an agent on claimable tasks and accept proposed ADRs or specs. | — | — | — |
| [**sergigp/openspec-reader**](https://github.com/sergigp/openspec-reader) | 1 | Displays local or remote OpenSpec files read-only and sends your review comments back to the agent. | — | — | — |

**[All 29 projects →](catalog/03-herdr-app-mods.md#herdr-app-spec-plan-file-and-ticket-file-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-spec-plan-file-and-ticket-file-panels)

### Herdr app project task boards and to-do lists

*50 projects. Manage project tasks in Kanban boards, Markdown to-do lists, and agent panels with status tracking and agent handoffs.*

| Project | Stars | What it does | Board Type | Storage | Agent Handoff |
|---|--:|---|---|---|---|
| [**Shuffzord/RoadRaven**](https://github.com/Shuffzord/RoadRaven) | 12 | Shows RoadRaven tasks beside their assigned agents and lets you mark pending checks as passed or failed. | — | — | — |
| [**imaknas/brunna · integrations/herdr**](https://github.com/imaknas/brunna/tree/main/integrations/herdr) | 3 | Surfaces cross-project owner questions, to-dos, agent mail counts, and brunna scheduler health in a 320px panel with toast alerts. | Cross-project To-Do panel | Local brunna state | — |
| [**Jassy930/docket**](https://github.com/Jassy930/docket) | 2 | Keeps Markdown tasks in a sidebar where you can assign work to agents and accept their results. | — | — | — |
| [**asvdev-tech/herdr-tq**](https://github.com/asvdev-tech/herdr-tq) | 2 | Tracks task stages in Herdr and advances cards as agents finish work. | — | — | — |
| [**karun012/herdr-mod-kata-todo**](https://github.com/karun012/herdr-mod-kata-todo) | 2 | Shares tasks by checkout or folder and creates kata issues without duplicates when configured. | — | — | — |
| [**PickleBoxer/herdr-mods**](https://github.com/PickleBoxer/herdr-mods) | 1 | Shows agent task steps and review notes across worktrees and lets you schedule Claude Code runs. | — | — | — |
| [**nudo-app/herdr-nudo**](https://github.com/nudo-app/herdr-nudo) | 1 | Docks the nudo task list beside the active tab and adds a button to hide it. | — | — | — |
| [**mateusfl/herdr-canvas**](https://github.com/mateusfl/herdr-canvas) | 1 | Maps task dependencies and recurring workflows on a two-dimensional canvas. | — | — | — |
| [**mondayrunner/herdr-trello**](https://github.com/mondayrunner/herdr-trello) | 1 | Displays Trello cards beside your terminals in a dedicated desktop panel. | — | — | — |
| [**lealdacunha/herdr-md-tasks**](https://github.com/lealdacunha/herdr-md-tasks) | 1 | Scans a Markdown vault with ripgrep into an 820px vim dialog by due date to toggle, schedule, add p0–p4 tasks, and open lines in Neovim. | To-Do list (date-grouped) | Local Markdown vault | No (opens line in Neovim) |
| [**singlewind/herdr-flow**](https://github.com/singlewind/herdr-flow) | 0 | Groups spaces and agents by task and displays related tickets, pull requests and documents in a separate panel. | — | — | — |

**[All 50 projects →](catalog/03-herdr-app-mods.md#herdr-app-project-task-boards-and-to-do-lists)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-project-task-boards-and-to-do-lists)

### Herdr app Kanban and drag-and-drop task panels

*24 projects. Task boards with Kanban columns or cards you can drag between stages.*

| Project | Stars | What it does |
|---|--:|---|
| [**mjanjic01/herdr-kelpie**](https://github.com/mjanjic01/herdr-kelpie) | 11 | Tracks 5-column repo/worktree Kanban boards with dependencies, handing tasks to agent teams via a local Mac engine that outlives Herdr. |
| [**softspike-io/kanbaa**](https://github.com/softspike-io/kanbaa) | 5 | Renders a 5-status Kanban board in a layout column from repo to-do/*.md files, with Agent/Model fields and new-tab agent launch. |
| [**Srv-02/herdr-hermeskanban**](https://github.com/Srv-02/herdr-hermeskanban) | 4 | Follows the focused pane's machine in a live Hermes Kanban right panel and overlay to filter, create, assign, comment, and unblock tasks. |
| [**augustocdias/herdr-hermes-shepherd**](https://github.com/augustocdias/herdr-hermes-shepherd) | 2 | Shows a live Hermes kanban board in a Herdr app tab, where you can read task history, edit descriptions, comment, create tasks and run Hermes task actions. An optional layout panel keeps the Hermes coordinator beside every tab. |
| [**shuguangnet/herdr-slate**](https://github.com/shuguangnet/herdr-slate) | 1 | Adds a persistent four-column Kanban board with sticky notes beside the Spaces and Agents sidebar. |
| [**YOIMIYA66/herdr-kanban**](https://github.com/YOIMIYA66/herdr-kanban) | 1 | Pairs a Kanban board with stacked terminals and checks task dependencies for cycles. |
| [**duartecaldascardoso/caldas-stack**](https://github.com/duartecaldascardoso/caldas-stack) | 1 | Runs a keyboard-driven 5-column Markdown Kanban tab (⌘⇧K) to spawn worktree agents, link PRs, and send snappy-diff review comments. |

**[All 24 projects →](catalog/03-herdr-app-mods.md#herdr-app-kanban-and-drag-and-drop-task-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-kanban-and-drag-and-drop-task-panels)

### Herdr app deployment, CI and monitoring panels

*18 projects. Panels and alerts tracking cloud deploys, CI pipelines, n8n workflows, databases, and Sentry issues.*

| Project | Stars | What it does | Services | Actions & Agent | UI Placement |
|---|--:|---|---|---|---|
| [**SaifHarding/herdr-cloudflare**](https://github.com/SaifHarding/herdr-cloudflare) | 35 | Monitors Cloudflare Pages and Workers via wrangler configs and Pages repos, showing header status dots, a deploys popup, and failure alerts. | Cloudflare Pages & Workers | Read-only (no redeploy) | Header icon + popup |
| [**SaifHarding/herdr-flowdeck**](https://github.com/SaifHarding/herdr-flowdeck) | 4 | Draws n8n workflows as zoomable live graphs with run replay, grouped failure toasts, and streaming Claude Code debugging across blamed nodes. | n8n workflows | Read-only; Ask Claude | Full pane/tab + Claude dock |
| [**shoobah/herdr-vercel**](https://github.com/shoobah/herdr-vercel) | 1 | Shows Vercel deployments in a Herdr app popup, with details and build logs, and lets you redeploy, promote or cancel one. Starts an agent on a failed build with one key. | — | — | — |
| [**jpisgeek/swamp-herdr-extensions**](https://github.com/jpisgeek/swamp-herdr-extensions) | 1 | Bundles a Herdr app layout, theme, seven mods, and a Swamp CLI extension installer for monitoring Swamp runs, confirming approvals, and launching quick runs inside the Herdr app. | — | — | — |
| [**jwarykowski/herdr-sentry-panel**](https://github.com/jwarykowski/herdr-sentry-panel) | 0 | Reads the focused repository’s Sentry configuration to show crash-free sessions and errors since each deployment. | — | — | — |
| [**teristam/herdr-dagu-sidebar**](https://github.com/teristam/herdr-dagu-sidebar) | 0 | Shows Dagu workflow schedules and recent results beside the terminal and asks for confirmation before starting runs. | — | — | — |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-deployment-ci-and-monitoring-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-deployment-ci-and-monitoring-panels)

### Herdr app container, database and cloud browsers

*32 projects. Panels and mods to inspect and control Docker containers, sandboxes, Orbit runtimes, Postgres, and ClickHouse.*

| Project | Stars | What it does | Targets | Controls | Access Mode |
|---|--:|---|---|---|---|
| [**AlexJoom/herdr-db-explorer**](https://github.com/AlexJoom/herdr-db-explorer) | 4 | Queries MySQL, MariaDB and PostgreSQL in Docker or DDEV with read-only defaults and interactive schema diagrams. | — | — | — |
| [**iankressin/herdr-postgres-notebook**](https://github.com/iankressin/herdr-postgres-notebook) | 3 | Adds foldered PostgreSQL notebooks with table, column summary, and 15 chart views, using Claude Code or Codex to write or fix SQL. | PostgreSQL | Run SQL, AI edit, CSV | Starts read-only/session |
| [**petertornstrand/herdr-app-ddev**](https://github.com/petertornstrand/herdr-app-ddev) | 3 | Highlights the focused terminal’s local DDEV project with start, stop and browser controls beside service details. | — | — | — |
| [**iml885203/orbit · integrations/herdr-app**](https://github.com/iml885203/orbit/tree/main/integrations/herdr-app) | 2 | Inspects and controls local Orbit runtimes across resource, live log, trace waterfall, and SQL Server sync tabs, forwarding logs to Claude. | Orbit runtimes, SQL sync | Stop/restart svcs & daemon | Read-write (daemon/svcs) |
| [**tedeling/herdr-postgres**](https://github.com/tedeling/herdr-postgres) | 2 | Adds a read-only PostgreSQL tab and sidebar list to browse schemas, tables, and 50 rows with row search via ~/.pgpass or remote hubs. | PostgreSQL (local/hub) | Browse, row search, copy | Read-only |
| [**aviv-baruch/herdr-containers**](https://github.com/aviv-baruch/herdr-containers) | 2 | Lists Docker, Podman, and dev containers in Dev, Other, and Gone sidebar groups, opening them as Herdr spaces with Start, Repair, and Forget. | Docker, Podman, dev | Open, Start, Repair, Forget | Read-write (lifecycle/exec) |
| [**matthisk/herdr-sbx**](https://github.com/matthisk/herdr-sbx) | 2 | Adds two Docker Sandboxes mods: a sidebar panel with live CPU, memory, and disk usage plus session controls, and Agents panel badges. | Docker Sandboxes (sbx) | Start, stop, shell, session | Read-write (start/stop/sh) |
| [**1offdev/herdr-docker-sbx**](https://github.com/1offdev/herdr-docker-sbx) | 1 | Lists Docker sandboxes and opens agents or shells inside them in native Herdr tabs. | — | — | — |

**[All 32 projects →](catalog/03-herdr-app-mods.md#herdr-app-container-database-and-cloud-browsers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-container-database-and-cloud-browsers)

### Herdr app task runners, simulators and device launchers

*23 projects. Herdr mods for running build tasks, launch configs, mobile simulators, emulators, and device flows.*

| Project | Stars | What it does | Targets | Controls | OS Support |
|---|--:|---|---|---|---|
| [**lusor-ai/lusor**](https://github.com/lusor-ai/lusor) | 3,082 | Docks a live phone screen beside your code so you can tap, swipe and type on connected devices. | — | — | — |
| [**wobsoriano/herdr-sim**](https://github.com/wobsoriano/herdr-sim) | 53 | Streams ~30 fps iOS simulators and Android emulators in Herdr tabs or split panes with click, drag, keyboard, Home/Lock, and rotation controls. | iOS Sim & Android Emulator | Tap/swipe/type, Home/Rotate | macOS only |
| [**ernestjsf/herdr-devices**](https://github.com/ernestjsf/herdr-devices) | 9 | Manages iOS simulators, Android emulators, and USB/Wi-Fi phones in a Herdr panel with live screens, Boot/Erase/URL actions, and .maestro runs. | iOS Sim, Android Emu, phones | Boot/Erase/URL/Tap/Maestro | macOS (Xcode / Android SDK) |
| [**zayser99/herdr-mods · launch**](https://github.com/zayser99/herdr-mods/tree/main/launch) | 2 | Polls .vscode/launch.json and tasks.json every 2.5s in a Spanish-UI sidebar, running entries in tabs and compounds in split panes (no debugger). | VS Code launch & tasks | Play, restart, stop, edit | Unix (sh) & Windows (pwsh) |
| [**critiko-com/herdr-simdock**](https://github.com/critiko-com/herdr-simdock) | 1 | Docks an interactive Xcode simulator beside your terminals so agents can tap, type and take screenshots. | — | — | — |
| [**alexistec/herdr-developer-command-center**](https://github.com/alexistec/herdr-developer-command-center) | 1 | Adds Herdr controls for iOS simulators, Flutter sessions and React Native development servers. | — | — | — |
| [**evanspn/kobo-emulator**](https://github.com/evanspn/kobo-emulator) | 1 | Displays an emulated Kobo screen inside Herdr for testing e-reader apps. | — | — | — |

**[All 23 projects →](catalog/03-herdr-app-mods.md#herdr-app-task-runners-simulators-and-device-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-task-runners-simulators-and-device-launchers)

### Herdr app dialogs for connecting spaces to other machines

*26 projects. Dialogs and sidebars connect Herdr spaces to other machines via SSH, SFTP, Wake-on-LAN, microVMs, and live migration.*

| Project | Stars | What it does | Protocols | Host Discovery | Remote Space |
|---|--:|---|---|---|---|
| [**thebends2k/herdr-ssh-hosts**](https://github.com/thebends2k/herdr-ssh-hosts) | 6 | Opens split tabs pairing an SSH terminal above a two-pane SFTP browser and queue from a searchable ~/.ssh/config picker with pins and recents. | SSH, SFTP (OpenSSH) | ~/.ssh/config alias groups | — |
| [**bugrax/herdr-roam**](https://github.com/bugrax/herdr-roam) | 2 | Moves a live space, tabs, and folders via ⌘⇧M across machines, pausing Claude Code and Antigravity CLI turns and rewriting transcript paths. | — | Connected Herdr machines | Migrates live space (⌘⇧M) |
| [**brig-sh/herdr-brig-mod**](https://github.com/brig-sh/herdr-brig-mod) | 2 | Boots and removes Brig microVMs on Apple Silicon or Linux KVM via two dialogs, registering hc machines and mounting folders over brig exec. | brig exec (no SSH/ports) | brig ls & brig agent ls | Boots microVM + opens space |
| [**RolinShmily/herdr-sftp**](https://github.com/RolinShmily/herdr-sftp) | 2 | Discovers Herdr hosts and transfers files by drag and drop over SFTP or SCP. | — | — | — |
| [**plopoyop/herdr-wake-on-lan**](https://github.com/plopoyop/herdr-wake-on-lan) | 1 | Tracks hc machine ls hosts below Spaces, learns MACs via arp or ip, and sends Wake-on-LAN packets every 20s from a Wake button or toast. | Wake-on-LAN (broadcast) | hc machine ls + ARP MACs | — |
| [**MayouiY/herdr-ssh-sidebar**](https://github.com/MayouiY/herdr-ssh-sidebar) | 1 | Shows open ssh, autossh, and wrapper sessions in a sidebar with click focus, right-click copy, and a read-only herdr-ssh CLI for agents. | SSH, autossh, wrappers | Live terminal scan | — |
| [**ecylmz/herdr-hosts**](https://github.com/ecylmz/herdr-hosts) | 1 | Parses ~/.ssh/config into a fuzzy-searchable host tree with notes, opening SSH tabs on Enter or hc machine ls spaces on Shift+Enter. | SSH (OpenSSH) | ~/.ssh/config tree + hc | Shift+Enter on herdr hosts |
| [**offbox-sh/herdr-offbox**](https://github.com/offbox-sh/herdr-offbox) | 0 | Connects each worktree to an Offbox cloud machine and routes localhost to the machine for the focused terminal. | — | — | — |

**[All 26 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-for-connecting-spaces-to-other-machines)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-dialogs-for-connecting-spaces-to-other-machines)

### Herdr app panels for design, API and developer tools

*22 projects. Herdr app panels for Figma designs, dependency trees, security scans, scheduled automations, and LaTeX builds.*

| Project | Stars | What it does | Tool Type | Agent Interop | Prerequisites |
|---|--:|---|---|---|---|
| [**runkids/figlens · herdr**](https://github.com/runkids/figlens/tree/main/herdr) | 46 | Opens local .fig files in a Herdr panel, searches layers, shows Quick Look previews, and hands screens off to Claude Code, Codex, or Pi. | Local Figma viewer | Handoff: Claude, Codex, Pi | Herdr; auto-fetches figlens |
| [**greenflagged/herdr-greenflagged**](https://github.com/greenflagged/herdr-greenflagged) | 10 | Follows the focused terminal to show dependency trees for npm, Python, Rust, Go, Java, and Kotlin with Greenflagged cloud npm verdicts. | Dependency tree & npm check | Follows focused terminal | None (Greenflagged for npm) |
| [**scrapfly/herdr**](https://github.com/scrapfly/herdr) | 3 | Scrapes a URL with Scrapfly and sends the result to an agent from the side panel. | — | — | — |
| [**boraeresici/security-audit-kit**](https://github.com/boraeresici/security-audit-kit) | 3 | Runs pinned local scans for secrets, SAST, CVEs, IaC, and containers in a side panel and sends findings to agents like Claude Code for triage. | Local security scanner | Triage: Claude, Codex, +3 | Vendored kit (+Docker) |
| [**Squantomas/herdr-macos-automation**](https://github.com/Squantomas/herdr-macos-automation) | 2 | Controls local macOS launchd jobs via launchctl in the Herdr sidebar and uses Claude Code to explain or generate scripts and plists. | macOS launchd job manager | Claude edits/creates jobs | Herdr 0.1.16+, jq, Claude |
| [**lucasprag/herdr-automate-everything · app**](https://github.com/lucasprag/herdr-automate-everything/tree/main/app) | 2 | Manages cron-scheduled shell and agent jobs in a side panel via a launchd daemon, running agents in new Herdr spaces with run history. | Cron script & agent runner | Runs agents in new spaces | automate-everything daemon |
| [**ginocbjr/herdr-agentic-school**](https://github.com/ginocbjr/herdr-agentic-school) | 1 | Turns a topic into an agent-written training plan and tracks your progress through each module. | — | — | — |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-panels-for-design-api-and-developer-tools)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-panels-for-design-api-and-developer-tools)

### Herdr app skills, MCP and agent config panels

*17 projects. Herdr panels and modals for browsing, editing, auditing, and syncing agent skills, MCP servers, hooks, and templates.*

| Project | Stars | What it does | Artifacts | Agents | Remote / SSH |
|---|--:|---|---|---|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,902 | Audits URL installs before writing and two-way syncs skills, agents, MCP configs, plugins, and hooks in a Herdr panel or full layout. | Skills, MCP, hooks, agents+ | Claude, Codex, Gemini+ | Herdr Machines 2-way sync |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,476 | Searches, edits, and one-click installs skills.sh skills across 25 local and SSH agents from a Herdr toggle and side panel. | skills.sh agent skills | 25 agents (Claude, Codex+) | Local + SSH Herdr machines |
| [**yourconscience/tackroom**](https://github.com/yourconscience/tackroom) | 13 | Syncs skills, rules, MCP, hooks, and roles across 16 harnesses in a Herdr panel with commit pinning, security audits, and 72h cooldowns. | Skills, rules, MCP, hooks+ | 16 harnesses (Claude, Pi+) | Git bootstrap + crons.hosts |
| [**o101k/herdr-hc-templates**](https://github.com/o101k/herdr-hc-templates) | 2 | Creates, edits, duplicates, and launches local herdr-core (hc) templates from a tab-bar panel using Markdown, $EDITOR, and hc run. | herdr-core (hc) templates | herdr-core (hc) agents | Local only (Run disabled) |
| [**AlexJoom/herdr-skills-manager**](https://github.com/AlexJoom/herdr-skills-manager) | 2 | Opens a 640x640 modal to browse installed skills, pin routine skills, check Claude transcript runs, and send missing ones in one click. | Installed & plugin skills | Claude Code (+plain prompt) | — |
| [**JQ-WCoding/kitdeck**](https://github.com/JQ-WCoding/kitdeck) | 0 | Links project rules by file path and displays devkit skills and work records alongside Claude Code sessions. | — | — | — |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-skills-mcp-and-agent-config-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-skills-mcp-and-agent-config-panels)

### Herdr app listening-port viewers

*15 projects. Sidebar chips, panels, and windows that list listening ports so you can open, SSH-forward, or stop them.*

| Project | Stars | What it does | UI Placement | Port Info | Port Actions |
|---|--:|---|---|---|---|
| [**sherlockliu/herdr-berth**](https://github.com/sherlockliu/herdr-berth) | 2 | Opens a cmd-shift-o window grouping TCP ports by space, Docker, and daemons, with HTTP status pills and Start buttons for down repo services. | Floating window | PID, cmd, Space, Docker | Open, copy, SIGTERM, Start |
| [**teknologist/herdr-space-ports**](https://github.com/teknologist/herdr-space-ports) | 1 | Replaces the Spaces sidebar mod to show space TCP ports and a +N terminal popup (<32768), opening local URLs or ssh -L forwards on click. | Spaces chips, +N popup | Space & terminal ports | Open, ssh -L, stop forward |
| [**unickhow/herdr-port-manager**](https://github.com/unickhow/herdr-port-manager) | 1 | Docks a macOS Python port panel with search, UDP/System filters, externally bound highlights, tunnel URL/QR, and multi-select SIGTERM/SIGKILL. | Right-side docked panel | PID, cmd, folder, UDP/System | Tunnel QR, SIGTERM, SIGKILL |
| [**ohblue/herdr-port-forwarder**](https://github.com/ohblue/herdr-port-forwarder) | 1 | Detects localhost URLs in remote terminals and opens SSH tunnels that close when those terminals exit. | — | — | — |
| [**ship-it-mind/herdr-ports**](https://github.com/ship-it-mind/herdr-ports) | 1 | Adds a Ports panel and layout to the Herdr app that discovers listening TCP ports on local and SSH machines, tracks which terminal started each listener, and manages persistent ssh -N -L port forwards in one click or automatically. | — | — | — |
| [**taufique74/herdr-port-forwarding**](https://github.com/taufique74/herdr-port-forwarding) | 0 | Lists TCP services on your Mac and forwards ports from other machines connected to Herdr. | — | — | — |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-listening-port-viewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-listening-port-viewers)

### Herdr app now-playing bars and media players

*12 projects. Embed now-playing bars, OS media remotes, skinned players, and LED visualizers inside the Herdr app window.*

| Project | Stars | What it does | Sources | Placement | OS & Auth |
|---|--:|---|---|---|---|
| [**wangsoft/herdr-netease-mini**](https://github.com/wangsoft/herdr-netease-mini) | 1 | Controls NetEase Cloud Music from the macOS Herdr status bar and opens playlists in a dialog. | — | — | — |
| [**craigday/retrowave-herdr**](https://github.com/craigday/retrowave-herdr) | 1 | Streams live 20x20 LED spectrum frames from RetroWave over 127.0.0.1:47613 with peak hold, beat flash, and click-to-cycle colour modes. | Mac audio via RetroWave | Sidebar or 360x150 float | macOS; RetroWave app |
| [**arixpsy/herdr-arix**](https://github.com/arixpsy/herdr-arix) | 1 | Adds a Herdr app layout with a YouTube player and playback controls in the left sidebar, using mpv and yt-dlp. Includes Windows setup steps. | — | — | — |
| [**shovelcheco2/herdr-spotify-mini-linux**](https://github.com/shovelcheco2/herdr-spotify-mini-linux) | 0 | Adds Linux playback controls and optional Spotify Connect support to Herdr. | — | — | — |
| [**handsomeno7/herdr-youtube**](https://github.com/handsomeno7/herdr-youtube) | 0 | Plays YouTube in a Herdr side panel using a background Chrome session. | — | — | — |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-now-playing-bars-and-media-players)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-now-playing-bars-and-media-players)

### Herdr app games, timers and break-time extras

*23 projects. In-window games, chess, timers, reminders, and tech feeds built into Herdr for use while coding agents run.*

| Project | Stars | What it does | Category | Placement | Agent Integration |
|---|--:|---|---|---|---|
| [**a-rudolph/herdr-exercise**](https://github.com/a-rudolph/herdr-exercise) | 5 | Offers a short exercise after a Claude Code prompt and highlights the muscles it works. | — | — | — |
| [**JeongSoonMin/herdr-jesomi-buddy**](https://github.com/JeongSoonMin/herdr-jesomi-buddy) | 3 | Adds a sidebar companion that waves when agents finish and takes you to agents waiting for help. | — | — | — |
| [**Ghamza-Jd/herdr-lichess**](https://github.com/Ghamza-Jd/herdr-lichess) | 3 | Docks a 380px Lichess chess panel for 20-theme puzzles, live TV, AI levels 1-8, quick-pairing, premoves, chat, and last-10-game review. | Chess (Lichess) | Right panel (380px) | None (manual panel) |
| [**adamentwistle/herdr-crawlspace**](https://github.com/adamentwistle/herdr-crawlspace) | 2 | Launches a 3-level grid FPS ending at the Brood Queen boss, with agent-turn crates, G-key blocked banners, and auto-pause on terminal focus. | 3-level FPS game | Overlay dialog (92%×92%) | Turn crates, G-key banner |
| [**adamentwistle/herdr-jumpy-critter**](https://github.com/adamentwistle/herdr-jumpy-critter) | 2 | Runs a one-button pixel flappy game past terminal-card stacks with up to 3 turn shields, G-key jumps, focus pause, and shared best scores. | Flappy arcade game | Overlay dialog (62%×94%) | Turn shields, G-key jump |
| [**jsainthilaire/herdr-pomodoro**](https://github.com/jsainthilaire/herdr-pomodoro) | 2 | Tracks Classic, Deep work, and 52/17 pomodoros with daily tomato stats and click-to-jump break alerts for Claude Code, Codex, and pi. | Pomodoro timer | Tab-bar chip + side panel | Break alerts, click-to-jump |
| [**ryanthedev/herdr-time**](https://github.com/ryanthedev/herdr-time) | 2 | Displays a strftime clock, stopwatches, countdowns, and one-off, daily, or weekday reminders with animated icons and red focus-border alerts. | Clock, timers & reminders | Status bar + popover/card | Manual or agent-requested |

**[All 23 projects →](catalog/03-herdr-app-mods.md#herdr-app-games-timers-and-break-time-extras)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-games-timers-and-break-time-extras)

### Herdr app mail, calendar, chat and watchlist panels

*21 projects. Herdr panels beside terminals for stock and crypto watchlists, paper trading, Mattermost chat, and project tasks.*

| Project | Stars | What it does | Services | Auth / Privacy | UI Placement |
|---|--:|---|---|---|---|
| [**fatwang2/Pulse · herdr**](https://github.com/fatwang2/Pulse/tree/main/herdr) | 130 | Tracks Yahoo stocks and Binance crypto with intraday sparklines, open/high/low views, ticker add/remove controls, and refresh/pause hotkeys. | Yahoo Finance, Binance Spot | No auth; local state | Right dock or short strip |
| [**The-InSite/Emanci-Chat**](https://github.com/The-InSite/Emanci-Chat) | 5 | Opens a team chat room for the GitHub repository identified by the active space’s Git remote. | — | — | — |
| [**jordan13p/wickline**](https://github.com/jordan13p/wickline) | 3 | Shows Yahoo, Binance, Finnhub (15-30s), and TWSE quotes with price-age labels, reordering, and source/key toggles across responsive layouts. | Yahoo/Binance/Finnhub/TWSE | No auth; opt. Finnhub key | Pane, table, or 72px band |
| [**dotoridot/paper-trade**](https://github.com/dotoridot/paper-trade) | 3 | Simulates KRW KOSPI/KOSDAQ trades in Python via Naver Finance with candle charts, order books, flows, and manual or Claude Code execution. | Naver Finance, Claude Code | No market key; Claude CLI | Full Herdr tab panel |
| [**Captain-Sangam/herdr-slack**](https://github.com/Captain-Sangam/herdr-slack) | 2 | Routes Slack messages to Claude Code and supports threaded replies alongside Claude and Codex quota gauges. | — | — | — |
| [**sustentabilitas/touchline**](https://github.com/sustentabilitas/touchline) | 1 | Tracks live football scores, upcoming fixtures and team form beside your terminals. | — | — | — |
| [**dev-gvs/herdr-mattermost**](https://github.com/dev-gvs/herdr-mattermost) | 1 | Streams Mattermost channels, threads, and drafts over WebSocket with search, posting, editing, reactions, uploads, and an optional Jira inbox. | Mattermost, Jira (optional) | Server + token; Jira conf | Side panel, pane, or window |

**[All 21 projects →](catalog/03-herdr-app-mods.md#herdr-app-mail-calendar-chat-and-watchlist-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-mail-calendar-chat-and-watchlist-panels)

### Herdr app mod managers, updaters and launchers

*30 projects. Tools that list, install, update, toggle, configure, and launch Herdr app mods and layouts.*

| Project | Stars | What it does | Capabilities | Source | UI Placement |
|---|--:|---|---|---|---|
| [**wapenshaw/herdr-customize**](https://github.com/wapenshaw/herdr-customize) | 10 | Opens a Rust Customize screen (Ctrl/Cmd+Shift+Y) to edit themes, keybindings, and layouts, browse GitHub mods, and check herdr-core updates. | List, browse, core updates | GitHub, bundled, local | Customize (Ctrl/Cmd+Shift+Y) |
| [**manastalukdar/herdr-pkg**](https://github.com/manastalukdar/herdr-pkg) | 6 | Installs, updates, adopts, and removes mods and layouts via UI or pkg.py, browsing herdr.dev, flagging key conflicts, and keeping local edits. | List, install, update, adopt | GitHub, herdr.dev, local | Overlay (Alt+Shift+P) + bar |
| [**JeongSoonMin/herdr-modman**](https://github.com/JeongSoonMin/herdr-modman) | 3 | Lists installed mods and layouts in one overlay and updates mods individually or in bulk. | — | — | — |
| [**jslowack/herdr-ranch**](https://github.com/jslowack/herdr-ranch) | 3 | Renders tab-bar buttons via the mod-buttons layout and bundles issues, PR, and ranch-review mods for worktree agents and Claude Code review. | Tab-bar launch, install.sh | GitHub, local | Tab bar (mod-buttons) |
| [**s16777216/herdr-mod-manager**](https://github.com/s16777216/herdr-mod-manager) | 3 | Opens a 740x620 window (Alt+M) or mods-nav-btn to search, duplicate shipped mods, hot-swap slots, and toggle mods via mods-disabled. | Enable, hot-swap, duplicate | Local, disabled & shipped | Window (Alt+M) + sidebar |
| [**mcilvena/shepherd**](https://github.com/mcilvena/shepherd) | 2 | Installs Herdr layouts and their required mods through a command-line tool or the Shepherd panel. | — | — | — |
| [**adamentwistle/herdr-mod-toggles**](https://github.com/adamentwistle/herdr-mod-toggles) | 2 | Lists local mods offline via ls and herdr-app status in a 280px top-bar popup (ctrl-shift-o), marking open mods to open or close on click. | List, open/close mods | Local (ls, status, offline) | Top-bar popup (ctrl-shift-o) |
| [**gadenbuie/herdr-mod-tab-host**](https://github.com/gadenbuie/herdr-mod-tab-host) | 2 | Adds tab-bar buttons beside Files and Changes from mod.json, reconciles the side panel via layout.set, and backs up layouts via wire.py. | Auto-discover, tab launch | Local mod.json in mods/ | Tab bar + side panel stack |

**[All 30 projects →](catalog/03-herdr-app-mods.md#herdr-app-mod-managers-updaters-and-launchers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=3&sub=herdr-app-mod-managers-updaters-and-launchers)

---

## 4. Agent status, MCP and notifications

*194 projects in 6 subcategories. Status reporters, MCP servers, chat bridges and alerts that connect agents to herdr-core.* Full list: [catalog/04-status-mcp-and-notifications.md](catalog/04-status-mcp-and-notifications.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4).

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**kortix-ai/CompanyOS**](https://github.com/kortix-ai/CompanyOS) | 20,987 | Reports Kortix session activity to Herdr’s Agents list, including blocked turns that need a reply. |
| [**okou-ai/okou**](https://github.com/okou-ai/okou) | 1,172 | Connects Okou agent terminals to bundled Herdr Core and follows terminal events as agents run. |
| [**olovalabs/shob**](https://github.com/olovalabs/shob) | 237 | Launches coding tasks from Shob in Herdr terminals and labels them for the desktop app. |
| [**linuztx/alter-zero**](https://github.com/linuztx/alter-zero) | 215 | Reports working, waiting and finished states for Alter Zero sessions in Herdr Core. |
| [**HamedMP/matrix-os**](https://github.com/HamedMP/matrix-os) | 95 | Connects Matrix OS desktop and gateway sessions to remote Herdr Core terminals through a shared client. |
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 49 | Links a 340px Herdr panel and TestFlight iPhone app via a Go orchestrator to speak updates and steer Claude Code, Codex, or DeepSeek by voice. |
| [**brave/bravebot**](https://github.com/brave/bravebot) | 42 | Reports when Brave Bot is working, idle or waiting for input in the Herdr agents panel. |
| [**Oh-My-Soup/oh-my-soup**](https://github.com/Oh-My-Soup/oh-my-soup) | 37 | Launches Oh My Soup subprocesses in fresh Herdr terminals and sends each launch command through hc. |
| [**agi-fans/oh-my-dsh**](https://github.com/agi-fans/oh-my-dsh) | 36 | Reports DeepSeek Harness activity and session titles to Herdr through OSC 7501, including requests for input. |
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 25 | Tails DeepSeek Harness v4 zstd JSONL journals read-only, emitting OSC 7501 to herdr-core and writing agents.json for herdr-app. |
| [**decocms/chat**](https://github.com/decocms/chat) | 24 | Pairs Herdr workspaces with deco.chat rooms via TypeScript CLI and MCP, opening Claude Code or Codex per room and polling unread messages. |
| [**feigo313/oh-my-pi-zh**](https://github.com/feigo313/oh-my-pi-zh) | 20 | Launches commands in Herdr terminals from the Chinese-language Windows build of Oh My Pi. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Provides the bub-herdr Python monorepo plugin to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 15 | Speaks offline Spanish TTS alerts on CPU via a Herdr TUI plugin, status-bar mod, Pi extension, and OpenCode plugin, plus remote audio over SSH. |
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 13 | Exposes 18 FS, patch, Git, and test tools over an OAuth Cloudflare Worker endpoint to manage local Herdr workspaces and dispatch coding agents. |
| [**PerIPan/OpenWhisperer**](https://github.com/PerIPan/OpenWhisperer) | 10 | Reads Claude Code replies aloud for hcGUI users with separate voices per agent. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Registers DSH Desktop and web sessions as hc terminals in herdr-core with live status updates and two-way approval prompt sync. |
| [**Hsiang0717/muse-bridge-cli**](https://github.com/Hsiang0717/muse-bridge-cli) | 7 | Exposes an optional hc bridge to Muse when it detects Herdr. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Wraps ~35 herdr CLI commands in 7 stdio tools to manage local or remote herdr TUI and hc agents, plus 5 read-only transcript search tools. |
| [**Rayul0325/tenawa**](https://github.com/Rayul0325/tenawa) | 5 | Connects chat apps to herdr-core terminals through MCP for monitoring and answering prompts. |

### MCP and ACP bridges for AI clients

*24 projects. Expose local or remote Herdr panes, workspaces, and coding agents to ChatGPT, Claude, Grok, and other MCP clients.*

| Project | Stars | What it does | AI Clients | MCP Tools | Runtime / Install |
|---|--:|---|---|---|---|
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 13 | Exposes 18 FS, patch, Git, and test tools over an OAuth Cloudflare Worker endpoint to manage local Herdr workspaces and dispatch coding agents. | ChatGPT, Claude, Grok | 18 (FS, Patch, Git, test) | Rust + CF Worker (Release) |
| [**Hsiang0717/muse-bridge-cli**](https://github.com/Hsiang0717/muse-bridge-cli) | 7 | Exposes an optional hc bridge to Muse when it detects Herdr. | — | — | — |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Wraps ~35 herdr CLI commands in 7 stdio tools to manage local or remote herdr TUI and hc agents, plus 5 read-only transcript search tools. | Claude Code | 7 `herdr_*`, 5 `necromancy_*` | TS / Bun (Claude plugin) |
| [**Rayul0325/tenawa**](https://github.com/Rayul0325/tenawa) | 5 | Connects chat apps to herdr-core terminals through MCP for monitoring and answering prompts. | — | — | — |
| [**pablosalme/t3-autopilot**](https://github.com/pablosalme/t3-autopilot) | 4 | Recommends models and reasoning levels for delegated Herdr tasks through an MCP server. | — | — | — |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 4 | Connects MCP clients to Herdr and hc agents via a hosted outbound WebSocket relay with zero inbound ports to stream status and message them. | ChatGPT, Claude, Claude Code | List/msg, wait_for_agent | Node ≥22.13 (npm: peerband) |
| [**roaming-panda-llc/rp-herdr-core-mcp**](https://github.com/roaming-panda-llc/rp-herdr-core-mcp) | 2 | Connects MCP clients to configured Herdr Core hosts locally or over SSH. | — | — | — |

**[All 24 projects →](catalog/04-status-mcp-and-notifications.md#mcp-and-acp-bridges-for-ai-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=mcp-and-acp-bridges-for-ai-clients)

### Bridges to other terminals and agent platforms

*54 projects. Connect Herdr workspaces and herdr-core terminals to Tern, Rex, deco.chat, Mux-Swarm, and external agents.*

| Project | Stars | What it does | Bridged Platform | Synced Entities | Transport |
|---|--:|---|---|---|---|
| [**okou-ai/okou**](https://github.com/okou-ai/okou) | 1,172 | Connects Okou agent terminals to bundled Herdr Core and follows terminal events as agents run. | — | — | — |
| [**olovalabs/shob**](https://github.com/olovalabs/shob) | 237 | Launches coding tasks from Shob in Herdr terminals and labels them for the desktop app. | — | — | — |
| [**HamedMP/matrix-os**](https://github.com/HamedMP/matrix-os) | 95 | Connects Matrix OS desktop and gateway sessions to remote Herdr Core terminals through a shared client. | — | — | — |
| [**Oh-My-Soup/oh-my-soup**](https://github.com/Oh-My-Soup/oh-my-soup) | 37 | Launches Oh My Soup subprocesses in fresh Herdr terminals and sends each launch command through hc. | — | — | — |
| [**decocms/chat**](https://github.com/decocms/chat) | 24 | Pairs Herdr workspaces with deco.chat rooms via TypeScript CLI and MCP, opening Claude Code or Codex per room and polling unread messages. | deco.chat rooms | Rooms, workspaces, messages | CLI & MCP (HTTP/OAuth) |
| [**feigo313/oh-my-pi-zh**](https://github.com/feigo313/oh-my-pi-zh) | 20 | Launches commands in Herdr terminals from the Chinese-language Windows build of Oh My Pi. | — | — | — |
| [**sisyphuslabs/fap-drivers**](https://github.com/sisyphuslabs/fap-drivers) | 4 | Runs interactive Claude, Codex or Antigravity sessions in Herdr terminals through FAP. | — | — | — |
| [**evilgaoshu/paseo-mux**](https://github.com/evilgaoshu/paseo-mux) | 3 | Connects Paseo chats to coding agents running in persistent Herdr Core terminals. | — | — | — |
| [**xxb/herdr-tui**](https://github.com/xxb/herdr-tui) | 3 | Synchronizes spaces and tabs between a lightweight terminal client and herdr-core. | — | — | — |
| [**alws34/ha-agent-sessions**](https://github.com/alws34/ha-agent-sessions) | 3 | Starts and resumes Herdr agent sessions from Home Assistant, grouped by folder. | — | — | — |
| [**digiogithub/agentd**](https://github.com/digiogithub/agentd) | 3 | Exposes persistent agentd sessions to Herdr desktop and mobile clients through the core protocol. | — | — | — |

**[All 54 projects →](catalog/04-status-mcp-and-notifications.md#bridges-to-other-terminals-and-agent-platforms)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=bridges-to-other-terminals-and-agent-platforms)

### Agent status reporters and telemetry exporters

*51 projects. Report coding-agent lifecycle states via OSC 7501, plugins, or hooks and export live session feeds.*

| Project | Stars | What it does | Agents | Signal Source | Output Format |
|---|--:|---|---|---|---|
| [**kortix-ai/CompanyOS**](https://github.com/kortix-ai/CompanyOS) | 20,987 | Reports Kortix session activity to Herdr’s Agents list, including blocked turns that need a reply. | — | — | — |
| [**linuztx/alter-zero**](https://github.com/linuztx/alter-zero) | 215 | Reports working, waiting and finished states for Alter Zero sessions in Herdr Core. | — | — | — |
| [**brave/bravebot**](https://github.com/brave/bravebot) | 42 | Reports when Brave Bot is working, idle or waiting for input in the Herdr agents panel. | — | — | — |
| [**agi-fans/oh-my-dsh**](https://github.com/agi-fans/oh-my-dsh) | 36 | Reports DeepSeek Harness activity and session titles to Herdr through OSC 7501, including requests for input. | — | — | — |
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 25 | Tails DeepSeek Harness v4 zstd JSONL journals read-only, emitting OSC 7501 to herdr-core and writing agents.json for herdr-app. | DeepSeek Harness (dsh) | DSH v4 JSONL.zstd logs | OSC 7501, agents.json |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Provides the bub-herdr Python monorepo plugin to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. | bub chat | Bub chat plugin (bub-herdr) | OSC 7501 |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Registers DSH Desktop and web sessions as hc terminals in herdr-core with live status updates and two-way approval prompt sync. | DeepSeek Harness (DSH) | DSH plugin (Desktop & web) | hc terminals (herdr-core) |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 5 | Mounts in running dsh web processes to emit OSC 7501 root and child records and accept terminal steering, /approve, and /reject. | DeepSeek Harness (dsh web) | dsh web plugin + socket | OSC 7501 (root & child) |
| [**gillesdandrea/bob-shim**](https://github.com/gillesdandrea/bob-shim) | 4 | Wraps the IBM Bob binary with a shell shim and hooks to emit OSC 7501 states to herdr-core and Rex, plus Herdr launch and resume. | IBM Bob (2.1.0) | Bob hooks + CLI shim | OSC 7501 |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo CLI and Rovo Dev CLI on macOS and Linux using event hooks and state scans, reporting via pane report-agent and OSC 7501. | Rovo CLI, Rovo Dev CLI | Rovo hooks + state scan | report-agent + OSC 7501 |
| [**oartemios/freehand-herdr**](https://github.com/oartemios/freehand-herdr) | 2 | Reports Freehand agent activity and resume commands directly to Herdr Core. | — | — | — |

**[All 51 projects →](catalog/04-status-mcp-and-notifications.md#agent-status-reporters-and-telemetry-exporters)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=agent-status-reporters-and-telemetry-exporters)

### Chat bots, messaging bridges and webhook alerts

*20 projects. Push agent alerts to chat or webhook channels and relay two-way replies, approvals, and prompts back to Herdr.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Platforms | Two-Way & UI | Runtime & Install |
|---|--:|---|---|---|---|
| [**TMLlaboratory/cctag**](https://github.com/TMLlaboratory/cctag) | 4 | Connects Slack threads to Claude Code and Codex sessions in herdr-core terminals. | — | — | — |
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Bridges Telegram topics to Claude Code, Codex, or pi in Herdr, relaying replies, transcribed voice, files, and worktree/diff commands. | Telegram | Topics, buttons, voice, cmds | JS Node 18+ · herdr plugin |
| [**suinly/kodrik**](https://github.com/suinly/kodrik) | 2 | Lists Herdr panes in Kodrik chat and reads the screen of a selected agent. | — | — | — |
| [**yatping/herdr-push**](https://github.com/yatping/herdr-push) | 2 | Pushes Herdr blocked/idle/error alerts with 8-line output to Discord, Slack, ntfy, Bark, webhooks, and Telegram with choice buttons and /keys. | Telegram, Discord, Slack +3 | TG replies, buttons, /keys | Go 1.26+ · brew / binary |
| [**yunusemregul/herdr-telegram**](https://github.com/yunusemregul/herdr-telegram) | 1 | Routes messages from each Herdr space to its own Telegram topic through a coordinating agent. | — | — | — |
| [**azhonglee/feishu-bridge-herdr**](https://github.com/azhonglee/feishu-bridge-herdr) | 1 | Posts agent alerts to Feishu and routes replies back to Herdr terminals. | — | — | — |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Polls Herdr TUI panes to alert Telegram, Discord, and Slack in parallel, relaying menu/(y/n) buttons and editing alerts in place once selected. | Telegram, Discord, Slack | Menus, (y/n), in-place edit | JS (0 deps) · TUI plugin |

**[All 20 projects →](catalog/04-status-mcp-and-notifications.md#chat-bots-messaging-bridges-and-webhook-alerts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=chat-bots-messaging-bridges-and-webhook-alerts)

### Voice control, dictation and audio alerts

*24 projects. Steer agents by voice, dictate into panes, and play spoken updates or audio alerts on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Mode | Speech Engine | Surfaces & Agents |
|---|--:|---|---|---|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 49 | Links a 340px Herdr panel and TestFlight iPhone app via a Go orchestrator to speak updates and steer Claude Code, Codex, or DeepSeek by voice. | Voice control, TTS updates | Gemini Live, GPT Live | Panel, iPhone; Claude/Codex |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 15 | Speaks offline Spanish TTS alerts on CPU via a Herdr TUI plugin, status-bar mod, Pi extension, and OpenCode plugin, plus remote audio over SSH. | Spanish TTS status alerts | Kyutai Pocket TTS, Phonon | Herdr TUI/app, Pi, OpenCode |
| [**PerIPan/OpenWhisperer**](https://github.com/PerIPan/OpenWhisperer) | 10 | Reads Claude Code replies aloud for hcGUI users with separate voices per agent. | — | — | — |
| [**felipefdl/noberro**](https://github.com/felipefdl/noberro) | 3 | Sends spoken instructions to Herdr agents from a Mac, iPhone or Apple Watch. | — | — | — |
| [**x-zh/herdr-voice**](https://github.com/x-zh/herdr-voice) | 1 | Transcribes speech offline into Herdr terminals while you hold Space. | — | — | — |
| [**yigitkonur/herdr-whistle**](https://github.com/yigitkonur/herdr-whistle) | 0 | Turns speech into editable prompts in the focused Herdr terminal and sends them on voice command. | — | — | — |
| [**globaljake/yolasso**](https://github.com/globaljake/yolasso) | 0 | Lets you talk to running Herdr agents from your Mac menu bar or iPhone. | — | — | — |

**[All 24 projects →](catalog/04-status-mcp-and-notifications.md#voice-control-dictation-and-audio-alerts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=voice-control-dictation-and-audio-alerts)

### Remote access and SSH helpers

*21 projects. Forward ports and OAuth logins over SSH, view remote files, bridge herdr-core via Dev Tunnels, and control remote Linux GUIs.*

| Project | Stars | What it does | Transport | Key Features | OS Support |
|---|--:|---|---|---|---|
| [**justn-hyeok/sshift**](https://github.com/justn-hyeok/sshift) | 1 | Previews typed input locally for remote coding agents in Herdr over SSH. | — | — | — |
| [**photojupi/herdvia**](https://github.com/photojupi/herdvia) | 1 | Connects remote Herdr machines over encrypted peer-to-peer links without requiring SSH. | — | — | — |
| [**Autsunset/herdr-porthole**](https://github.com/Autsunset/herdr-porthole) | 1 | Browses remote machines and previews files through SSH from Herdr on Windows. | — | — | — |
| [**jakub-tucek/herdr-pocket**](https://github.com/jakub-tucek/herdr-pocket) | 1 | Reopens desktop Herdr sessions through an SSH terminal interface sized for phones. | — | — | — |
| [**KaiWiehe/ssh_manager**](https://github.com/KaiWiehe/ssh_manager) | 1 | Opens multiple SSH connections as persistent tabs in the Herdr desktop app on Windows. | — | — | — |
| [**jeffarese/herdr-remote-open**](https://github.com/jeffarese/herdr-remote-open) | 1 | Forwards localhost ports and OAuth callbacks over SSH to a Mac browser and shows remote images, Markdown, and screenshots in a floating viewer. | SSH | Ports, OAuth, image viewer | macOS |
| [**Syndim/herdr-devtunnel**](https://github.com/Syndim/herdr-devtunnel) | 1 | Bridges remote hc sessions to loopback over owner-only Microsoft Dev Tunnels without SSH, registering and reconnecting Herdr client machines. | Microsoft Dev Tunnels | Bridge hc, reconnect | Linux, macOS, Windows |

**[All 21 projects →](catalog/04-status-mcp-and-notifications.md#remote-access-and-ssh-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=4&sub=remote-access-and-ssh-helpers)

---

## 5. Worktrees, sessions, editors and terminal

*239 projects in 13 subcategories. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.* Full list: [catalog/05-worktrees-sessions-and-editors.md](catalog/05-worktrees-sessions-and-editors.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5).

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**joshmedeski/sesh**](https://github.com/joshmedeski/sesh) | 2,969 | Opens projects in Herdr desktop workspaces from the same session picker used for tmux and Rex. |
| [**pchalasani/claude-code-tools**](https://github.com/pchalasani/claude-code-tools) | 2,049 | Rebuilds Rex sessions as Herdr app spaces with a command that can preview the migration. |
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 1,038 | Annotates Git, jj, and hg diffs, files, and plans in a Go TUI with word-diff, blame gutter, and Claude Code, Codex, OpenCode, and Pi plugins. |
| [**qu8n/mddog**](https://github.com/qu8n/mddog) | 659 | Renders Markdown with diagrams and math inside Herdr panes and adapts image sizes to Herdr's graphics limits. |
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 428 | Toggles a persistent per-tab Neovim sidebar with a LazyVim-keyed tree, fuzzy picker, and review annotations sent to Pi, Claude Code, or Codex. |
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 324 | Derives Herdr tab and pane titles via a Go plugin from Git branches, processes, or agent topics for 6 agents with no LLM, keeping custom names. |
| [**saaranshM/unsnooze**](https://github.com/saaranshM/unsnooze) | 250 | Resumes Herdr coding sessions automatically when provider usage limits reset. |
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 217 | Groups Claude Code and Codex CLI sessions under workspace and worktree trees in a JS sidebar with sticky done/question cues and 3 idle tiers. |
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 148 | Monitors multi-repo branches, worktrees, diffs, and stashes in a Rust ratatui TUI or VS Code extension, opening or focusing live Herdr panes. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 117 | Routes Ctrl+h/j/k/l across Vim/Neovim wincmd splits into adjacent Herdr panes at edges via process-info with jq or herdr-app pane.go. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 116 | Opens Go diff, document, and approval prompts for Claude Code and Codex, emitting OSC 7501 cues and sending comments, answers, and approvals. |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 82 | Embeds a Rust Chrome split for Claude Code, Codex, OpenCode, or Pi, intercepting local/LAN links and exposing console, network, and screenshots. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 81 | Replaces Herdr's Changes panel with grouped Git status, syntax-highlighted diffs, inline staging and commits, branch logs, and Neovim editing. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 79 | Summarizes pane tasks to name local/remote tabs and workspaces via Pi, OpenCode, or OpenAI-compatible APIs and local rules in a Bun LaunchAgent. |
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 79 | Tracks pane context %, cache hit rates, 5h/7d/30d quotas, toast warnings, and PAYG API spend in Go from local logs every 15s or per turn. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 78 | Surfaces Field Status and agents needing attention in a Python TUI tab or hc desktop pane, jumping to panes or launching new agents via CLI. |
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 72 | Scans Herdr, tmux, or Rex viewports for disk-verified file:line paths and URLs, picking targets in a Television popup to open in a side split. |
| [**christiandoxa/prodex**](https://github.com/christiandoxa/prodex) | 64 | Registers the active Codex conversation and working directory for restoration through OSC 7577. |
| [**aduverger/lumiere**](https://github.com/aduverger/lumiere) | 55 | Sends line comments from a terminal diff to coding agents it discovers through Herdr Core. |
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 54 | Merges active workspaces, Sesh-style TOML sessions, and zoxide history to launch local or remote spaces with previews and sesh/sesh-last mods. |

### Neovim, Vim and terminal-editor setups

*14 projects. Neovim and Vim plugins, pane navigators, and daemons connecting editors to Herdr panes and coding agents.*

| Project | Stars | What it does | Editor | Integration | Herdr Support |
|---|--:|---|---|---|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 428 | Toggles a persistent per-tab Neovim sidebar with a LazyVim-keyed tree, fuzzy picker, and review annotations sent to Pi, Claude Code, or Codex. | Neovim >= 0.10 | Sidebar, picker, annotations | Herdr app 0.1.11+ & TUI |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 117 | Routes Ctrl+h/j/k/l across Vim/Neovim wincmd splits into adjacent Herdr panes at edges via process-info with jq or herdr-app pane.go. | Vim & Neovim | Split/pane edge navigation | TUI >=0.7; app (manual) |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 41 | Spawns real Herdr, Rex, tmux, or Zellij panes for Neovim splits, floats, and tabs via a Rust daemon sharing buffers, registers, and LSPs. | Neovim >= 0.12 | Splits/floats/tabs as panes | TUI, app (+Rex/tmux/Zellij) |
| [**gaxeliy/marginalis.nvim**](https://github.com/gaxeliy/marginalis.nvim) | 8 | Sends line-anchored Neovim review notes to Herdr agents through the hc CLI. | — | — | — |
| [**takagiy/herdr-core.nvim**](https://github.com/takagiy/herdr-core.nvim) | 3 | Manages herdr-core repo spaces in a Neovim sidebar with status icons, cwd sync, OS alerts, and restore for Claude Code, Codex, and 6 more CLIs. | Neovim >= 0.11 | Sidebar, cwd sync, restore | herdr-core (hc on PATH) |
| [**kamakwazee/herdr-hypr.nvim**](https://github.com/kamakwazee/herdr-hypr.nvim) | 1 | Moves focus between Neovim splits, Herdr panes and Hyprland windows with the same directional shortcuts. | — | — | — |

**[All 14 projects →](catalog/05-worktrees-sessions-and-editors.md#neovim-vim-and-terminal-editor-setups)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=neovim-vim-and-terminal-editor-setups)

### VS Code, Emacs, Obsidian and prompt-editor bridges

*31 projects. Editor plugins and prompt apps that embed, monitor, or drive Herdr agents and spaces from outside the terminal.*

| Project | Stars | What it does | Target App | Direction | Herdr Support |
|---|--:|---|---|---|---|
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 7 | Docks a Herdr sidebar in Obsidian to launch local or SSH agents as live terminal tabs or Markdown Claude Code views with prompt queueing. | Obsidian | Two-Way | Both (herdr & herdr-core) |
| [**ChyuWei/herdrel**](https://github.com/ChyuWei/herdrel) | 6 | Connects Emacs to persistent Herdr Core terminals so you can send selected code to a running agent. | — | — | — |
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 5 | Embeds Herdr in Emacs via ghostel, vterm, or eat, showing live herdr.sock agent states, spaces, and Overview, Changes, and Files views. | Emacs | Two-Way | Herdr app (herdr.sock) |
| [**derio-net/vscode-launchpad**](https://github.com/derio-net/vscode-launchpad) | 2 | Shows Herdr Core agent activity by host and VS Code workspace. | — | — | — |
| [**ethantheb/typo**](https://github.com/ethantheb/typo) | 2 | Keeps Typo’s embedded terminal sessions alive with optional Herdr Core persistence. | — | — | — |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Composes multi-line prompts in a Tauri Linux AppImage and sends them as single Ctrl+Enter blocks to Herdr, tmux, or Orca without telemetry. | Prompt Editor (Linux) | Editor->Herdr | Herdr (also tmux, Orca) |
| [**aladd04/decompr**](https://github.com/aladd04/decompr) | 1 | Splits pull requests into smaller VS Code reviews and calls a Herdr agent for guidance. | — | — | — |
| [**Hirozy/agent-fleet**](https://github.com/Hirozy/agent-fleet) | 1 | Manages herdr-core agents by project and Git worktree directly from Emacs. | — | — | — |

**[All 31 projects →](catalog/05-worktrees-sessions-and-editors.md#vs-code-emacs-obsidian-and-prompt-editor-bridges)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=vs-code-emacs-obsidian-and-prompt-editor-bridges)

### Workspace pickers, launchers and session managers

*29 projects. Searchable pickers, launchers, and cross-multiplexer managers for opening and switching Herdr workspaces and sessions.*

| Project | Stars | What it does | Mode | Multiplexers | Lang / Install |
|---|--:|---|---|---|---|
| [**joshmedeski/sesh**](https://github.com/joshmedeski/sesh) | 2,969 | Opens projects in Herdr desktop workspaces from the same session picker used for tmux and Rex. | — | — | — |
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 54 | Merges active workspaces, Sesh-style TOML sessions, and zoxide history to launch local or remote spaces with previews and sesh/sesh-last mods. | Fuzzy picker & manager | Herdr TUI & App | Go / herdr plugin |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 29 | Manages sessions and Claude, Codex, OpenCode, Pi, and Gemini agents in a Python stdlib UI with previews, one-key jumping, and light/dark themes. | Sidebar & dashboard | tmux, Zellij, Herdr | Python / standalone script |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 20 | Queries live workspace metadata, pane output, and SQLite archives via a TUI plugin and uv app mod to jump to panes or resume archived sessions. | Search picker & resumer | Herdr TUI & App | Python / herdr plugin |
| [**pkieltyka/herdr-select**](https://github.com/pkieltyka/herdr-select) | 4 | Organizes Herdr Core sessions by project in a terminal picker. | — | — | — |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Detects .vscode/tasks.json, package.json, Cargo.toml, and Makefile tasks, expands variables, and runs them in a new tab, split, or terminal. | Fuzzy task launcher | Herdr TUI & App | Rust & JS / herdr plugin |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Starts tmuxinator-compatible YAML configs in tmux, Herdr TUI, or Herdr app (hc) via a 64 KB C binary linking only libyaml and libc. | Declarative launcher | tmux, Herdr TUI, App | C / install.sh or nix |
| [**therealm-tech/fil**](https://github.com/therealm-tech/fil) | 2 | Groups coding sessions by topic and lets agents open or close them through MCP. | — | — | — |

**[All 29 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-pickers-launchers-and-session-managers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=workspace-pickers-launchers-and-session-managers)

### Workspace restore, agent resume and session forks

*59 projects. Save and restore Herdr workspaces, hibernate idle agents, and auto-resume coding sessions across restarts.*

| Project | Stars | What it does | Agents | Triggers | State Preserved |
|---|--:|---|---|---|---|
| [**pchalasani/claude-code-tools**](https://github.com/pchalasani/claude-code-tools) | 2,049 | Rebuilds Rex sessions as Herdr app spaces with a command that can preview the migration. | — | — | — |
| [**saaranshM/unsnooze**](https://github.com/saaranshM/unsnooze) | 250 | Resumes Herdr coding sessions automatically when provider usage limits reset. | — | — | — |
| [**christiandoxa/prodex**](https://github.com/christiandoxa/prodex) | 64 | Registers the active Codex conversation and working directory for restoration through OSC 7577. | — | — | — |
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 54 | Imports Herdr tabs, splits, folders, and chats into Rex and auto-resumes 17 coding agents after server restarts (Shell, Homebrew). | 17 (Codex, OpenCode+) | Auto (Rex restart, hooks) | Layout, History, Cwd |
| [**cgranier/encore**](https://github.com/cgranier/encore) | 41 | Captures local Herdr pane session IDs and restores them with Hyprland workspaces. | — | — | — |
| [**sparkfabrik/sparkdock**](https://github.com/sparkfabrik/sparkdock) | 25 | Resumes Claude Code and Codex in their original Herdr terminals after a reboot. | — | — | — |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 17 | Saves and relaunches layouts, allowlisted programs, and 5 agent chats daemon-free via Rust TUI plugin or app mod, with TUI/app migration. | 5 (Claude, Codex, Gemini+) | Auto (events/hooks), Manual | Layout, History, Cwd, Progs |
| [**subils/Comeback**](https://github.com/subils/Comeback) | 6 | Gives Herdr Core a resume command so it can reopen a Claude Code conversation after a restart. | — | — | — |
| [**ozandogrultan/opencode-sesh**](https://github.com/ozandogrultan/opencode-sesh) | 5 | Searches OpenCode sessions across projects and resumes them in new Herdr spaces. | — | — | — |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free 150-500 MB each, keeping panes open to resume via a Go popup panel or CLI. | Claude Code, Codex, OpenCode | Manual (panel/CLI/actions) | History, Cwd, Pane mapping |
| [**buzzer-re/Oh-My-C**](https://github.com/buzzer-re/Oh-My-C) | 4 | Opens a fork of an Oh My C coding session in a new Herdr tab or pane. | — | — | — |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Snapshots tabs, splits, commands, and Claude Code chats via Python mod and TUI plugin, with pane previews and systemd pre-sleep auto-save. | Claude Code | Manual, systemd pre-sleep | Layout, History, Cwd, Cmds |

**[All 59 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-restore-agent-resume-and-session-forks)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=workspace-restore-agent-resume-and-session-forks)

### Multi-plugin bundles, icons and themes

*5 projects. Multi-plugin suites, color themes, and icon packs extend and style Herdr terminal and desktop workspaces.*

| Project | Stars | What it does | Bundle Contents | Herdr Surface | Install Method |
|---|--:|---|---|---|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Bundles 5 Rust TUI plugins sharing a herdr-client socket API: agent inbox, fzf/commands.toml palette, git-glance popup, runner, and zen mode. | 5 Rust TUI plugins | Herdr TUI | just (via plugins.py) |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Provides Flexoki light and dark JSON themes for Herdr desktop (v0.1.18) plus auto, light, and dark 19-token TOML palettes for the TUI (v0.9.0). | 5 themes (2 JSON, 3 TOML) | App 0.1.18 + TUI 0.9.0 | make install / install-tui |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Unifies 8 bash plugins (hub, inbox, dispatch, fleet, landing, second opinion, stuck detector, cleanup) with live counts and desktop app mods. | 8 bash plugins + app mods | Terminal + Desktop App | herdr plugin install / link |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#multi-plugin-bundles-icons-and-themes)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=multi-plugin-bundles-icons-and-themes)

### Git worktree and multi-repo workspace tools

*23 projects. Helpers that automate Git worktree setup, dependency prep, PR checkouts, and Herdr workspaces.*

| Project | Stars | What it does | Auto-Setup | Herdr Workspace | Cleanup / Merge |
|---|--:|---|---|---|---|
| [**kenn-io/kwt**](https://github.com/kenn-io/kwt) | 43 | Opens Git worktree workspaces in Herdr Core and tracks each agent’s status. | — | — | — |
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Registers a JS/Python3 git post-checkout hook (preserving Husky) to copy .env/.vscode/, run async setup commands, and add a Herdr app panel. | post-checkout: .env + cmds | No (companion app panel) | Hook uninstall only |
| [**cephalofoil/kitt**](https://github.com/cephalofoil/kitt) | 2 | Assigns each ticket a worktree, dedicated ports and a Herdr agent. | — | — | — |
| [**chriskang0917/worktree-console**](https://github.com/chriskang0917/worktree-console) | 2 | Coordinates agent sessions across multiple repositories and worktrees from a single Herdr tab. | — | — | — |
| [**eli0shin/repos**](https://github.com/eli0shin/repos) | 1 | Opens Git worktrees as persistent Herdr Core spaces and lets you rename or close them. | — | — | — |
| [**Sebastian-hass/herdr-claude-config**](https://github.com/Sebastian-hass/herdr-claude-config) | 1 | Tracks worktrees and pull requests created by each Claude Code agent in Herdr. | — | — | — |
| [**cofferdamxyz/lockkeeper**](https://github.com/cofferdamxyz/lockkeeper) | 1 | Tracks overlapping file claims and launches work in a Herdr terminal. | — | — | — |

**[All 23 projects →](catalog/05-worktrees-sessions-and-editors.md#git-worktree-and-multi-repo-workspace-tools)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=git-worktree-and-multi-repo-workspace-tools)

### Live diff reviewers and turn checkpoints

*10 projects. Live diff reviewers and turn checkpoints for inspecting, annotating, and sending feedback on agent edits.*

| Project | Stars | What it does | Review Mode | Agent Feedback | Surface |
|---|--:|---|---|---|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 1,038 | Annotates Git, jj, and hg diffs, files, and plans in a Go TUI with word-diff, blame gutter, and Claude Code, Codex, OpenCode, and Pi plugins. | Inline line/file annotations | Structured stdout on quit | TUI tab/split, app overlay |
| [**aduverger/lumiere**](https://github.com/aduverger/lumiere) | 55 | Sends line comments from a terminal diff to coding agents it discovers through Herdr Core. | — | — | — |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Folds reviewed hunks across turns for Claude Code and Codex in Rust, with line threads, browser/phone Explore, and run-ahead forking. | Folded hunks & line threads | Thread replies & Explore | Herdr TUI & browser Explore |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Snapshots the working tree at Herdr turn boundaries via a TypeScript Hunk extension, reloading Hunk --watch with C/x/X/S checkpoint keys. | Turn-boundary checkpoints | Hunk notes (c) & CLI | Hunk live window (TUI ext) |
| [**hosenur/onlydiffs**](https://github.com/hosenur/onlydiffs) | 2 | Sends diff feedback to agents in matching local or remote herdr-core terminals. | — | — | — |

**[All 10 projects →](catalog/05-worktrees-sessions-and-editors.md#live-diff-reviewers-and-turn-checkpoints)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=live-diff-reviewers-and-turn-checkpoints)

### Git status, pull request and issue panels

*8 projects. Monitor multi-repo Git status, edit and stage diffs, manage PRs and issues, and badge session PRs in Herdr.*

| Project | Stars | What it does | Git & PR | Herdr Surface | Stack & Deps |
|---|--:|---|---|---|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 148 | Monitors multi-repo branches, worktrees, diffs, and stashes in a Rust ratatui TUI or VS Code extension, opening or focusing live Herdr panes. | Multi-repo diffs, stashes | TUI/VS Code (detects Herdr) | Rust (crates.io/install.sh) |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 81 | Replaces Herdr's Changes panel with grouped Git status, syntax-highlighted diffs, inline staging and commits, branch logs, and Neovim editing. | Status, diffs, MD/img, logs | Changes panel & TUI split | Rust; nvim (inline edit) |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists open GitHub, GitLab, and self-hosted PRs/MRs and issues with checks in a Herdr side pane to merge, close, or run agent review and fixes. | GitHub/GitLab PRs & issues | Side pane (TUI & desktop) | JavaScript (Herdr plugin) |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks Claude Code and Codex sidebar rows with open, merged, or closed PR icons via gh and adds a Changes PR split and workspace/session tree. | Session PR badges & tree | Sidebar $pr & right split | Rust; gh, git, Herdr 0.9+ |

**[All 8 projects →](catalog/05-worktrees-sessions-and-editors.md#git-status-pull-request-and-issue-panels)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=git-status-pull-request-and-issue-panels)

### File managers, link openers and in-pane previews

*22 projects. Extract paths and links from panes or transcripts, embed split-pane browsers, and preview diagrams or images.*

| Project | Stars | What it does | Preview Types | Pane Behavior | Dependencies |
|---|--:|---|---|---|---|
| [**qu8n/mddog**](https://github.com/qu8n/mddog) | 659 | Renders Markdown with diagrams and math inside Herdr panes and adapts image sizes to Herdr's graphics limits. | — | — | — |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 82 | Embeds a Rust Chrome split for Claude Code, Codex, OpenCode, or Pi, intercepting local/LAN links and exposing console, network, and screenshots. | Web pages (live view & tabs) | Opens as split beside agent | Herdr >=0.9, Chrome/Chromium |
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 72 | Scans Herdr, tmux, or Rex viewports for disk-verified file:line paths and URLs, picking targets in a Television popup to open in a side split. | Files in tv (optional bat) | Modal popup -> side split | Python 3.11+, fd, nvim, tv |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 9 | Pulls paths and URLs from panes or Claude Code JSONL transcripts into an fzf popup or herdr-app mod to open in browsers, editors, or Finder. | Files in fzf (optional bat) | Popup picker -> tab or GUI | zsh, fzf, jq (optional bat) |
| [**bstellato/pdfview**](https://github.com/bstellato/pdfview) | 5 | Renders PDF pages in Herdr panes despite missing graphics capability responses. | — | — | — |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Watches Claude Code and Codex transcripts to render live Mermaid diagrams and images offline via Kitty graphics or Chromium with zoom and pan. | Mermaid diagrams, images | Plugin tab, split, browser | Node 22.12+, Herdr/Kitty gfx |
| [**mattrobenolt/skink**](https://github.com/mattrobenolt/skink) | 4 | Renders Markdown and graphics inside Herdr terminals and reports document status. | — | — | — |

**[All 22 projects →](catalog/05-worktrees-sessions-and-editors.md#file-managers-link-openers-and-in-pane-previews)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=file-managers-link-openers-and-in-pane-previews)

### Pane navigation, tiled overviews and keybinding helpers

*6 projects. Utilities for navigating panes and workspaces, focusing pane links, and learning Herdr shortcuts.*

| Project | Stars | What it does | Function | Herdr Surface | Language / Install |
|---|--:|---|---|---|---|
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Tracks Herdr key-vs-mouse usage with missed-hotkey toasts, a Learn these progress panel, one-click key binding, and a collapsed shortcut sheet. | Shortcut coach & cheatsheet | App | JavaScript · Herdr mod |
| [**Nathanael-Huaman/gentle-odd**](https://github.com/Nathanael-Huaman/gentle-odd) | 0 | Opens a live task sidebar beside Antigravity and closes it when the session ends. | — | — | — |
| [**irlm/workbench**](https://github.com/irlm/workbench) | 0 | Shares keyboard shortcuts and pickers across Herdr, tmux and Helix. | — | — | — |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | Maps Ctrl+H/J/K/L for prefix-free pane jumps, wraps Ctrl+J/K from grid edges into sidebar workspaces, and shows a top-right position toast. | Pane & workspace navigation | — | JS · herdr plugin install |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#pane-navigation-tiled-overviews-and-keybinding-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=pane-navigation-tiled-overviews-and-keybinding-helpers)

### Sidebar agent grouping, attention and approval overlays

*10 projects. Sidebar trees, fleet overlays, and monitors group agents by workspace and surface waiting, failed, or approval prompts.*

| Project | Stars | What it does | Surface | Attention Cues | Jump & Reply |
|---|--:|---|---|---|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 217 | Groups Claude Code and Codex CLI sessions under workspace and worktree trees in a JS sidebar with sticky done/question cues and 3 idle tiers. | Herdr TUI sidebar plugin | Done/question, 3-tier idle | — |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 116 | Opens Go diff, document, and approval prompts for Claude Code and Codex, emitting OSC 7501 cues and sending comments, answers, and approvals. | Terminal review & OSC 7501 | OSC 7501 permission/question | Comments, answers, approvals |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 78 | Surfaces Field Status and agents needing attention in a Python TUI tab or hc desktop pane, jumping to panes or launching new agents via CLI. | Workspace tab & hc pane | Needs you & Field Status | Jump to pane, launch agent |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Tracks slow zsh/bash/fish commands in Rust across TUI and desktop sidebars with timers, sticky errors, 20s auto-clear, and keylock 🔒 badges. | TUI & desktop sidebar | Sticky errors, timer, 🔒 | — |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Renders a Rust workspace fleet view and Claude Code/Codex session graphs in overlays, splits, or tabs with a failure lens and focus restore. | TUI fleet, overlay/split/tab | Failure lens & hook checks | Open graph, restore focus |

**[All 10 projects →](catalog/05-worktrees-sessions-and-editors.md#sidebar-agent-grouping-attention-and-approval-overlays)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=sidebar-agent-grouping-attention-and-approval-overlays)

### Automatic tab and workspace namers

*10 projects. Tools that rename Herdr tabs, panes, and workspaces from Git branches, processes, session titles, or AI summaries.*

| Project | Stars | What it does | Naming Source | Targets Renamed | LLM / Local |
|---|--:|---|---|---|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 324 | Derives Herdr tab and pane titles via a Go plugin from Git branches, processes, or agent topics for 6 agents with no LLM, keeping custom names. | Git, process, agent topic | Herdr tabs & panes | Local heuristics (no LLM) |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 79 | Summarizes pane tasks to name local/remote tabs and workspaces via Pi, OpenCode, or OpenAI-compatible APIs and local rules in a Bun LaunchAgent. | AI summary & process rules | Local/remote tabs/workspaces | Pi, OpenCode, OpenAI-compat |
| [**JungleM0nkey/agent-roster**](https://github.com/JungleM0nkey/agent-roster) | 0 | Assigns bird names and session-derived roles to agents running under herdr-core. | — | — | — |
| [**exocognition-labs/herdr-autotitle**](https://github.com/exocognition-labs/herdr-autotitle) | 0 | Names Claude Code and Antigravity sessions while preserving explicit terminal titles. | — | — | — |
| [**vksir/pi-extensions**](https://github.com/vksir/pi-extensions) | 0 | Renames Herdr tabs when Pi sessions start, resume or change names. | — | — | — |

**[All 10 projects →](catalog/05-worktrees-sessions-and-editors.md#automatic-tab-and-workspace-namers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=automatic-tab-and-workspace-namers)

### Quota, context and system resource monitors

*12 projects. Sidebar meters, status bars, and panes track agent context, provider quotas, API spend, and system CPU, RAM, or disk.*

| Project | Stars | What it does | Metrics | Providers | Display Surface |
|---|--:|---|---|---|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 79 | Tracks pane context %, cache hit rates, 5h/7d/30d quotas, toast warnings, and PAYG API spend in Go from local logs every 15s or per turn. | Context, cache, quota, cost | Claude, Codex +4, PAYG APIs | Sidebar, pane, TUI plugin |
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 36 | Measures per-space CPU% and RAM%, battery, and disk every 5s in Rust on Linux, macOS, and Windows, folding worktrees into parent totals. | CPU%, RAM%, battery, disk | — | Sidebar, bar, pane, title |
| [**wosonday/agmag**](https://github.com/wosonday/agmag) | 2 | Tracks context usage and subscription reset times across Herdr Core agent sessions. | — | — | — |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 2 | Groups context into <25%/25–50%/>50% pills in a 32px panel with hover token counts and click-to-jump using Python stdlib dock.py. | Context % buckets & tokens | Claude, Codex, Antigravity | Sidebar panel, float window |
| [**mulatta/herdr-queue**](https://github.com/mulatta/herdr-queue) | 0 | Records prompt cache and usage snapshots for each Herdr terminal. | — | — | — |

**[All 12 projects →](catalog/05-worktrees-sessions-and-editors.md#quota-context-and-system-resource-monitors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=5&sub=quota-context-and-system-resource-monitors)

---

## 6. Apps, clients and installation

*567 projects in 22 subcategories. Desktop, mobile and web clients, companion apps and installers for herdr-core.* Full list: [catalog/06-apps-and-installation.md](catalog/06-apps-and-installation.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6).

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**nix-community/home-manager**](https://github.com/nix-community/home-manager) | 10,677 | Configures Herdr Core and the desktop app through Home Manager, including declarative terminal settings. |
| [**yetone/alma**](https://github.com/yetone/alma) | 8,038 | Shows Claude Code, Codex and Pi sessions as chats you can answer from your desktop or phone. |
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,510 | Manages Herdr 1/2 and tmux sessions with bundled herdr-core, Git worktrees, split panes, unified diffs, PRs, browser previews, and mods. |
| [**ovis-sh/ovis**](https://github.com/ovis-sh/ovis) | 2,510 | Connects a phone or browser to Herdr Core so you can answer coding agents remotely. |
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,450 | Installs daily-updated Herdr app, herdr-core, and TUI alongside Claude Code, Codex, and Amp on macOS and Linux via Nix packages and a devshell. |
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,797 | Tracks Claude Code, Codex, and OpenCode in an installable PWA with push alerts, tappable prompts, git diffs, and WalkyTalky messaging. |
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 1,067 | Supervises Claude Code and Codex across Herdr TUI, Core, Tmux, and Rex on iOS 18+ with QR pairing, encrypted push, and Live Activities. |
| [**kitknox/rootshell**](https://github.com/kitknox/rootshell) | 972 | Splits browser pages beside remote Herdr Core terminals on iPhone and iPad. |
| [**nwverse/persona**](https://github.com/nwverse/persona) | 854 | Drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI across Herdr, Orca, Paseo, and Cindy with one-tap approvals and handoffs. |
| [**h3nock/remux**](https://github.com/h3nock/remux) | 563 | Opens remote Herdr Core spaces as iPhone sessions with separate tabs and panes. |
| [**farlume/termish**](https://github.com/farlume/termish) | 533 | Lists remote Herdr terminals over SSH and attaches to a selected session on Android or iOS. |
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 418 | Relays multi-machine Herdr, herdr-core, herdr-app, and OpenCode agents to a phone web app via WebRTC, Cloudflare Tunnel, or Tailscale. |
| [**goat-si/goat**](https://github.com/goat-si/goat) | 227 | Bundles herdr-core with the server for supervising coding agents across desktop and mobile. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 172 | Connects iPhone, iPad, and Android to Herdr for Claude Code, Codex, OpenCode, Pi, and Antigravity CLI with chat, change review, and opt-in push. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 160 | Renders Luau desktop apps in Rust and GPUI with live hot-reload for splits, toolbars, explorer, and diffs, plus one-click herdr-core setup. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 157 | Pipes hc JSON-RPC over a Noise E2EE mesh to sync spaces, panes, and status-grouped agent sessions across Electron, browser PWA, and phones. |
| [**minchenlee/c9watch**](https://github.com/minchenlee/c9watch) | 144 | Tracks agent launches and messages between Herdr terminals in a Mac dashboard using session transcripts. |
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 136 | Aggregates local and SSH Herdr hosts on desktop or phone to monitor and answer agents across Town, Board, Spaces, Files, Changes, and Chat. |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 126 | Controls herdr-core locally or via SSH in a Rust TUI sharing Herdr configs, with splits, zoom, floating shells, Peek, and SSH image paste. |
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 118 | Renders local/SSH Herdr, tmux, and Zellij sessions in libghostty, sorting waiting agents first, reconnecting SSH, and creating kwt worktrees. |

### Native macOS terminal clients

*20 projects. Native macOS apps for Herdr and herdr-core terminal sessions with attention tracking, host switching, and workspace tools.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | UI & Engine | hc & SSH | Built-in Extras |
|---|--:|---|---|---|---|
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 118 | Renders local/SSH Herdr, tmux, and Zellij sessions in libghostty, sorting waiting agents first, reconnecting SSH, and creating kwt worktrees. | Swift, libghostty 1.4.0 | Herdr, tmux, Zellij; SSH | Git worktrees via kwt |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 64 | Composes Ghostty, browser, and Markdown panels in spatial herdr-core workspaces with a c11 hc CLI adapter, agent skills, and sidebar alerts. | Swift, Ghostty panels | herdr-core (hc), c11 hc CLI | Browser, Markdown panels |
| [**rarce/wooloo**](https://github.com/rarce/wooloo) | 14 | Connects in SwiftUI to local/SSH Herdr Spaces with sounds, toasts, unread marks, file/Markdown editing, Git diffs, and ssh -L port forwarding. | Swift, SwiftUI | Herdr server, SSH (-L fwd) | File editor, Git diff, MD |
| [**zhengbuqian/yahui**](https://github.com/zhengbuqian/yahui) | 13 | Shows local and remote Herdr agents as chats on Mac, iPhone and iPad. | — | — | — |
| [**Rinai-R/karas**](https://github.com/Rinai-R/karas) | 6 | Keeps macOS coding agents working in herdr-core after the Karas window closes. | — | — | — |
| [**saadshahd/roundup**](https://github.com/saadshahd/roundup) | 5 | Brings the next agent awaiting your attention into focus on macOS. | — | — | — |
| [**MelvinSDRS/swiftr**](https://github.com/MelvinSDRS/swiftr) | 3 | Adds a native Mac chat view for agents running in Herdr Core. | — | — | — |

**[All 20 projects →](catalog/06-apps-and-installation.md#native-macos-terminal-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=native-macos-terminal-clients)

### Herdr app forks and custom builds

*40 projects. Downstream Herdr forks and patched builds add custom workspace panes, native previews, code review, or new OS targets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Key Changes | Target OS | Install / Build |
|---|--:|---|---|---|---|
| [**yuandaimaahao/herdr2**](https://github.com/yuandaimaahao/herdr2) | 24 | Adds session forks and side conversations to a separate Herdr desktop build. | — | — | — |
| [**matmanna/dactyl**](https://github.com/matmanna/dactyl) | 12 | Runs Herdr layouts and mods in a desktop terminal with shortcuts for managing remote sessions. | — | — | — |
| [**NakiriYuuzu/Yuzora**](https://github.com/NakiriYuuzu/Yuzora) | 8 | Runs persistent Claude Code, Codex, and Pi sessions with yuzora-shell-tabs splits for IntelliJ-style Git, editing, databases, and SSH/SFTP. | Git, editor, DB & SSH splits | macOS, Win, Linux (exp.) | GitHub Releases (v0.1.4) |
| [**ruchira-edirisinghe/zendr**](https://github.com/ruchira-edirisinghe/zendr) | 3 | Packages a Herdr desktop app, daemon, and TUI adding an agent status sidebar, notifications drawer for waiting agents, and code reviewer. | Notifications & code review | Win x64/ARM64, macOS ARM64 | Release zip + install.ps1 |
| [**BAKGODU/herdr-app**](https://github.com/BAKGODU/herdr-app) | 1 | Adds conversation tabs, browser viewing and Korean menus to Herdr. | — | — | — |
| [**zecod/atrous**](https://github.com/zecod/atrous) | 1 | Bundles a separate core with a Herdr fork that imports your existing layouts. | — | — | — |
| [**obqyuxi/herdr-universal-preview**](https://github.com/obqyuxi/herdr-universal-preview) | 1 | Patches Herdr v0.1.14 with nativeView previews (PDFKit/Quick Look/AVKit), CEF Chromium browser, tabs-plus, and an encrypted HarmonyOS bridge. | nativeView API, ddup-bridge | macOS (Apple Silicon) | Build from source only |
| [**inawafalm/Perla**](https://github.com/inawafalm/Perla) | 0 | Extends the Herdr Mac app with remote terminal access from iPhone and iPad. | — | — | — |
| [**johnnyjack123/herdr-windows-arm64**](https://github.com/johnnyjack123/herdr-windows-arm64) | 0 | Builds native Windows ARM64 releases of the Herdr desktop app and herdr-core from upstream sources. | — | — | — |

**[All 40 projects →](catalog/06-apps-and-installation.md#herdr-app-forks-and-custom-builds)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=herdr-app-forks-and-custom-builds)

### Desktop agent-team and chat apps

*38 projects. Desktop clients for managing Herdr agent chats, attention queues, Kanban boards, and team dockets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Primary UX | Platforms | Tech Stack |
|---|--:|---|---|---|---|
| [**yetone/alma**](https://github.com/yetone/alma) | 8,038 | Shows Claude Code, Codex and Pi sessions as chats you can answer from your desktop or phone. | — | — | — |
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 112 | Turns Claude, Codex, pi, Antigravity, and Grok tabs into Markdown chats with a Needs-you queue, Overview grid, and a Tailscale mobile page. | Chat, Needs-you, tab cards | macOS, Linux (Herdr mod) | Swift, SwiftUI |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 47 | Runs Claude, Codex, Cursor, agy, and pi in restart-safe herdr-core PTYs from Kanban cards with Git worktrees, YAML workflows, and diff review. | Kanban, Daily Briefing, PTYs | macOS, Linux, Android | Rust, libghostty-vt, SQLite |
| [**MoatCast/Assieme**](https://github.com/MoatCast/Assieme) | 16 | Runs Claude Code and Codex teams in separate Git worktrees on a fork of Herdr Core. | — | — | — |
| [**donovan-ratefison/toko**](https://github.com/donovan-ratefison/toko) | 10 | Sends a desktop board card to a Herdr agent and links the reply back to the original card. | — | — | — |
| [**glows777/Vela**](https://github.com/glows777/Vela) | 7 | Combines multi-machine Herdr sessions with project files and an iPhone companion. | — | — | — |
| [**conrader/swarmhub**](https://github.com/conrader/swarmhub) | 6 | Runs agent teams on a Mac or SSH host with separate Git worktrees for parallel helpers. | — | — | — |
| [**vst93/roost**](https://github.com/vst93/roost) | 5 | Combines live Herdr Core sessions with saved Claude Code, Codex and Pi conversations. | — | — | — |
| [**captjt/wheelhouse**](https://github.com/captjt/wheelhouse) | 5 | Records Claude, Codex, Antigravity, and Pi on Herdr and Rex as signed dockets with phone chat, blind PR reviews, and Linear-triggered builds. | Dockets, inbox, team share | macOS (+ mobile web UI) | Rust, SwiftUI, mobile web |

**[All 38 projects →](catalog/06-apps-and-installation.md#desktop-agent-team-and-chat-apps)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=desktop-agent-team-and-chat-apps)

### Windows, Linux and cross-platform desktop clients

*51 projects. Desktop, browser, and TUI clients run Herdr and herdr-core workspaces across Windows, Linux, macOS, and phones.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Platforms | Tech Stack | herdr-core / SSH |
|---|--:|---|---|---|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,510 | Manages Herdr 1/2 and tmux sessions with bundled herdr-core, Git worktrees, split panes, unified diffs, PRs, browser previews, and mods. | macOS, Linux, Windows | Rust, GPUI | Herdr 1 & 2, SSH, tmux |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 160 | Renders Luau desktop apps in Rust and GPUI with live hot-reload for splits, toolbars, explorer, and diffs, plus one-click herdr-core setup. | — | Rust, GPUI (Rune), Luau | herdr-core (1-click) |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 157 | Pipes hc JSON-RPC over a Noise E2EE mesh to sync spaces, panes, and status-grouped agent sessions across Electron, browser PWA, and phones. | Desktop, Browser, Phone | TS, Electron, libghostty | hc JSON-RPC / Noise mesh |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 126 | Controls herdr-core locally or via SSH in a Rust TUI sharing Herdr configs, with splits, zoom, floating shells, Peek, and SSH image paste. | Linux, macOS (x64/arm64) | Rust (TUI) | herdr-core, local & SSH |
| [**qiudaomao/Retty**](https://github.com/qiudaomao/Retty) | 49 | Opens Rex and herdr-core sessions in one desktop client that shares layouts with the Herdr app. | — | — | — |
| [**kanivet-ai/kanivet-oss**](https://github.com/kanivet-ai/kanivet-oss) | 36 | Pairs cluster logs with persistent Herdr terminals and Git reviews in project spaces. | — | — | — |
| [**lukeed/rodeo**](https://github.com/lukeed/rodeo) | 26 | Provides a Rust terminal UI client for herdr-core on Linux and macOS using Herdr TUI keybindings and styling. Shares spaces, tabs, and split panes live with the Herdr app while supporting remote machines, worktrees, popups, copy mode, and Kitty graphics. | — | — | — |
| [**getshepherd/shepherd**](https://github.com/getshepherd/shepherd) | 18 | Tracks Claude Code and Codex wait durations and macOS notification approvals for Herdr workspaces with folded worktrees, diffs, and a file tree. | macOS, Linux | Rust, GPUI, libghostty-vt | Herdr TUI, exp. hc, SSH |
| [**moonframehq/moonmux**](https://github.com/moonframehq/moonmux) | 8 | Runs a native Rust and GPUI desktop client on macOS, Linux, and Windows that keeps terminal and coding-agent sessions persistent in herdr-core or tmux. Provides spaces, split panes, an attention-grouped agents sidebar, Files and Changes panels, and live Luau customization. | — | — | — |
| [**Gudals0320/atrium**](https://github.com/Gudals0320/atrium) | 7 | Shows live herdr-core agent terminals and repository states on a Windows infinite canvas. | — | — | — |
| [**atleugim/visr**](https://github.com/atleugim/visr) | 6 | Opens persistent Herdr Core terminals in a native macOS and Windows client. | — | — | — |

**[All 51 projects →](catalog/06-apps-and-installation.md#windows-linux-and-cross-platform-desktop-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=windows-linux-and-cross-platform-desktop-clients)

### Desktop tray and Linux bar widgets

*11 projects. System-tray, overlay, and Linux bar widgets that surface live Herdr agent states and jump to active panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Target / Surface | Tracked Scope | Jump Target |
|---|--:|---|---|---|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 65 | Displays an urgency-colored server badge in the QML Omarchy bar, listing local and saved SSH sessions so clicking any row opens that agent. | Omarchy bar (QML) | Local + SSH Herdr servers | Click row/agent to open |
| [**arqueon/dux-herdr-fleet**](https://github.com/arqueon/dux-herdr-fleet) | 2 | Monitors agents across machines and handles requests from a Dux Shell popup. | — | — | — |
| [**Odonno/linux-shells**](https://github.com/Odonno/linux-shells) | 1 | Counts Herdr agents by status in a custom Hyprland desktop widget. | — | — | — |
| [**tekiomo/gnome-herdr-indicator**](https://github.com/tekiomo/gnome-herdr-indicator) | 0 | Marks waiting and finished Herdr agents with different colored dots in the GNOME top bar. | — | — | — |
| [**typhoon1217/omaafk**](https://github.com/typhoon1217/omaafk) | 0 | Overlays live Herdr agent status on Omarchy screensavers across all connected machines. | — | — | — |

**[All 11 projects →](catalog/06-apps-and-installation.md#desktop-tray-and-linux-bar-widgets)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=desktop-tray-and-linux-bar-widgets)

### iPhone and iPad clients

*22 projects. Native iOS and iPadOS apps connect to Herdr agents over SSH, Tailscale, or LAN for chat and terminal control.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Transport | UI Mode | Distribution |
|---|--:|---|---|---|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 1,067 | Supervises Claude Code and Codex across Herdr TUI, Core, Tmux, and Rex on iOS 18+ with QR pairing, encrypted push, and Live Activities. | SSH | Chat + live terminal | App Store, TestFlight, Src |
| [**kitknox/rootshell**](https://github.com/kitknox/rootshell) | 972 | Splits browser pages beside remote Herdr Core terminals on iPhone and iPad. | — | — | — |
| [**h3nock/remux**](https://github.com/h3nock/remux) | 563 | Opens remote Herdr Core spaces as iPhone sessions with separate tabs and panes. | — | — | — |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 172 | Connects iPhone, iPad, and Android to Herdr for Claude Code, Codex, OpenCode, Pi, and Antigravity CLI with chat, change review, and opt-in push. | SSH, Tailscale | Chat + remote terminals | App Store, Source |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 11 | Drives Claude, Cursor, and Codex in Herdr TUI or Core on iOS 17+ iPhone and iPad with split views, Compose, dictation, and photo uploads. | SSH, Tailscale | Terminal + Compose/Timeline | TestFlight, Source |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Renders Ghostty-powered terminals for herdr-core on iOS 26+ via Secure Enclave or FIDO2 SSH with herdr spaces, tabs, and one-tap prompt replies. | SSH | Terminal (libghostty-vt) | TestFlight, Source |
| [**cunderw/driverr**](https://github.com/cunderw/driverr) | 10 | Connects iPhone and iPad to herdr and tmux over SSH with native SwiftUI views and a Needs You chat approval inbox. | SSH (herdr & tmux) | SwiftUI chat + terminal | App Store (free) |

**[All 22 projects →](catalog/06-apps-and-installation.md#iphone-and-ipad-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=iphone-and-ipad-clients)

### Android clients

*40 projects. Android apps that monitor Herdr and herdr-core workspaces, inspect terminals or chat feeds, and answer prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Transport | Interface | Reply & Approval |
|---|--:|---|---|---|---|
| [**makefunstuff/herdr-android**](https://github.com/makefunstuff/herdr-android) | 23 | Connects to Herdr and herdr-core via SSH QR pairing to sort tasks, view PR checks, answer approval cards, and open terminal or browser panes. | SSH (e.g. Tailscale) + QR | Task/chat UI + terminal | Approval cards & chat reply |
| [**nimrc/bellterm**](https://github.com/nimrc/bellterm) | 9 | Renders Herdr workspaces and split panes with libghostty-vt over SSH jump hosts, OpenSSH certs, and background needs-input notifications. | SSH + jump hosts & certs | Split panes (libghostty-vt) | Tap agent to jump to pane |
| [**finik/shepherd**](https://github.com/finik/shepherd) | 8 | Auto-detects herdr-core or Herdr TUI sockets over SSH to show a chat-only feed and option pager for Claude Code, Codex, OpenCode, Pi, and muse. | SSH (hc / TUI auto-detect) | Chat & prompt UI (no term) | Option pager, OK & chat |
| [**Captain-Sangam/herdr-remote**](https://github.com/Captain-Sangam/herdr-remote) | 4 | Lets you monitor and unblock Herdr agents on your Mac from Android. | — | — | — |
| [**tajchert/flocket**](https://github.com/tajchert/flocket) | 3 | Connects via ssh host hc connect to federated multi-host machines, pairing a status list with pinch-zoom libghostty terminals and extra keys. | SSH (ssh host hc connect) | Status + libghostty term | Status list -> type in term |
| [**HoneyPaptan/simple**](https://github.com/HoneyPaptan/simple) | 3 | Runs Claude Code, OpenCode, and Cursor via a Go daemon over Tailscale/LAN pinned TLS with diff review, offline queuing, and Allow/Deny alerts. | Tailscale / LAN (Go + TLS) | Chat/diff cards + terminal | Allow/Deny & chat queue |
| [**erikfrish/herdline**](https://github.com/erikfrish/herdline) | 2 | Connects Android to Herdr Core over SSH so you can approve requests and steer agents. | — | — | — |
| [**joojunpapa/yorahm**](https://github.com/joojunpapa/yorahm) | 2 | Resumes Claude Code and Codex sessions on Android through Herdr Core over Tailscale. | — | — | — |
| [**BillJr99/HerdrDroid**](https://github.com/BillJr99/HerdrDroid) | 2 | Monitors and controls Herdr coding agents from an Android device over SSH or SSH over WebSocket. Displays agent transcripts, board status, and usage limits while letting users answer prompts, approve commands, and send tasks from a phone. | — | — | — |

**[All 40 projects →](catalog/06-apps-and-installation.md#android-clients)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=android-clients)

### Cross-platform mobile clients and relays

*31 projects. iOS and Android clients with optional desktop or web views that reach coding agents via direct links, tunnels, or relays.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Platforms | Relay / Transport | Push / Voice / Pair |
|---|--:|---|---|---|---|
| [**ovis-sh/ovis**](https://github.com/ovis-sh/ovis) | 2,510 | Connects a phone or browser to Herdr Core so you can answer coding agents remotely. | — | — | — |
| [**nwverse/persona**](https://github.com/nwverse/persona) | 854 | Drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI across Herdr, Orca, Paseo, and Cindy with one-tap approvals and handoffs. | iOS/Android/Web/Mac/Watch/VP | — | CarPlay voice |
| [**farlume/termish**](https://github.com/farlume/termish) | 533 | Lists remote Herdr terminals over SSH and attaches to a selected session on Android or iOS. | — | — | — |
| [**goat-si/goat**](https://github.com/goat-si/goat) | 227 | Bundles herdr-core with the server for supervising coding agents across desktop and mobile. | — | — | — |
| [**Rinai-R/omp-mobile**](https://github.com/Rinai-R/omp-mobile) | 11 | Opens running OMP sessions on your phone while preserving their Herdr terminals. | — | — | — |
| [**qiudaomao/retty-mobile**](https://github.com/qiudaomao/retty-mobile) | 10 | Connects phones and tablets to remote Herdr Core terminals over SSH. | — | — | — |
| [**Crosery/herdr-pocket**](https://github.com/Crosery/herdr-pocket) | 9 | Links Claude Code, Codex, Gemini CLI, OpenCode, and OMP over encrypted P2P to a split chat/xterm workbench with worktrees and voiceprint lock. | iOS/Android/Harmony/Desk/Web | Host daemon + relay + P2P | Voice, 7-state notices |
| [**osuki-dev/muqun-desktop**](https://github.com/osuki-dev/muqun-desktop) | 8 | Connects Muqun on your phone directly to terminals running on the desktop gateway’s bundled Herdr Core. | — | — | — |

**[All 31 projects →](catalog/06-apps-and-installation.md#cross-platform-mobile-clients-and-relays)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=cross-platform-mobile-clients-and-relays)

### macOS menu bar agent trackers

*19 projects. Swift macOS menu bar trackers that surface Herdr agent states and jump straight to agent panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Agents | Click-to-Jump | Sound & Alerts |
|---|--:|---|---|---|---|
| [**minchenlee/c9watch**](https://github.com/minchenlee/c9watch) | 144 | Tracks agent launches and messages between Herdr terminals in a Mac dashboard using session transcripts. | — | — | — |
| [**runta-dev/fennec**](https://github.com/runta-dev/fennec) | 40 | Tracks local Herdr agents alongside cloud sessions in the Fennec menu bar on macOS. | — | — | — |
| [**lucax88x/wentsketchy**](https://github.com/lucax88x/wentsketchy) | 8 | Shows local and remote Herdr agents as status indicators in SketchyBar. | — | — | — |
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Tracks Herdr TUI and herdr-core streams in a SwiftUI/AppKit menu bar app, rolling up sub-agents and jumping to Herdr, Ghostty 1.4+, or Kero. | Herdr TUI, herdr-core | Herdr, Ghostty 1.4+, Kero | — |
| [**olohmann/herdr-core-bar**](https://github.com/olohmann/herdr-core-bar) | 2 | Subscribes to local and remote herdr-core events on macOS 27+ for 8 agents with Copilot credits, shared read state, and Recent/By Space sort. | Copilot, Claude, Codex +5 | Focuses pane & terminal | Sends notifications |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Displays braille spinner, !N, and ✓N indicators on macOS 14+ with 5 grouped states, remote machine/task/age rows, and Reduce Motion support. | Herdr.app, herdr-core | Opens agent in Herdr.app | — |
| [**akiarostami/herdbar**](https://github.com/akiarostami/herdbar) | 1 | Tracks Claude Code on macOS 15+ with color-coded counts, expandable messages, custom banners, per-kind sounds, and per-agent mute rules. | Claude Code (herdr-core) | Click/shortcut; read-only | Banners, alerts, sounds |

**[All 19 projects →](catalog/06-apps-and-installation.md#macos-menu-bar-agent-trackers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=macos-menu-bar-agent-trackers)

### macOS notch panels and floating widgets

*15 projects. MacBook notch panels and floating overlays for watching, focusing, and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Anchor | Reply / Approve | Agents |
|---|--:|---|---|---|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 34 | Displays running, waiting, and blocked counts in a liquid-glass notch or pill with Metal ripple, Herdr/Ghostty/tmux focus, rename, and kill. | Notch drop / floating pill | No (focus, rename, kill) | Claude, OpenCode, Codex +2 |
| [**monotykamary/reflex**](https://github.com/monotykamary/reflex) | 18 | Routes requests to Herdr agents from a Mac sidebar or phone. | — | — | — |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Expands in 0.1s from a macOS 13+ notch or menu bar with breathing edge glows to approve permissions and answer AskUserQuestion prompts. | Notch Island / menu-bar | Yes (approve, multi-select) | Herdr, Claude Code |
| [**kpostaagasi/bloodynotch**](https://github.com/kpostaagasi/bloodynotch) | 1 | Shows remote Herdr Core agents alongside local sessions in the MacBook notch. | — | — | — |
| [**maheshauti96/Limbo**](https://github.com/maheshauti96/Limbo) | 1 | Jumps from a floating Mac session list to the matching Claude terminal in Herdr. | — | — | — |
| [**MomoChenisMe/flockbell**](https://github.com/MomoChenisMe/flockbell) | 0 | Shows which Herdr agents are waiting, working or finished in the MacBook notch. | — | — | — |

**[All 15 projects →](catalog/06-apps-and-installation.md#macos-notch-panels-and-floating-widgets)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=macos-notch-panels-and-floating-widgets)

### Web workbenches and agent boards

*34 projects. Browser status boards and web workbenches for tracking, answering, and jumping to local or remote Herdr agent sessions.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Core Views | Hosts | Stack |
|---|--:|---|---|---|---|
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 136 | Aggregates local and SSH Herdr hosts on desktop or phone to monitor and answer agents across Town, Board, Spaces, Files, Changes, and Chat. | Town, Board, Term, Files+ | Local + SSH (Unix & Win) | TypeScript / Node.js 22+ |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 47 | Tracks local Herdr, Ovis, and Claude Code panes on a board, flagging needs-input, active, quiet, or finished states to jump to a pane on click. | Status board (pane jump) | Local only | JavaScript / Node.js |
| [**normannoble/GoAgentic**](https://github.com/normannoble/GoAgentic) | 34 | Starts Claude agents in the current Herdr space from a web dashboard. | — | — | — |
| [**ryanlanciaux/agent-feed**](https://github.com/ryanlanciaux/agent-feed) | 8 | Delegates threaded feed requests to parallel workers running in Herdr Core. | — | — | — |
| [**Akshitzz/pikka**](https://github.com/Akshitzz/pikka) | 4 | Tracks Claude Code permission requests across machines using Herdr terminal labels. | — | — | — |
| [**ChrisSku/briardr**](https://github.com/ChrisSku/briardr) | 2 | Steers Herdr, Claude Code, and Codex agents in a PWA with live terminal peeking, file/PDF views, Git diff comments, dev Preview, and Web Push. | Board, Term, Diffs, Preview | Single host (Mac/Linux) | Rust + Svelte (PWA) |
| [**Lineance/studyboard**](https://github.com/Lineance/studyboard) | 1 | Launches study agents from Herdr templates alongside an Obsidian revision dashboard. | — | — | — |
| [**JayCJP/DevTaskConsole**](https://github.com/JayCJP/DevTaskConsole) | 1 | Opens each TAPD story’s development service in a dedicated Herdr tab. | — | — | — |
| [**tonylampada/aimeros**](https://github.com/tonylampada/aimeros) | 1 | Pairs each Herdr space’s conversation with live terminal panes in a browser. | — | — | — |

**[All 34 projects →](catalog/06-apps-and-installation.md#web-workbenches-and-agent-boards)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=web-workbenches-and-agent-boards)

### Phone web dashboards and chat apps

*32 projects. Phone-friendly web dashboards, chat UIs, and control pads for monitoring Herdr agents and replying to prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | UX Style | Reply & Voice | Transport & Auth |
|---|--:|---|---|---|---|
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,797 | Tracks Claude Code, Codex, and OpenCode in an installable PWA with push alerts, tappable prompts, git diffs, and WalkyTalky messaging. | Dashboard + chat | Buttons, keys, Whistle voice | Tailscale tailnet |
| [**luiscleto/shepherdr**](https://github.com/luiscleto/shepherdr) | 28 | Monitors Herdr TUI and desktop spaces by status, opens real terminals, and previews, downloads, or deletes files via shepherdr share. | Status dashboard + terminal | Text, shortcuts & files | Tailnet/loopback + passkeys |
| [**lntvan166/paddock**](https://github.com/lntvan166/paddock) | 8 | Triages Herdr agents as needs-you, working, or idle in a PWA with slash autocomplete, push or Telegram alerts, and HTML, PDF, or image viewing. | Grouped triage dashboard | Buttons, keys, text, images | Tailscale or tunnel + code |
| [**arcnessai/arcdr**](https://github.com/arcnessai/arcdr) | 6 | Mirrors Herdr's sidebar tree, stage colors, spaces, tabs, and Claude Code mod annotations in a PWA with QR pairing and tap-to-answer replies. | Herdr sidebar list + chat | Tap-to-answer choices | Tailscale HTTPS (tailnet) |
| [**AnnasCookies/bordr**](https://github.com/AnnasCookies/bordr) | 6 | Renders 7 harnesses in a push PWA as split-pane terminals or chat with folded tool calls and VS Code highlighting, pinning blocked agents. | Chat + list + terminal mode | Tap, text, dictate, keys | Tailscale (multi-host SSH) |
| [**lru0612/herdr-mobile**](https://github.com/lru0612/herdr-mobile) | 3 | Continues Pi and Antigravity conversations in a mobile browser connected to Herdr Core. | — | — | — |
| [**Yubo-Cao/thyra**](https://github.com/Yubo-Cao/thyra) | 2 | Opens Herdr Core terminals and agent conversations in a browser or a phone’s home screen web app. | — | — | — |
| [**bborn/afkterm**](https://github.com/bborn/afkterm) | 2 | Streams Herdr terminals to a phone browser over Tailscale with Claude chat controls. | — | — | — |

**[All 32 projects →](catalog/06-apps-and-installation.md#phone-web-dashboards-and-chat-apps)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=phone-web-dashboards-and-chat-apps)

### Self-hosted web terminals and session sharing

*17 projects. Self-hosted web terminals and mobile relays share and control Herdr and herdr-core sessions remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Access Control | Transport | Self-Host Stack |
|---|--:|---|---|---|---|
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 418 | Relays multi-machine Herdr, herdr-core, herdr-app, and OpenCode agents to a phone web app via WebRTC, Cloudflare Tunnel, or Tailscale. | Encrypted; 1-use QR link | WebRTC, CF Tunnel, Tailscale | Go/TS web app + relay |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 87 | Streams Herdr, herdr-core, Claude Code, Codex, OpenCode, and GitHub Copilot to a desktop/mobile PWA with a TUI plugin to open and share panes. | — | — | Go 1.26 + React 19; Docker |
| [**afloury/wherdr**](https://github.com/afloury/wherdr) | 22 | Connects to herdr-core via HC_SOCKET for live terminals, transcripts, one-tap replies, project boards, autopilot workflows, and Web Push. | Optional passkey lock | hc Unix socket, Tailscale | Node.js 22 + Nuxt / TS PWA |
| [**MaximilianKhan/openbeast**](https://github.com/MaximilianKhan/openbeast) | 9 | Keeps agents running in herdr-core between visits to the phone console. | — | — | — |
| [**lightless233/limpet**](https://github.com/lightless233/limpet) | 3 | Serves Linux and WSL2 Herdr Core terminals to desktop and mobile browsers. | — | — | — |
| [**DanielFGray/herdr-web**](https://github.com/DanielFGray/herdr-web) | 2 | Opens Herdr spaces, tabs and panes in desktop and mobile browsers. | — | — | — |

**[All 17 projects →](catalog/06-apps-and-installation.md#self-hosted-web-terminals-and-session-sharing)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=self-hosted-web-terminals-and-session-sharing)

### Hardware controllers, wearables and desk displays

*28 projects. Monitor and steer Herdr agents from desk displays, mice, game controllers, and wearables.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | Hardware | Controls & Feedback | Companion Daemon |
|---|--:|---|---|---|---|
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | Renders cross-host Herdr states, heatmaps, and Claude/Codex usage limits on a Wi-Fi ESP32-S3 3.5" touch panel with tap-to-open bell alerts. | ESP32-S3 3.5" touch display | Touch, color states, bell | Herdr mod (mod/herdr-assist) |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 6 | Navigates Herdr panes and approves prompts via Bluetooth DualShock 4 with rumble, orange lightbar alerts, and local whisper.cpp voice input. | PlayStation DualShock 4 | D-pad, ✕, rumble, lightbar | herdr-pad helper + Herdr mod |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Steers Herdr sessions from MX Master 4 (no Logi Options+) and ~60 mice via a macOS radial wheel with haptic alerts to jump or answer prompts. | MX Master 4 (+~60 mice) | Buttons, wheel, haptics | macOS menu bar (standalone) |
| [**seamoce/agent-deck**](https://github.com/seamoce/agent-deck) | 2 | Maps physical OpenDeck buttons to agent actions through Herdr Core and the desktop app. | — | — | — |
| [**aliez-ren/pico-term**](https://github.com/aliez-ren/pico-term) | 2 | Connects a PicoCalc handheld to Herdr Core over Wi-Fi to display and control terminals. | — | — | — |
| [**kotler/DeckShep**](https://github.com/kotler/DeckShep) | 2 | Puts Herdr agents on Stream Deck keys alongside desktop chat sessions. | — | — | — |
| [**ar53n/herdr-touchbar**](https://github.com/ar53n/herdr-touchbar) | 1 | Lists live agents on the MacBook Touch Bar and lets you answer blocked prompts with a tap. | — | — | — |
| [**iamneilroberts/linux-coding-deck**](https://github.com/iamneilroberts/linux-coding-deck) | 1 | Maps Herdr agent sessions to LCD keys on a Linux macro pad and starts new sessions from the selected folder. | — | — | — |

**[All 28 projects →](catalog/06-apps-and-installation.md#hardware-controllers-wearables-and-desk-displays)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=hardware-controllers-wearables-and-desk-displays)

### Desktop pets and game-world agent viewers

*21 projects. Animate live Herdr agents as desktop pets, terminal pixel monsters, and 2D/3D village worlds.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does | World / Theme | Controls | Stack / Install |
|---|--:|---|---|---|---|
| [**SloeGin/ShinAzabu**](https://github.com/SloeGin/ShinAzabu) | 8 | Turns Herdr spaces into a miniature office where you can launch agents. | — | — | — |
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Animates live Herdr, Claude Code, Codex, and 4 other agent sessions as 2D Pet Street citizens with Three.js 3D and optional Godot worlds. | 2D Pet Street & 3D village | Settings/tray; 3D explore | Tauri v2, Godot; macOS DMG |
| [**ricardofelixb/ovis-world**](https://github.com/ricardofelixb/ovis-world) | 4 | Gives each connected machine a studio floor with interactive agent desks. | — | — | — |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Renders 16 click-through macOS pets across 5 Herdr states, running to your pointer with ! when blocked and celebrating done with ✓. | 16 Dock-top macOS pets | Click-through; menu bar | Swift; herdr plugin |
| [**fabandrade88/tamagoxtix · herdr**](https://github.com/fabandrade88/tamagoxtix/tree/main/herdr) | 4 | Draws a procedural terminal pixel monster across 91 work, 77 idle, and 36 cheer scenes with git/repo status, token popups, and 12 palettes. | 38x7 terminal pixel monster | herdr actions; slash cmds | Node 18+; herdr / claude |
| [**edjin02/dock-of-doom**](https://github.com/edjin02/dock-of-doom) | 2 | Adds a cat companion to the Mac Dock that patrols Herdr terminals. | — | — | — |
| [**kingdongus/waifu-ade**](https://github.com/kingdongus/waifu-ade) | 2 | Represents agent sessions and worktrees as quests on floating islands in macOS. | — | — | — |

**[All 21 projects →](catalog/06-apps-and-installation.md#desktop-pets-and-game-world-agent-viewers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=desktop-pets-and-game-world-agent-viewers)

### Agent sandboxes, microVMs and remote hosts

*45 projects. Run and isolate Herdr agents in local containers, cloud sandboxes, and remote server images.*

| Project | Stars | What it does | Isolation | Host / Network | Agents |
|---|--:|---|---|---|---|
| [**ChifferCo/woodshed**](https://github.com/ChifferCo/woodshed) | 19 | Adds a cloud development session to the Herdr sidebar through a Woodshed tunnel. | — | — | — |
| [**zekker6/devsandbox**](https://github.com/zekker6/devsandbox) | 18 | Restores agent sessions inside project sandboxes through a filtered Herdr integration. | — | — | — |
| [**feroult/swarmbox**](https://github.com/feroult/swarmbox) | 9 | Isolates 4 agents in rootless Podman on Linux, WSL2, or macOS with sb/wt-* worktrees, herdr-core, :7681 Web Studio, SSH, and Whisper voice. | Rootless Podman 4.3+ | ~/swarmbox; :7681 Web & SSH | Claude, agy, OpenCode, Codex |
| [**omagentic/omarig**](https://github.com/omagentic/omarig) | 7 | Opens a team of agents isolated in a virtual machine as separate tabs in one Herdr space. | — | — | — |
| [**filippolmt/toolbox**](https://github.com/filippolmt/toolbox) | 3 | Runs disposable Debian development environments with Herdr Core and coding agents. | — | — | — |
| [**gschlager/silo**](https://github.com/gschlager/silo) | 2 | Runs Incus development agents in new tabs inside each project’s Herdr space. | — | — | — |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Copies a Herdr worktree to a Prized cloud sandbox, runs Claude Code or Codex in tmux, auto-pauses on pane close, and pulls edits via git apply. | Prized cloud sandbox / box | Worktree cp + git apply; SSH | Claude Code, Codex (tmux) |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provisions sandboxes across 10 cloud providers (Daytona, E2B, Modal) via a TypeScript SDK and CLI with Tailscale SSH and OSC 7501 for Herdr. | Cloud SDK (10 providers) | File cp + Tailscale SSH | — |
| [**zewelor/hbox**](https://github.com/zewelor/hbox) | 1 | Runs Codex in remote OpenShell sandboxes and reconnects through Herdr for local review. | — | — | — |
| [**bond-labs-hq/bond-orchestrator**](https://github.com/bond-labs-hq/bond-orchestrator) | 1 | Registers each Docker run as a Herdr Core machine without opening SSH ports. | — | — | — |

**[All 45 projects →](catalog/06-apps-and-installation.md#agent-sandboxes-microvms-and-remote-hosts)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=agent-sandboxes-microvms-and-remote-hosts)

### Keep-awake and sleep control helpers

*10 projects. Herdr plugins and app mods that prevent system or display sleep via agent watchers, toggles, timers, or schedules.*

| Project | Stars | What it does | OS Support | Triggers & Modes | Surface |
|---|--:|---|---|---|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 5 | Prevents macOS idle sleep via caffeinate -i in zsh for Herdr TUI and app, offering On, Agent, Off, and Schedule modes via panel, badge, or CLI. | macOS only | Agent, schedule, manual | Plugin panel/badge, CLI |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Places a 76px tab-bar button blocking display/idle sleep via caffeinate -d -i, gnome-session-inhibit, or systemd-inhibit until clicked or quit. | macOS, Linux | Manual click toggle | App tab-bar button |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Runs PID-watched caffeinate in Agent (30s linger), Timer, On/Off, and AC modes, adding pmset closed-lid mode with thermal and battery cutoffs. | macOS only | Agent, AC, timer, manual | Toolbar chip, keys, CLI |
| [**SelStrom/herdr-keep-awake**](https://github.com/SelStrom/herdr-keep-awake) | 0 | Adds a coffee cup toggle that keeps your Mac awake while letting the display sleep normally. | — | — | — |
| [**giagara/herdr-mods**](https://github.com/giagara/herdr-mods) | 0 | Adds a coffee-cup button to the Herdr app status bar that keeps a Mac awake with caffeinate while long coding-agent runs finish. Clicking the toggle again restores normal system and display sleep settings. | — | — | — |

**[All 10 projects →](catalog/06-apps-and-installation.md#keep-awake-and-sleep-control-helpers)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=keep-awake-and-sleep-control-helpers)

### Prompt helpers, auto-approvers and credential dialogs

*16 projects. Helpers that save prompt templates, sync instruction files, auto-approve permissions, and hand off interactive prompts.*

| Project | Stars | What it does | Core Function | Safety Rules | Agents |
|---|--:|---|---|---|---|
| [**CiTroNaK/Quick-Access-for-Pass**](https://github.com/CiTroNaK/Quick-Access-for-Pass) | 38 | Shows which Herdr terminal requested an SSH operation in Proton Pass approval prompts on macOS. | — | — | — |
| [**delete-cloud/next-prompt**](https://github.com/delete-cloud/next-prompt) | 7 | Suggests the next prompt in a floating card over Herdr Desktop. | — | — | — |
| [**hiqsol/askpass**](https://github.com/hiqsol/askpass) | 5 | Opens a sudo password prompt in a split above the Herdr pane that requested it. | — | — | — |
| [**b0dea/fortkeep**](https://github.com/b0dea/fortkeep) | 3 | Checks commands sent through hc and herdr-app for risky operations before an agent runs them. | — | — | — |
| [**aryrabelo/gar**](https://github.com/aryrabelo/gar) | 3 | Delegates sudo, ssh, and interactive commands to a human PTY, returning JSON output and exit codes via Herdr gar-run dialogs and hc send. | Human PTY handoff | Human confirm; stop on fail | Any (Herdr / CLI) |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 2 | Syncs ~/.herdr-md/herdr.md across Claude Code, Codex, Gemini, and Grok from a Herdr editor panel with OS file locking and marked blocks. | Instruction sync & log | OS lock, atomic, markers | Claude, Codex, Gemini, Grok |

**[All 16 projects →](catalog/06-apps-and-installation.md#prompt-helpers-auto-approvers-and-credential-dialogs)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=prompt-helpers-auto-approvers-and-credential-dialogs)

### Pane utilities, simulators and service monitors

*11 projects. Run simulators, cluster job monitors, and audio or service utilities directly inside Herdr panes.*

| Project | Stars | What it does | Integration | Controls | Stack & OS |
|---|--:|---|---|---|---|
| [**knu/tfil**](https://github.com/knu/tfil) | 7 | Filters terminal escape sequences automatically when running Codex inside herdr-core. | — | — | — |
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays MP3/AAC radio in Rust without ffplay or mpv, with a 6-mode FFT visualizer, Signal View, and Herdr 0.7+ Agent Planets view. | Plugin (0.7+), socket view | v/z/a/q keys, station search | Rust (symphonia/cpal) |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm/PBS clusters over SSH every 20s with a split-pane job table, log/GPU/action side panel, and $scheduler/$slurm sidebar tokens. | Pane, side panel, tokens | r/q keys, click job actions | Slurm/PBS; Linux/macOS/Win |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds an iOS Simulator split pane without Simulator.app, forwarding input and exposing a herdr-ios agent CLI to build, launch, and read logs. | Split pane, + menu, CLI | Tap, scroll, keys, buttons | Rust; macOS, Xcode, AXe |
| [**thefahien/herdeck**](https://github.com/thefahien/herdeck) | 2 | Turns commands, processes, health checks, JSON APIs, and Prometheus queries into live tabs in a Herdr pane, declared in a TOML file. Also ships a native Herdr app mod that shows the same dashboards. | — | — | — |

**[All 11 projects →](catalog/06-apps-and-installation.md#pane-utilities-simulators-and-service-monitors)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=pane-utilities-simulators-and-service-monitors)

### Nix flakes and system modules

*14 projects. Nix flakes, overlays, Home Manager, and NixOS modules that package, install, and configure Herdr.*

| Project | Stars | What it does | Packages | Outputs | Config Options |
|---|--:|---|---|---|---|
| [**nix-community/home-manager**](https://github.com/nix-community/home-manager) | 10,677 | Configures Herdr Core and the desktop app through Home Manager, including declarative terminal settings. | — | — | — |
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,450 | Installs daily-updated Herdr app, herdr-core, and TUI alongside Claude Code, Codex, and Amp on macOS and Linux via Nix packages and a devshell. | App, core, TUI + agents | Flake, overlays, devshell | — |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Builds herdr-app from source without telemetry or self-update, compiles static musl hc on Linux, and validates 211 TUI settings at build time. | App, core (hc), TUI | Flake, HM, NixOS, overlay | programs.herdr (211 TUI) |
| [**rodeyseijkens/herdr-app-nix**](https://github.com/rodeyseijkens/herdr-app-nix) | 2 | Wraps prebuilt Linux x86-64/ARM64 herdr-app releases with hc on PATH, updates every 6h via GitHub Actions, and enables Vulkan and EGL on NixOS. | App, core (hc); no TUI | Flake, HM, NixOS, overlay | NixOS hardware.graphics |
| [**engimatic-systems/nix-engimatic-pkgs**](https://github.com/engimatic-systems/nix-engimatic-pkgs) | 1 | Packages Herdr Desktop and Herdr Core for x86_64 Linux in a Nix flake. | — | — | — |
| [**lorenzorapetti/herdr**](https://github.com/lorenzorapetti/herdr) | 0 | Installs cached Herdr app and core builds through Nix Home Manager. | — | — | — |

**[All 14 projects →](catalog/06-apps-and-installation.md#nix-flakes-and-system-modules)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=nix-flakes-and-system-modules)

### Environment setups, shell tools and plugin directories

*36 projects. Workspace environment installers, shell helpers, and browsable plugin directories for Herdr.*

| Project | Stars | What it does | Category | Shells & OS | Key Automation |
|---|--:|---|---|---|---|
| [**dariogriffo/debian.griffo.io**](https://github.com/dariogriffo/debian.griffo.io) | 76 | Packages Herdr desktop and Herdr Core for installation through Debian apt. | — | — | — |
| [**sparkfabrik/archlinux-ansible-provisioner**](https://github.com/sparkfabrik/archlinux-ansible-provisioner) | 24 | Provisions Herdr on Arch desktops and installs herdr-core alone on headless hosts. | — | — | — |
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | Indexes 981 herdr-plugin GitHub repos every 6 hours into a 19-category browsable directory, with PR overrides in data/overrides.json. | Directory | — | 6h auto-index (981 plugins) |
| [**Myraxion/Rojem-Scoop**](https://github.com/Myraxion/Rojem-Scoop) | 6 | Installs Herdr Core on Windows through Scoop and exposes the hc command. | — | — | — |
| [**social4hyq/homebrew-core**](https://github.com/social4hyq/homebrew-core) | 5 | Packages the Herdr desktop app and herdr-core with HarmonyOS platform patches. | — | — | — |
| [**spfr/tuidev**](https://github.com/spfr/tuidev) | 5 | Installs a Starship/tmux setup with an optional Herdr SSH pack, agents session monitor, and sbx file sandbox for Claude Code and Codex. | Installer / Shell Helper | zsh, bash (macOS, Linux) | Agent TUI, sbx sandbox & SSH |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Maps each git branch to a gwq worktree, Herdr workspace, and Claude Code agent, with a ghq branch-blocking hook and zsh gwt helper. | Installer / Shell Helper | zsh, bash (macOS) | ghq/gwq worktree & hooks |
| [**theDeemoonn/DevOrchestrator**](https://github.com/theDeemoonn/DevOrchestrator) | 2 | Installs herdr-core alongside development tools through a cross-platform setup wizard. | — | — | — |
| [**TH571/herdr-project-toolkit**](https://github.com/TH571/herdr-project-toolkit) | 2 | Splits work from machine-partitioned stores, creates/trashes Herdr app spaces, and syncs skills, AGENTS.md, and Claude Code permissions. | Shell Helper / Installer | bash 3.2+ (macOS) | Work/store & skills sync |

**[All 36 projects →](catalog/06-apps-and-installation.md#environment-setups-shell-tools-and-plugin-directories)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=environment-setups-shell-tools-and-plugin-directories)

### Client SDKs and mod or layout starter templates

*16 projects. Client SDKs for the herdr-core JSON-RPC socket and starter templates for building Herdr layouts and app mods.*

| Project | Stars | What it does | Type & Surface | Language | Install |
|---|--:|---|---|---|---|
| [**krishnaagrawal-dev/hc-client**](https://github.com/krishnaagrawal-dev/hc-client) | 1 | Streams live Herdr Core terminal output to TypeScript clients in Node.js and browsers with built-in flow control. | — | — | — |
| [**wyattjoh/herdr-kit**](https://github.com/wyattjoh/herdr-kit) | 1 | Provides reusable Herdr interface components and a cached mod validation runner. | — | — | — |
| [**Matt-Cam/herdr-shadcn**](https://github.com/Matt-Cam/herdr-shadcn) | 0 | Provides theme-aware buttons, cards and other shadcn-style components with a demo for Herdr mod developers. | — | — | — |
| [**seidlr/herdr-ui**](https://github.com/seidlr/herdr-ui) | 0 | Provides a searchable gallery of native GPUI components with snippets you can copy into Herdr mods. | — | — | — |
| [**aurimasniekis/go-x**](https://github.com/aurimasniekis/go-x) | 0 | Provides a Go client for herdr-core that can start and take over interactive Claude Code sessions. | — | — | — |
| [**mithyer/dogr-shell**](https://github.com/mithyer/dogr-shell) | 0 | Gives Rust applications a common interface for controlling terminals in herdr-core and Rex. | — | — | — |

**[All 16 projects →](catalog/06-apps-and-installation.md#client-sdks-and-mod-or-layout-starter-templates)** · [Explorer (screenshots & 5-col specs) →](https://yigitkonur.github.io/awesome-herdr/?dom=6&sub=client-sdks-and-mod-or-layout-starter-templates)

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

Classic **Herdr v1 (`herdr` 0.9.x TUI)** projects (2831 projects across 326 subcategories) were removed from the main Herdr v2 list and moved to **[catalog/v1/README.md](catalog/v1/README.md)** (frozen):

- **[1. Run and orchestrate agents (520)](catalog/v1/01-run-and-orchestrate.md)** — 52 subcategories
- **[3. Connect through MCP and the socket API (283)](catalog/v1/03-mcp-and-socket-api.md)** — 46 subcategories
- **[4. Editor integrations (101)](catalog/v1/04-editors.md)** — 15 subcategories
- **[5. Switch and restore sessions (305)](catalog/v1/05-sessions.md)** — 37 subcategories
- **[6. Worktrees and terminal experience (1046)](catalog/v1/06-worktrees-and-terminal.md)** — 112 subcategories
- **[7. Apps, companion integrations, and installation (564)](catalog/v1/07-apps-and-installation.md)** — 62 subcategories
- **[8. Experimental projects (12)](catalog/v1/08-experimental.md)** — 2 subcategories

<!-- herdr-v1:end -->
