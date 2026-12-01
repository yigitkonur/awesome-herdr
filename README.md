# Awesome Herdr [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Live Explorer](https://img.shields.io/badge/Live_Explorer-Herdr_v2-d40011?style=flat-square)](https://yigitkonur.github.io/awesome-herdr/)

> A curated plain-English index of tools built for **[Herdr](https://herdr.dev/)**, the app and runtime for running coding agents on every machine you own.

<p align="center">
  <a href="https://yigitkonur.github.io/awesome-herdr/" title="Open Awesome Herdr Live Web Explorer">
    <img src="assets/explorer-preview.gif" alt="Awesome Herdr Live Web Explorer — full-text search across 2,122 Herdr v2 projects, 6 domains, and 135 subcategories (click to open)" width="100%">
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

---

## Contents

1. [Run and orchestrate agents (115)](#1-run-and-orchestrate-agents)
   - [Official Herdr projects and skill (3)](#official-herdr-projects-and-skill)
   - [Skills that teach agents to operate Herdr (9)](#skills-that-teach-agents-to-operate-herdr)
   - [Orchestration skills for lead agents (16)](#orchestration-skills-for-lead-agents)
   - [Lead-agent coordinators with worker tabs (7)](#lead-agent-coordinators-with-worker-tabs)
   - [Fleet control planes and CLI harnesses (10)](#fleet-control-planes-and-cli-harnesses)
   - [Role-based agent teams and crew profiles (13)](#role-based-agent-teams-and-crew-profiles)
   - [Subagent spawning, routing and task delegation (6)](#subagent-spawning-routing-and-task-delegation)
   - [Peer messaging, mailboxes and context handoffs (8)](#peer-messaging-mailboxes-and-context-handoffs)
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
3. [Herdr app mods and panels (1243)](#3-herdr-app-mods-and-panels)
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
   - [Herdr app pane focus, movement and resize keys (28)](#herdr-app-pane-focus-movement-and-resize-keys)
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

*115 projects in 15 subcategories. Supervisors, delegation tools, coding loops, queues, and reusable workflow packs for running one or many agents.* Full list: [catalog/01-run-and-orchestrate.md](catalog/01-run-and-orchestrate.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1).

**Top 16 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,242 | Supervises coding agents in separate Herdr TUI tabs, herdr-core (hc) terminals, and isolated Git worktrees. Supports Claude Code, Pi, Codex, OpenCode, and other agent harnesses. |
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,746 | Runs the official Herdr desktop app for terminals and coding agents on macOS, Windows, and Linux. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,019 | Runs persistent terminals and coding agents through the herdr-core runtime, with commands to start, message and wait for work on local or remote machines. |
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 631 | Connects Pi coding-agent sessions with direct 1:1 messaging, live status, and guided session handovers. Resolves live Herdr TUI and Herdr app locations and opens missing peer sessions in new Herdr project panes. |
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Wraps repositories with a file-backed workflow harness, typed guard hooks, and CodeGraph context for long-running Claude Code, Codex, and Pi tasks. Uses herdr-core (hc) as its peer-terminal runtime for agent dispatch, collaboration, and acceptance reviews. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Runs a lead agent and parallel coding lanes in Herdr TUI tabs, with resource guards and a gated merge workflow. |
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Provides reusable Agent Skills including hc-agent and herdr-agent for managing AI coding-agent worker fleets in the Herdr app and Herdr TUI. Keeps a root orchestrator pane while spawning, prompting, monitoring, and tearing down split workers. |
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs asynchronous Pi subagents and approval-based review workflows entirely inside Herdr. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Turns one Claude Code session into a coordinator that dispatches, monitors, and cleans up up to three parallel worker sessions in separate Git worktrees and Herdr app tabs. Includes a background fleet watcher, backlog tracking, a cleanup skill, and a companion Herdr layout. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Enforces an evidence-gated engineering workflow across Claude Code, Codex, Droid, Pi, and OpenCode with phase skills, task briefs, and a contract validator. Includes a Herdr socket adapter with guarded prompt delivery and a turn-based lead loop. |
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules recurring prompts and cron jobs that run agents in fresh Herdr worktrees. It supports task-specific MCP settings, collision protection, persistent run history, and a live monitoring board. |
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches coding agents to run background work, communicate with peers and operate across machines using herdr-core. |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 40 | Connects Pi, Claude Code, Codex, Copilot, OMP, and Antigravity sessions in Herdr or tmux so they can address, message, and open visible siblings without sharing auth, tools, or transcripts. Includes a Herdr integration for pi and Claude Code. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 35 | Shows a collection of Herdr app window layouts including Board, Chat, Mission, Pasture and Threads, plus a tmux-style prefix mod. |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 23 | Coordinates Herdr coding agents with dispatch, handoff, result collection, and swarm skills. |
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 23 | Monitors live agent output and orchestrates multi-agent workspaces across Herdr, OpenCode, and Claude sessions. |

### Official Herdr projects and skill

*3 projects. Core runtimes, desktop and terminal interfaces, official layouts, and installation packages maintained by the Herdr team.*

| Project | Stars | What it does |
|---|--:|---|
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,746 | Runs the official Herdr desktop app for terminals and coding agents on macOS, Windows, and Linux. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,019 | Runs persistent terminals and coding agents through the herdr-core runtime, with commands to start, message and wait for work on local or remote machines. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 35 | Shows a collection of Herdr app window layouts including Board, Chat, Mission, Pasture and Threads, plus a tmux-style prefix mod. |

### Skills that teach agents to operate Herdr

*9 projects. Installable agent skills and rule sets that teach coding agents how to control panes, tabs, and herdr-core sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches coding agents to run background work, communicate with peers and operate across machines using herdr-core. |
| [**bext1998/herdr-core-skills**](https://github.com/bext1998/herdr-core-skills) | 9 | Provides an Agent Skill, specification, and drop-in rule set teaching coding agents how to run persistent terminals and manage layouts with hc and herdr-app across macOS, Linux, Windows, and WSL. |
| [**yangyang0507/herdr-skill**](https://github.com/yangyang0507/herdr-skill) | 3 | Refines Herdr agent coordination by replacing vague status polling with output markers and structured messages. Messages include sender, reply target, and task type, and a dependency-free `herdr-msg` Bash helper is included. |
| [**promovaweb/herdrfy**](https://github.com/promovaweb/herdrfy) | 3 | Teaches Claude Code, Codex, and OpenCode agents to detect their active surface and orchestrate panes, tabs, and sibling agents across both Herdr TUI and the Herdr app via hc. Includes reference guides, installation prompts, and automated skill tests in Portuguese. |
| [**ksachdeva/agent-skills**](https://github.com/ksachdeva/agent-skills) | 1 | Provides an Agent Skill (`herdr-mod-search`) that searches GitHub for Herdr app mods, downloads their `RECIPE.md` files without cloning, and evaluates candidates against user criteria. Includes a Python helper script for matching and saving mod recipes alongside other reusable skills. |

**[All 9 projects →](catalog/01-run-and-orchestrate.md#skills-that-teach-agents-to-operate-herdr)**

### Orchestration skills for lead agents

*16 projects. Agent skills and runbooks that let a coordinator session spawn, steer, and verify worker agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Provides reusable Agent Skills including hc-agent and herdr-agent for managing AI coding-agent worker fleets in the Herdr app and Herdr TUI. Keeps a root orchestrator pane while spawning, prompting, monitoring, and tearing down split workers. |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 23 | Coordinates Herdr coding agents with dispatch, handoff, result collection, and swarm skills. |
| [**robertodf99/fde-toolkit**](https://github.com/robertodf99/fde-toolkit) | 14 | Provides the agent-workflow skill for orchestrating Claude Code and Codex planner, implementer, and reviewer roles through herdr-core (hc) and the Herdr app. Bundles Hook Me Up for answering Claude Code and Codex prompts from native macOS notifications. |
| [**digitaltracer/agent-skills**](https://github.com/digitaltracer/agent-skills) | 6 | Provides Claude Code skills including council, which coordinates planning, implementation, and cross-review across Claude, Codex, and OpenCode tabs in Herdr or herdr-core. Also includes skills for commits, pull requests, review triage, and CI failure diagnosis. |
| [**xphiwork-dot/herdr-skills**](https://github.com/xphiwork-dot/herdr-skills) | 4 | Provides orchestrator and worker skills for both herdr-core/herdr-app and Herdr TUI across Claude Code, Oh My Pi, Codex, and Antigravity CLI. Scopes worktrees, writes handoff specs, spawns and steers workers, and verifies diffs and pull requests. |
| [**conscientiousness/herdr-rex-pstack-orchestrator**](https://github.com/conscientiousness/herdr-rex-pstack-orchestrator) | 2 | Adds Agent Skills for running visible multi-model coding teams across Pi, Codex and Claude Code in Herdr panes. Adds pstack review loops with a controller and workers. |

**[All 16 projects →](catalog/01-run-and-orchestrate.md#orchestration-skills-for-lead-agents)**

### Lead-agent coordinators with worker tabs

*7 projects. Coordinators where a lead session dispatches parallel workers into separate tabs and isolated Git worktrees.*

| Project | Stars | What it does |
|---|--:|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,242 | Supervises coding agents in separate Herdr TUI tabs, herdr-core (hc) terminals, and isolated Git worktrees. Supports Claude Code, Pi, Codex, OpenCode, and other agent harnesses. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Runs a lead agent and parallel coding lanes in Herdr TUI tabs, with resource guards and a gated merge workflow. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Turns one Claude Code session into a coordinator that dispatches, monitors, and cleans up up to three parallel worker sessions in separate Git worktrees and Herdr app tabs. Includes a background fleet watcher, backlog tracking, a cleanup skill, and a companion Herdr layout. |
| [**selimdizer/lonca**](https://github.com/selimdizer/lonca) | 6 | Runs a lead-and-lane multi-agent workflow where one planner dispatches Claude Code, Codex, OpenCode, and other agents into visible Herdr tabs and isolated Git worktrees. Enforces command shims, cross-model reviews, security checks, and risk-tiered pull-request merge gates with optional night mode. |

**[All 7 projects →](catalog/01-run-and-orchestrate.md#lead-agent-coordinators-with-worker-tabs)**

### Fleet control planes and CLI harnesses

*10 projects. Command-line control planes and harnesses for launching, supervising, and recovering multi-agent fleets.*

| Project | Stars | What it does |
|---|--:|---|
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 23 | Monitors live agent output and orchestrates multi-agent workspaces across Herdr, OpenCode, and Claude sessions. |
| [**mupt-ai/context-drop**](https://github.com/mupt-ai/context-drop) | 20 | Provides a Herdr-backed meta-harness for orchestrating autonomous coding agents. |
| [**ShenghaiWang/helm**](https://github.com/ShenghaiWang/helm) | 2 | Provides an agent harness on top of Herdr for coordinating coding workflows. |
| [**fabriciof807/Tchelvis-Supervisor**](https://github.com/fabriciof807/Tchelvis-Supervisor) | 1 | Supervises parallel coding agents in herdr-core (hc) through a Rust daemon, Ratatui TUI, and companion Herdr app layout and mods. Triages blocked Claude Code, Codex, OpenCode, and Pi sessions with an on-demand containerized local LLM, whitelisted auto-replies, and gated action cards. |
| [**jeffarese/herdr-pool**](https://github.com/jeffarese/herdr-pool) | 1 | Dispatches coding agents and sharded test suites across a pool of local and SSH-connected machines on top of herdr-core (hc). Syncs uncommitted working-tree snapshots into remote git worktrees, selects machines by live CPU and memory load, and applies finished work back locally. |

**[All 10 projects →](catalog/01-run-and-orchestrate.md#fleet-control-planes-and-cli-harnesses)**

### Role-based agent teams and crew profiles

*13 projects. Multi-agent workflows and declarative role-profile kits that split work across planners, builders, captains, and reviewers.*

| Project | Stars | What it does |
|---|--:|---|
| [**zanuartri/herdr-rig**](https://github.com/zanuartri/herdr-rig) | 11 | Uses a manager agent to dispatch tickets to workers and reviewers in Herdr TUI or the Herdr app, with an optional desktop board. |
| [**sodam-ai/SoDam-Herdr-Orchestration-Kit**](https://github.com/sodam-ai/SoDam-Herdr-Orchestration-Kit) | 5 | Manages Markdown role definitions for multiple Claude Code windows in Herdr on Windows, generating role cards, tab plans, and portable export bundles with automatic backups. Includes a PowerShell management tool and an optional Herdr app panel. |
| [**rarce/herdr-crew**](https://github.com/rarce/herdr-crew) | 4 | Starts Claude Code, Codex and Pi roles in Herdr TUI tabs from a versioned crew file and shows a status board. |
| [**GenaroSalomone/foreman**](https://github.com/GenaroSalomone/foreman) | 3 | Runs coding agents in two separated roles on Herdr TUI or the Herdr app: a read-only planner that writes task briefs and isolated worktree executors that build and report back without polling. Supports Claude Code, Pi, and Antigravity with automated reviews, secret guards, and a cockpit mod. |
| [**WeightForge/herdr-agent-org**](https://github.com/WeightForge/herdr-agent-org) | 2 | Runs a PM, reviewer, and worker engineering team in Herdr App and herdr-core terminals across Claude Code, Codex, Antigravity, and OpenCode. Uses a Python CLI and agent skills to isolate workers in Git worktrees, track state under .ai/, and resume teams after restarts. |

**[All 13 projects →](catalog/01-run-and-orchestrate.md#role-based-agent-teams-and-crew-profiles)**

### Subagent spawning, routing and task delegation

*6 projects. Tools that route tasks, spawn subagent panes, and return results to a parent coding session.*

| Project | Stars | What it does |
|---|--:|---|
| [**sorrellabs/brgr**](https://github.com/sorrellabs/brgr) | 5 | Lets a Codex or Claude Code session hand tasks to Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, Pi, and other workers in split Herdr panes, answering their trust and update prompts. Each result comes back sealed for the lead agent to accept or reject; deciding closes the pane and removes the worktree when nothing would be lost. |
| [**arvkonstantin/herdr-codex-subagents**](https://github.com/arvkonstantin/herdr-codex-subagents) | 4 | Opens temporary read-only Herdr panes for Codex subagents and closes them when their work finishes. |
| [**sirkirby/routr**](https://github.com/sirkirby/routr) | 4 | Routes coding tasks to Claude Code, Codex, Cursor, Antigravity and Kiro workers in Herdr TUI panes or Herdr app tabs. |
| [**moonquddus/lookout**](https://github.com/moonquddus/lookout) | 1 | Shows each Claude Code subagent and background shell in its own pane with prompt, tool calls, and live output. Closes panes shortly after the work stops. |

**[All 6 projects →](catalog/01-run-and-orchestrate.md#subagent-spawning-routing-and-task-delegation)**

### Peer messaging, mailboxes and context handoffs

*8 projects. Mailboxes, relays, and context bridges for direct agent-to-agent messaging and session handovers.*

| Project | Stars | What it does |
|---|--:|---|
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 631 | Connects Pi coding-agent sessions with direct 1:1 messaging, live status, and guided session handovers. Resolves live Herdr TUI and Herdr app locations and opens missing peer sessions in new Herdr project panes. |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 40 | Connects Pi, Claude Code, Codex, Copilot, OMP, and Antigravity sessions in Herdr or tmux so they can address, message, and open visible siblings without sharing auth, tools, or transcripts. Includes a Herdr integration for pi and Claude Code. |
| [**alepar/herdr-threads**](https://github.com/alepar/herdr-threads) | 6 | Sends durable messages between Claude Code, Codex, Antigravity and Hermes agents across Herdr TUI sessions and machines. |
| [**quangdang46/herdr_cross_session_messaging**](https://github.com/quangdang46/herdr_cross_session_messaging) | 2 | Gives coding agents in the same Herdr project a SQLite-backed message pool for peer discovery, threaded messages, and automatic delivery retries via a local router daemon. Ships as a Rust CLI, Unix-socket client, Herdr TUI plugin, and agent skill. |

**[All 8 projects →](catalog/01-run-and-orchestrate.md#peer-messaging-mailboxes-and-context-handoffs)**

### Fleet monitoring dashboards and human-decision queues

*4 projects. Live status boards and attention queues that surface blocked agents and pending human decisions.*

| Project | Stars | What it does |
|---|--:|---|
| [**zyrre/corgi**](https://github.com/zyrre/corgi) | 1 | Shows a dashboard card per project in Herdr with its supervisor's latest message and worker states, naming every blocked worker. Adds a supervisor that runs them and an Omarchy bar widget. |
| [**orascope/herdr-tower**](https://github.com/orascope/herdr-tower) | 0 | Shows on one screen which Claude Code, Codex, Gemini, and opencode agents in Herdr TUI are working, waiting for you, or finished. Requires Herdr TUI 0.9.0 or newer. |
| [**timjonez/herd-orchestrator-cli**](https://github.com/timjonez/herd-orchestrator-cli) | 0 | Watches Herdr TUI agents, queues attention events, and notifies you when a human decision is needed. Launches Claude in a new workspace and submits an initial prompt. |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#fleet-monitoring-dashboards-and-human-decision-queues)**

### Task pipelines, code review and approval gates

*10 projects. Structured coding pipelines, cross-model code reviews, and approval gates that move tasks from plan to pull request.*

| Project | Stars | What it does |
|---|--:|---|
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Wraps repositories with a file-backed workflow harness, typed guard hooks, and CodeGraph context for long-running Claude Code, Codex, and Pi tasks. Uses herdr-core (hc) as its peer-terminal runtime for agent dispatch, collaboration, and acceptance reviews. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Enforces an evidence-gated engineering workflow across Claude Code, Codex, Droid, Pi, and OpenCode with phase skills, task briefs, and a contract validator. Includes a Herdr socket adapter with guarded prompt delivery and a turn-based lead loop. |
| [**captjt/rex-reviewer**](https://github.com/captjt/rex-reviewer) | 11 | Automates multi-agent GitHub pull-request reviews on top of herdr-core or Rex when a review is requested. Checks out each PR into isolated worktrees for parallel Codex or Claude Code reviewers, verifies findings with a checker agent, and queues checked reviews via a macOS menu bar app. |
| [**robi42/factory**](https://github.com/robi42/factory) | 4 | Runs Claude Code planning and building alongside Codex reviews in Herdr TUI, with Beads tracking tasks. |
| [**DanielFGray/foreman**](https://github.com/DanielFGray/foreman) | 2 | Dispatches coding agents across a task backlog through a pipeline you draw: author, review, and land, with approval gates. Includes a Herdr app pane that shows the pipeline and tasks. |

**[All 10 projects →](catalog/01-run-and-orchestrate.md#task-pipelines-code-review-and-approval-gates)**

### Issue, PR and tracker-driven agent launchers

*6 projects. Trackers, issue browsers, and automated dispatchers that launch agent worktrees from GitHub, Linear, and Soma tasks.*

| Project | Stars | What it does |
|---|--:|---|
| [**mrolafsson/herdr-linear**](https://github.com/mrolafsson/herdr-linear) | 10 | Browses Linear issues and starts agents in issue worktrees from the Herdr app or a Herdr TUI popup. |
| [**mrolafsson/herdr-github**](https://github.com/mrolafsson/herdr-github) | 8 | Reviews and manages GitHub pull requests and starts agents in PR worktrees from the Herdr app or a Herdr TUI popup. |
| [**tomoasleep/herdr-symphony**](https://github.com/tomoasleep/herdr-symphony) | 3 | Reads issues from GitHub Projects, creates `gwq` worktrees, and runs one OpenCode agent per issue inside Herdr workspaces. |
| [**juanakajuan/dispatch**](https://github.com/juanakajuan/dispatch) | 1 | Browses a repository's open GitHub issues, pull requests, and running sessions in a Rust terminal UI and launches Claude Code, Codex, OpenCode, Antigravity, or Pi in per-issue Git worktrees. Supports Herdr TUI, herdr-app (hc), and tmux backends with live agent status detection. |

**[All 6 projects →](catalog/01-run-and-orchestrate.md#issue-pr-and-tracker-driven-agent-launchers)**

### Kanban and shared task boards for agents

*4 projects. Shared task boards and ledgers that track agent claims, progress, and blocked work.*

| Project | Stars | What it does |
|---|--:|---|
| [**philals/mission-control-capcom**](https://github.com/philals/mission-control-capcom) | 1 | Breaks a Jira story into PR-sized tasks and shows tasks, draft PRs and CI stages on a terminal board. An optional Herdr plugin opens the board by key and launches agents in Herdr panes. |
| [**jellespijker/herdr-kanban**](https://github.com/jellespijker/herdr-kanban) | 1 | Coordinates multi-colleague and multi-agent work on a shared GitHub branch through a GitHub Projects v2 Kanban board in both the Herdr desktop app and Herdr TUI. Creates per-ticket worktrees, enforces conflict-free issue claims, warns on overlapping file edits, and supports Claude Code, Codex, OpenCode, Gemini CLI, Copilot CLI, and Antigravity. |
| [**GumbyEnder/herdr-devboards**](https://github.com/GumbyEnder/herdr-devboards) | 0 | Shows Dev Boards missions in a Herdr pane across all lanes and binds running missions to agent panes. Claims, delivers, escalates, and dispatches missions to idle agents. |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#kanban-and-shared-task-boards-for-agents)**

### Scheduled routines, prompt queues and event triggers

*10 projects. Schedulers, prompt queues, and event watchers that launch or prompt agents on cron timers, webhooks, or pane rules.*

| Project | Stars | What it does |
|---|--:|---|
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules recurring prompts and cron jobs that run agents in fresh Herdr worktrees. It supports task-specific MCP settings, collision protection, persistent run history, and a live monitoring board. |
| [**bon5co/bermuda**](https://github.com/bon5co/bermuda) | 13 | Schedules jobs as interactive agents in dedicated Herdr splits. It supports multi-step workflows, shared append-only discussion logs, and exclusive resource claims that remain valid across temporary sessions. |
| [**mikedclarke/herdr-shepherd**](https://github.com/mikedclarke/herdr-shepherd) | 8 | Runs cron routines, heartbeats, and recurring automation scripts in visible Herdr workspaces so background maintenance remains easy to inspect. |
| [**kimsuhan/herdr-scheduler**](https://github.com/kimsuhan/herdr-scheduler) | 5 | Schedules recurring agent prompts and JS watcher scripts directly inside a Herdr app panel without an external daemon, cron job, or CLI. Displays a past-and-upcoming timeline, per-day run history, and runs agents in the background, a space tab, or a dedicated Git worktree. |
| [**cantona/herdr-triggers**](https://github.com/cantona/herdr-triggers) | 3 | Watches Herdr TUI panes and Herdr app terminals for regular expressions you configure and acts on a match: types into the pane, posts a notification, runs a script, or marks the tab. One triggers.toml serves both, with secrets kept in a mode-0600 file. |

**[All 10 projects →](catalog/01-run-and-orchestrate.md#scheduled-routines-prompt-queues-and-event-triggers)**

### Pi subagents and Herdr control extensions

*5 projects. Pi extensions that spawn subagents in Herdr panes and expose pane controls as slash commands or tools.*

| Project | Stars | What it does |
|---|--:|---|
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs asynchronous Pi subagents and approval-based review workflows entirely inside Herdr. |
| [**July24/pier**](https://github.com/July24/pier) | 9 | Adds a todo loop and interactive Pi subagents backed by herdr-core terminals, optionally displayed in the Herdr app. |
| [**andrewfung729/pi-herdr-subagents**](https://github.com/andrewfung729/pi-herdr-subagents) | 0 | Spawns asynchronous Pi subagents in Herdr TUI panes and steers completed results back to the parent session. |

**[All 5 projects →](catalog/01-run-and-orchestrate.md#pi-subagents-and-herdr-control-extensions)**

### Pi foremen and crews that coordinate workers

*4 projects. Multi-agent Pi supervisors that launch, coordinate, and monitor worker crews in Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**tobi/pi-herdr-workers**](https://github.com/tobi/pi-herdr-workers) | 17 | Opens Pi worker agents in neighboring Herdr TUI panes with `/team`, loop wakeups, and monitor tools. |
| [**MikkelKappelPersson/shepherd**](https://github.com/MikkelKappelPersson/shepherd) | 9 | Launches and coordinates specialized Pi agents in visible Herdr TUI panes, with shared fieldnotes for context. |
| [**zzjcool/pi-legion**](https://github.com/zzjcool/pi-legion) | 2 | Orchestrates recursive centurion, worker, and scout Pi agent squads backed by a shared SQLite ledger, inter-agent mail, and declarative phase gates. Hosts worktree-owning centurions inside live herdr-core (hc) terminals when available so users can watch and attach from the Herdr app. |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#pi-foremen-and-crews-that-coordinate-workers)**

---

## 2. Herdr app layouts and themes

*456 projects in 18 subcategories. Full-window layouts, scenes and color themes for the Herdr desktop app.* Full list: [catalog/02-herdr-app-layouts.md](catalog/02-herdr-app-layouts.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=2).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 84 | Turns the Herdr app into a pixel-art night engineering office where spaces become building floors, machines become metro lines, and each coding agent sits as a pet at a desk. Includes desk drag-and-drop, idle break animations, and a team status bar. |
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 59 | Adds the Estro layout and a collection of Herdr app mods for Git, files, tabs, settings, Linear, pull requests, staged agent runs and Mac automation. |
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 48 | Turns the Herdr app into a pixel RPG with agent portraits, status bars, and machine buildings. |
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 44 | Collects the Over9k layout and launcher, sidebar, switcher, timeline, to-do, and usage mods for the Herdr app. |
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 41 | Frames the Herdr app terminal in a high-fantasy MMO style with a pixel-art village that reflects agent activity, with Claude Code and OpenCode activity hooks. |
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Shows agents as animated Pokémon in the Herdr app and lets users jump to an agent by clicking its sprite. |
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 29 | Adds the Kanso horizontal-agent layout plus Markdown panel and editor-launcher mods to the Herdr app. |
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 27 | Adds an Omarchy-inspired Herdr app layout with tiled terminals, agent status, quota, Git panels, themes and wallpapers. |
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 26 | Replaces the Herdr app tab bar with a keyboard-driven layout featuring an Alt+F search sheet for pinned places, spaces, worktrees, and agents. Groups sidebar agents by attention state above terminals and nested worktrees, with a compact icon rail. |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 22 | Shows coding agents as animated coworkers above Herdr app terminals and jumps to their sessions when clicked. |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 18 | Collects Board, LCARS, and Slate layouts for organizing agents and workspaces in the Herdr app. |
| [**carstenlucke/herdr-roundup**](https://github.com/carstenlucke/herdr-roundup) | 16 | Adds the Roundup layout for the Herdr app with custom file browsing, preview, themes, and keyboard shortcuts. |
| [**CodeyPacker/herdr-mods**](https://github.com/CodeyPacker/herdr-mods) | 16 | Adds the Islands Herdr app layout and mods for workspace jumping, process control and agent-guided code tours. |
| [**CHO-kr/frieren**](https://github.com/CHO-kr/frieren) | 15 | Adds a Windows Herdr app layout for multiple Claude Code and Codex accounts, session lists, and usage gauges. The interface is in Korean. |
| [**Dan4eck/herdr-prodsovet**](https://github.com/Dan4eck/herdr-prodsovet) | 14 | Adds the PA-Advanced and PA-Light Herdr app layouts for macOS and Windows with a combined project, worktree, and session sidebar, animated mascots, and English or Russian UI. Includes side panels for files, ripgrep search, Git, GitHub, Issues, and session forking. |
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 14 | Applies a dark frosted-glass layout to the Herdr app with translucent rounded cards, space-grouped agents, and restyled pane headers and notifications. Adds an Appearance dialog for switching glass opacity, background images, and stock or glass components. |
| [**CarlosHPlata/herdr-termlink**](https://github.com/CarlosHPlata/herdr-termlink) | 14 | Styles the Herdr app as a retro NASA-punk mission-control console with neon borders, a telemetry header, pixel-sprite agents, and a collapsible machines-to-spaces rail. Includes a keyboard-driven Files and Changes panel that opens files in an editor or read-only viewer tab. |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 14 | Turns Herdr app agents into animated pixel-art Fellowship characters with rare variants and maps spaces to Middle-earth realms. Switches light and dark themes between the Shire and Mordor and adds character-themed notifications, status counts, and alert sounds. |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 14 | Displays Herdr app agents as animated Pokémon with selectable forms, status reactions, and seasonal scenery. |
| [**vib-z/tremor**](https://github.com/vib-z/tremor) | 12 | Gives the Herdr app on macOS a calmer layout with a machine-filtered workspace tree, a live factory map of running agents, and per-machine quota bars. Lets you flip any Claude Code or Codex pane between terminal output and a readable chat view. |

### Herdr app multi-layout packs

*18 projects. Repositories that collect several complete Herdr app layouts, each installable on its own.*

| Project | Stars | What it does |
|---|--:|---|
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 44 | Collects the Over9k layout and launcher, sidebar, switcher, timeline, to-do, and usage mods for the Herdr app. |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 18 | Collects Board, LCARS, and Slate layouts for organizing agents and workspaces in the Herdr app. |
| [**vib-z/herdr-layouts**](https://github.com/vib-z/herdr-layouts) | 7 | Adds seven Herdr app layouts, including Control Panel, Falling Code, Fleet Tab, Night City, Queue, The Crew Board and The Noir Office. |
| [**isaacin42/herdr-layouts**](https://github.com/isaacin42/herdr-layouts) | 4 | Adds Herdr app layouts including Darkroom, Mixtape, Neon, Orienteering, Orrery, The Desk and The Pass for viewing and steering agents. |
| [**jpe0824/herdr-layouts**](https://github.com/jpe0824/herdr-layouts) | 3 | Collects two Herdr app layouts: kanbandrawer, which adds a bottom git-worktree kanban drawer with Claude Code session cards and review panels, and termchat, which docks Termchat in the right panel with unread badges. |
| [**lamngockhuong/termote-herdr-layouts**](https://github.com/lamngockhuong/termote-herdr-layouts) | 2 | Adds three Herdr app layouts in the Termote neutral, terminal and native styles. Pane headers can open the pane in Termote, copy its link or show a QR code for a phone. |

**[All 18 projects →](catalog/02-herdr-app-layouts.md#herdr-app-multi-layout-packs)**

### Herdr app compact sidebar and borderless window layouts

*32 projects. Layouts that rearrange the window chrome into compact, borderless or card-style sidebars, rails and tab strips.*

| Project | Stars | What it does |
|---|--:|---|
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 29 | Adds the Kanso horizontal-agent layout plus Markdown panel and editor-launcher mods to the Herdr app. |
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 26 | Replaces the Herdr app tab bar with a keyboard-driven layout featuring an Alt+F search sheet for pinned places, spaces, worktrees, and agents. Groups sidebar agents by attention state above terminals and nested worktrees, with a compact icon rail. |
| [**vib-z/tremor**](https://github.com/vib-z/tremor) | 12 | Gives the Herdr app on macOS a calmer layout with a machine-filtered workspace tree, a live factory map of running agents, and per-machine quota bars. Lets you flip any Claude Code or Codex pane between terminal output and a readable chat view. |
| [**eznix86/herdr-arc-space**](https://github.com/eznix86/herdr-arc-space) | 4 | Brings an Arc-browser sidebar layout to the Herdr app with vertical tabs, per-space color gradients, Arc context menus, and a color-wheel theme picker. Includes a collapsible sidebar toggle and a tab and pane launcher. |
| [**abdh01h/herdr-agentee-theme**](https://github.com/abdh01h/herdr-agentee-theme) | 2 | Reshapes the Herdr app into a compact Carbon-style workspace with a spaces and agents rail, an icon-tabbed Files, Agents and System panel, diff and blame, and git actions. Includes install scripts for Windows and macOS or Linux. |
| [**mercy719/herdr-arc**](https://github.com/mercy719/herdr-arc) | 1 | Adds an Arc and Dia style sidebar to the Herdr app, with project tiles and status lights on top and a per-project list of sessions with restart, close and resume actions. |
| [**adittanu/genz**](https://github.com/adittanu/genz) | 1 | Adds a Herdr app layout built around one tall sidebar with spaces, card-style agents and a Settled shelf that archives finished agents and auto-settles idle ones. |
| [**miguelalexanderdiaz/herdr-portrait-layout**](https://github.com/miguelalexanderdiaz/herdr-portrait-layout) | 1 | Arranges the Herdr app for tall vertical monitors with one column per space across the top and the work area below. Offers top and bottom bar variants, an agents-waiting picker and a Files and Changes side panel. |

**[All 32 projects →](catalog/02-herdr-app-layouts.md#herdr-app-compact-sidebar-and-borderless-window-layouts)**

### Herdr app layouts with built-in usage and system panels

*14 projects. Whole-window layouts that ship sidebars or panels for plan usage, quota gauges and machine statistics next to the agent list.*

| Project | Stars | What it does |
|---|--:|---|
| [**CHO-kr/frieren**](https://github.com/CHO-kr/frieren) | 15 | Adds a Windows Herdr app layout for multiple Claude Code and Codex accounts, session lists, and usage gauges. The interface is in Korean. |
| [**dissimulate/bettr**](https://github.com/dissimulate/bettr) | 6 | Adds a Herdr app layout with agent and usage sidebars, system statistics, terminals, and file and activity panels. |
| [**ozcberkay/herdr-coban**](https://github.com/ozcberkay/herdr-coban) | 4 | Adds a Herdr app layout and mods for Claude Code usage and session status, per-tab notes and Mac system metrics. |
| [**chelebyy/herdr-agent-workspace**](https://github.com/chelebyy/herdr-agent-workspace) | 3 | Adds a Herdr app layout with agent and resource sidebars, quota gauges, task launchers, and Turkish and English UI options. |
| [**Torbraw/herdr-setup**](https://github.com/Torbraw/herdr-setup) | 1 | Ships a compact Herdr app layout with a provider-usage mod that meters Codex and Claude subscriptions from existing local logins. Works with an optional OpenCode bridge for per-tab OpenCode details. |
| [**Piioni/herdr-dots**](https://github.com/Piioni/herdr-dots) | 1 | Shares a Herdr app layout with the mods behind it: account usage and handoff, GitHub pull request and Linear panels, background tasks from a repo's .tasks folder, and improved files, changes and tab bar clones. |

**[All 14 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-with-built-in-usage-and-system-panels)**

### Herdr app layouts that look like a code editor

*22 projects. Layouts that make the Herdr app look and behave like a code editor, with explorer sidebars, tab strips and status lines.*

| Project | Stars | What it does |
|---|--:|---|
| [**dantech99/herdr-zed-layout**](https://github.com/dantech99/herdr-zed-layout) | 9 | Adds a Zed-inspired Herdr app layout with tabs, file and changes panels, agent quotas, and Tokyo Night colors. |
| [**h3y6e/dotfiles · dot_config/herdr-app**](https://github.com/h3y6e/dotfiles/tree/main/dot_config/herdr-app) | 6 | Adds the Zebra layout for the Herdr app: a flat, editor-style window with spaces and tabs as projects and threads in one sidebar, Files and Changes panels beside the panes, and a thin status bar. Includes the supporting mods and a RECIPE.md brief an agent can rebuild it from. |
| [**jotyy/herdr-ovis-studio**](https://github.com/jotyy/herdr-ovis-studio) | 4 | Adds an Ovis Studio-inspired Herdr app layout with an agent sidebar, tab bar, status line, and command picker. |
| [**mirkobozzetto/herdr-app-config**](https://github.com/mirkobozzetto/herdr-app-config) | 3 | Adds a keyboard-first Herdr app layout with shortcut menus, agent status, file panels, and code review tools. |
| [**EmmanuelVernet/herdr-neovim**](https://github.com/EmmanuelVernet/herdr-neovim) | 3 | Styles the Herdr app like a LazyVim session with a tab bufferline, a neo-tree style spaces explorer, a Trouble style agents list, a file picker and a command line. |
| [**yama-lei/herdr-editor-layout**](https://github.com/yama-lei/herdr-editor-layout) | 1 | Builds a VS Code-like workbench in the Herdr app with a sidebar of Spaces, Agents, Explorer, Search and Source Control, an editor area and terminals. |
| [**honghuangdc/herdr-layout-soybean**](https://github.com/honghuangdc/herdr-layout-soybean) | 1 | Gives the Herdr app a dark editor-shaped window with a fixed sidebar, a Chrome-like tab strip and a right panel that switches between six tools. Adds a 40px status bar. |

**[All 22 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-look-like-a-code-editor)**

### Herdr app layouts with Files, Changes and Git panels

*46 projects. Layouts built around file trees, a Changes panel, commit history and pull-request panels beside the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 59 | Adds the Estro layout and a collection of Herdr app mods for Git, files, tabs, settings, Linear, pull requests, staged agent runs and Mac automation. |
| [**carstenlucke/herdr-roundup**](https://github.com/carstenlucke/herdr-roundup) | 16 | Adds the Roundup layout for the Herdr app with custom file browsing, preview, themes, and keyboard shortcuts. |
| [**Dan4eck/herdr-prodsovet**](https://github.com/Dan4eck/herdr-prodsovet) | 14 | Adds the PA-Advanced and PA-Light Herdr app layouts for macOS and Windows with a combined project, worktree, and session sidebar, animated mascots, and English or Russian UI. Includes side panels for files, ripgrep search, Git, GitHub, Issues, and session forking. |
| [**SOUMITRO-SAHA/herdr-mIDE**](https://github.com/SOUMITRO-SAHA/herdr-mIDE) | 4 | Adds a minimal IDE layout and four mods to the Herdr app with a Git-colored file tree, a tri-state staging Changes panel, a diff viewer, and an inline code editor beside your terminals. Supports Zed-style shortcuts and file context menus. |
| [**kidoln/herdr_desktop_mods**](https://github.com/kidoln/herdr_desktop_mods) | 3 | Collects Herdr app mods and a herdr-git layout with a source-control panel, side-by-side diffs, a file manager and a reworked agents list, tab bar and status bar. |
| [**Tuuxic/herdr-tuuxic**](https://github.com/Tuuxic/herdr-tuuxic) | 3 | Provides a complete Herdr app workspace layout with 18 companion mods and 26 themes, pairing a spaces-and-agents sidebar with file browser and Git graph panels. Includes a command palette, tab switcher, provider usage meters, and optional whistle keyboard navigation. |
| [**bborrero14/herdr-file-preview**](https://github.com/bborrero14/herdr-file-preview) | 2 | Adds a Herdr app layout with a file tree of the focused terminal folder beside a rendered preview of Markdown with Mermaid diagrams and highlighted source files. Works in local and remote spaces. |
| [**alarboulletmarin/herdr-github**](https://github.com/alarboulletmarin/herdr-github) | 2 | Extends the Herdr app main layout with a GitHub panel for issues, pull requests, CI runs, milestones and projects, and a Zed-style Changes panel. Each item can be copied or started as an agent brief. |
| [**jaskranx1/herdr-agent-lens**](https://github.com/jaskranx1/herdr-agent-lens) | 2 | Adds a dark charcoal Herdr app workspace layout with live Claude Code and Codex session inspection, AI-generated change explanations, split or unified diff review, and an activity timeline. Includes a source-control sidebar for staging, commit graphs, branches, stashes, and GitHub pull requests. |
| [**johanvillalbab/sho-herdr-mode**](https://github.com/johanvillalbab/sho-herdr-mode) | 2 | Adds the Craft-styled main-craft layout and companion mods to the Herdr app, combining spaces, agents, local dev servers, and CI status on the left with Files, Issues, Git graph, Notes, and Plans panels on the right. Includes light and dark themes plus tab and pane close confirmations. |

**[All 46 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-with-files-changes-and-git-panels)**

### Herdr app dark and monochrome minimal layouts

*16 projects. Whole-window layouts built around a calm graphite, charcoal or near-black look with few colors, square corners and a quiet sidebar.*

| Project | Stars | What it does |
|---|--:|---|
| [**realtonypark/herdr-factory**](https://github.com/realtonypark/herdr-factory) | 10 | Applies a near-black borderless layout to the Herdr app featuring a halftone dusk home screen with a prompt composer, recency-grouped session lists, and hover pane headers. Includes a dark theme and a status-line toggle for the Files and Changes panel. |
| [**othavi0/noctua-layout**](https://github.com/othavi0/noctua-layout) | 6 | Adds a graphite Herdr app layout with colored space cards, agent status indicators and Git information. |
| [**iampedii/afterhours**](https://github.com/iampedii/afterhours) | 4 | Styles the Herdr app with a dark terracotta layout whose tab bar displays a live audio-reactive dot-matrix equalizer and dancing pixel figures. Includes a collapsing icon-rail sidebar, attention-grouped agents, and a file tree panel. |
| [**0OZ/coss-design**](https://github.com/0OZ/coss-design) | 3 | Dresses the Herdr app in a calm neutral dark layout inspired by shadcn dashboard-01, with one rounded card for the work area and a dashboard-style sidebar. |
| [**cybertron288/herdr-nightfall**](https://github.com/cybertron288/herdr-nightfall) | 1 | Gives the Herdr app a graphite whole-window layout with a 300px sidebar of search and two-line space cards, plus a CI dashboard mod. |
| [**yych42/herdr-layout-cli**](https://github.com/yych42/herdr-layout-cli) | 1 | Gives the Herdr app a square, text-first layout in Departure Mono with a single dark colour and no rounding, so the window resembles the terminal UI. |

**[All 16 projects →](catalog/02-herdr-app-layouts.md#herdr-app-dark-and-monochrome-minimal-layouts)**

### Herdr app layouts in named color palettes such as Catppuccin, Nord and Dracula

*35 projects. Layouts that recolor the whole window in a named editor palette such as Catppuccin, Dracula, Nord, Tokyo Night or Rose Pine, or in one signature dark or light scheme.*

| Project | Stars | What it does |
|---|--:|---|
| [**MarcozVD/herdr-layout-catppuccin**](https://github.com/MarcozVD/herdr-layout-catppuccin) | 5 | Applies a Catppuccin layout to the Herdr app with Mocha and Latte colors that follow the system appearance. |
| [**kyle-avrett/herdr-square-dracula**](https://github.com/kyle-avrett/herdr-square-dracula) | 5 | Applies a gapless Dracula layout to the Herdr app with compact tabs, a sidebar and file and changes panels. |
| [**Mayloparra24/gentle-herdr**](https://github.com/Mayloparra24/gentle-herdr) | 4 | Adds a Gentle Shell-themed Herdr app layout that syncs its colors with the selected Gentle Shell theme. |
| [**VanKurnia/herdr-van**](https://github.com/VanKurnia/herdr-van) | 1 | Gives the Herdr app a Tokyo Night window with a faded grid behind terminals and sidebar, custom space icons and a Ctrl+B prefix mod like the Herdr TUI. |
| [**ritiksahni/herdr-kaapi**](https://github.com/ritiksahni/herdr-kaapi) | 1 | Applies a dark filter-coffee palette to the Herdr app with a matching layout and theme, keeping spaces and agents visible on the left. |
| [**dmazlum/herdr-rgb**](https://github.com/dmazlum/herdr-rgb) | 1 | Applies a dark Herdr app layout where the focused pane frame slowly cycles through RGB hues while its agent works. |
| [**bladescepter/herdr-xiyuan**](https://github.com/bladescepter/herdr-xiyuan) | 1 | Extends the main Herdr app layout with colors that follow the system theme, including the Omarchy palette on Linux, plus a Changes panel that shows Git state and a menu of saved folders to launch. |
| [**HuangYujun-JunkyTalent/herdr-tui**](https://github.com/HuangYujun-JunkyTalent/herdr-tui) | 1 | Recreates the look of the Herdr TUI with the Dracula theme inside the Herdr app, with a narrow list of machines, spaces and agents. |
| [**drinktee/herdr-cyber-dos**](https://github.com/drinktee/herdr-cyber-dos) | 1 | Styles the Herdr app as a square, gapless two-pane workspace in a Solarized Dark Higher Contrast teal palette with numbered tab chips, machine-grouped spaces, and urgency-sorted agents. |

**[All 35 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)**

### Herdr app glass, islands and floating-card layouts

*29 projects. Layouts that draw the sidebar, tabs and panes as rounded floating cards, translucent glass or neon islands.*

| Project | Stars | What it does |
|---|--:|---|
| [**CodeyPacker/herdr-mods**](https://github.com/CodeyPacker/herdr-mods) | 16 | Adds the Islands Herdr app layout and mods for workspace jumping, process control and agent-guided code tours. |
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 14 | Applies a dark frosted-glass layout to the Herdr app with translucent rounded cards, space-grouped agents, and restyled pane headers and notifications. Adds an Appearance dialog for switching glass opacity, background images, and stock or glass components. |
| [**Hon-Lu/herdr-huntaway**](https://github.com/Hon-Lu/herdr-huntaway) | 5 | Adds the Huntaway frosted-card layout for the Herdr app along with separately installable mods for a file browser, a New space folder picker, and a waiting-agent inbox bell. Supports light and dark themes, terminal address copying, and remote SSH folder browsing. |
| [**Calonca/herdr-orbit-look**](https://github.com/Calonca/herdr-orbit-look) | 3 | Gives the Herdr app a dark glassy look over a generated space picture, with a color and symbol for each space. |
| [**dtellz/dtellz-dark-islands**](https://github.com/dtellz/dtellz-dark-islands) | 2 | Adds a dark Herdr app layout with separate rounded cards for Spaces, Agents, terminals and the status bar, using the dtellz-dark palette. |
| [**NA29/na29s-islands**](https://github.com/NA29/na29s-islands) | 2 | Lays out the Herdr app on macOS with a numbered workspace sidebar, rounded islands for tabs, panes and status, and a vim-style go-to menu. |
| [**Yofukashiya/herdr-islands**](https://github.com/Yofukashiya/herdr-islands) | 2 | Draws every part of the Herdr app window as a rounded card floating over a dark indigo grid. |
| [**dragonguy888/herdr-holiday-layout**](https://github.com/dragonguy888/herdr-holiday-layout) | 2 | Adds a Christmas and New Year Herdr app layout with translucent glass panes over a snowy night backdrop, glowing fairy lights, and a holiday countdown status bar. |

**[All 29 projects →](catalog/02-herdr-app-layouts.md#herdr-app-glass-islands-and-floating-card-layouts)**

### Herdr app layouts that imitate operating systems and desktops

*19 projects. Layouts that restyle the Herdr app after another operating system or desktop environment, such as macOS, Windows 7, NeXTSTEP, BeOS, GNOME or dwm.*

| Project | Stars | What it does |
|---|--:|---|
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 27 | Adds an Omarchy-inspired Herdr app layout with tiled terminals, agent status, quota, Git panels, themes and wallpapers. |
| [**hawkeyedesi/herdr-macintosh**](https://github.com/hawkeyedesi/herdr-macintosh) | 4 | Adds three classic-Macintosh Herdr app layouts, Platinum Color, Classic Black and White, and Midnight Platinum, with a bundled pixel font. |
| [**attractify-logan/herdr-snowleopard**](https://github.com/attractify-logan/herdr-snowleopard) | 2 | Restyles the Herdr app as Mac OS X 10.6 with a menu bar, Aqua windows, a source list and a Dock, where menus and Dock icons run real Herdr commands. Marked beta. |
| [**kppv/herdr-mac-native**](https://github.com/kppv/herdr-mac-native) | 2 | Brings three macOS-inspired layouts (Mac Native, Mac Native Dark, and translucent Mac Native Glass) to the Herdr app with a shared set of five mods. Uses an inset sidebar card, segmented-control tabs, rounded terminal cards, and system blue accents. |
| [**pawann-2000/herdr-dwm**](https://github.com/pawann-2000/herdr-dwm) | 1 | Turns the Herdr app into a dwm-style desktop with a tag bar, tiled terminals, a file tree and a sessions and agents sidebar. |
| [**cunderw/herdr-nextstep**](https://github.com/cunderw/herdr-nextstep) | 1 | Restyles the Herdr app as a NeXTSTEP 3 desktop with a vertical main menu, tabs as miniwindows and a dock. |
| [**chsanch/herdr-beos**](https://github.com/chsanch/herdr-beos) | 1 | Skins the Herdr app as a BeOS R5 desktop with window-style terminal panes and a Deskbar-like chrome. |

**[All 19 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-imitate-operating-systems-and-desktops)**

### Herdr app layouts that imitate apps, websites and hardware devices

*18 projects. Layouts that restyle the Herdr app after another application, web portal or piece of hardware, such as Slack, Discord, Notion, Ableton Live or a drum machine.*

| Project | Stars | What it does |
|---|--:|---|
| [**iampedii/looseleaf**](https://github.com/iampedii/looseleaf) | 3 | Restyles the Herdr app as a hand-drawn paper desk with torn-edge terminal pages, a ruled parchment sidebar, inked buttons, and highlighter tab indicators using SVG assets from Looseleaf. |
| [**evanhickman/herdr-layouts**](https://github.com/evanhickman/herdr-layouts) | 2 | Turns the Herdr app into a Roland TR-808 drum machine on the gruvbox palette, with tabs as colored step keys and agent status on LEDs. |
| [**yurseria/herdr-slack**](https://github.com/yurseria/herdr-slack) | 2 | Restyles the Herdr app as a Slack desktop workspace with git repositories as sidebar sections, worktrees as channels, and agent sessions as channel tabs. Renders Claude Code and Codex conversations as threaded chats with a formatting composer, themes, and a Korean UI. |
| [**pdrgrl/herdr-perplexity**](https://github.com/pdrgrl/herdr-perplexity) | 1 | Styles the Herdr app as a research workstation modeled on the Perplexity interface, with dark and light appearances and canvas and files mods. |
| [**iosif2/herdr-winbox**](https://github.com/iosif2/herdr-winbox) | 1 | Restyles the Herdr app after MikroTik WinBox 4 with a slate window and a left menu where each space unfolds into its items. |
| [**JeromeSolis/herdr-daw**](https://github.com/JeromeSolis/herdr-daw) | 1 | Styles the Herdr app after Ableton Live, mapping spaces to Live Sets, tabs to tracks, and panes to clips with agent-status transport lights. Includes saved task scenes, a master activity meter, and local context strips for Claude Code and OpenCode. |

**[All 18 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-imitate-apps-websites-and-hardware-devices)**

### Herdr app sci-fi, space, anime and tactical HUD layouts

*28 projects. Layouts styled as starship bridges, tactical command HUDs, sci-fi consoles and anime or mecha operations centers.*

| Project | Stars | What it does |
|---|--:|---|
| [**CarlosHPlata/herdr-termlink**](https://github.com/CarlosHPlata/herdr-termlink) | 14 | Styles the Herdr app as a retro NASA-punk mission-control console with neon borders, a telemetry header, pixel-sprite agents, and a collapsible machines-to-spaces rail. Includes a keyboard-driven Files and Changes panel that opens files in an editor or read-only viewer tab. |
| [**Dylan0203/herdr-layout-eva**](https://github.com/Dylan0203/herdr-layout-eva) | 7 | Gives the Herdr app a late-90s command-center HUD look with cut-corner plates, live agent counts and seven-segment readouts of the host Mac CPU, memory, network and power. |
| [**tiago-peixoto/grand-fleet-herdr**](https://github.com/tiago-peixoto/grand-fleet-herdr) | 5 | Skins the Herdr app as a One Piece fleet where each space sails as an animated pirate ship and coding agents appear as crewmembers whose poses reflect their state. Optionally integrates with Firstmate to mark captain agents. |
| [**Jiqize/herdr-maid-adv**](https://github.com/Jiqize/herdr-maid-adv) | 4 | Turns the Herdr app into a visual-novel workspace where agent characters queue to speak when they finish or need input. |
| [**ball42/scruffyherdr**](https://github.com/ball42/scruffyherdr) | 3 | Dresses the Herdr app in eighteen day-and-night Star Wars scenes with an urgency rail, a Claude grid view, and color-blind-safe status indicators. Captures Claude Code session names, permission prompts, and context usage via hooks to let you answer directly from the rail. |
| [**migzepeda/herdr-shelter-v2**](https://github.com/migzepeda/herdr-shelter-v2) | 2 | Styles the Herdr app as a green-phosphor operations console with six view tiles, spinning working-agent gears, and Green, Sage, and Amber themes. Ships matching palettes for VS Code, Obsidian, Chrome, and Visual Studio. |
| [**tonbistudio/berserk-1998**](https://github.com/tonbistudio/berserk-1998) | 1 | Turns the Herdr app window into a Berserk 1990s anime war camp where agents become mercenary company members with painted portraits and spaces carry heraldic shields. |
| [**jhin1m/herdr-command-center**](https://github.com/jhin1m/herdr-command-center) | 1 | Adds a mecha-anime tactical HUD to the Herdr app that shows agents as units with callsigns, status, model and context gauges, and a radar. Four layouts dock it top, bottom, left, or right. |

**[All 28 projects →](catalog/02-herdr-app-layouts.md#herdr-app-sci-fi-space-anime-and-tactical-hud-layouts)**

### Herdr app cyberpunk, Matrix and neon layouts

*21 projects. Layouts with cyberpunk, Matrix rain, neon-noir and synthwave styling where terminals sit in glowing dark-glass or city-grid frames.*

| Project | Stars | What it does |
|---|--:|---|
| [**TwoD97/neon-borough**](https://github.com/TwoD97/neon-borough) | 3 | Adds a cyberpunk Herdr app layout with agent activity displays and panels for pull requests, file transfers, and secrets. |
| [**BenGlasser/herdr-nightdrive**](https://github.com/BenGlasser/herdr-nightdrive) | 2 | Gives the Herdr app a cyberpunk synthwave layout with pulsing agent indicators and a Dash panel showing Claude Code usage as a car instrument cluster. |
| [**jpisgeek/nightwire**](https://github.com/jpisgeek/nightwire) | 2 | Styles the Herdr app with Static Noir terminal colors, translucent panels, and cyan and hot-pink cyberpunk accents. Adds a top fleet strip grouped by machine, space, session, and pane, subagent rows for hc runs, and an optional Git exchange panel. |
| [**7Mrlan/herdr-theme**](https://github.com/7Mrlan/herdr-theme) | 1 | Gives the Herdr app a cyberpunk emerald theme with a right-hand dashboard for gateway traffic, model quota and agent status. Installs with one script and degrades quietly when the local Magpie gateway is not running. |
| [**gara501/herdrmatrix**](https://github.com/gara501/herdrmatrix) | 1 | Styles the Herdr app with the green-phosphor Phosphor Rain layout, theme, and mods featuring animated digital rain in the sidebar, position-based tab avatars, and a rain wallpaper. Includes an installer for Linux and macOS. |
| [**liveinknewgithub/herdr-cyberpunk-theme**](https://github.com/liveinknewgithub/herdr-cyberpunk-theme) | 0 | Adds a Cyberpunk 2077 Night City layout for the Herdr app with theme, mods and sounds. Includes a matching Herdr TUI theme with a plugin that shows agent logos. |
| [**Pr1mefact0r/herdr-ghost-grid**](https://github.com/Pr1mefact0r/herdr-ghost-grid) | 0 | Gives the Herdr app a jade-mint cyberspace look with a top strip where each agent is a small terminal daemon acting out its status. |

**[All 21 projects →](catalog/02-herdr-app-layouts.md#herdr-app-cyberpunk-matrix-and-neon-layouts)**

### Herdr app pixel-art RPG, retro game and franchise layouts

*44 projects. Layouts that dress the window as a role-playing game, retro game or named game franchise, with agents as heroes or party members.*

| Project | Stars | What it does |
|---|--:|---|
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 48 | Turns the Herdr app into a pixel RPG with agent portraits, status bars, and machine buildings. |
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 41 | Frames the Herdr app terminal in a high-fantasy MMO style with a pixel-art village that reflects agent activity, with Claude Code and OpenCode activity hooks. |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 14 | Turns Herdr app agents into animated pixel-art Fellowship characters with rare variants and maps spaces to Middle-earth realms. Switches light and dark themes between the Shire and Mordor and adds character-themed notifications, status counts, and alert sounds. |
| [**FunnyQ/herdr-layout-p5**](https://github.com/FunnyQ/herdr-layout-p5) | 7 | Styles the Herdr app after Persona 5 menus with red striped bars, slanted pane tops and agents shown as party cards with HP and SP. |
| [**raymondddenny/herdr-setup**](https://github.com/raymondddenny/herdr-setup) | 7 | Adds the Cozy Pixel Herdr app layout with a pixel-art sidebar grouping spaces and agents by machine as animated chibi characters across switchable Cozy and Christmas packs. Also bundles macOS image and PDF preview panes, a live iOS and Android simulator pane, and a Claude plan-usage meter. |
| [**murtuzaalisurti/herdr-pixel-layout**](https://github.com/murtuzaalisurti/herdr-pixel-layout) | 4 | Restyles the Herdr app as a retro pixel-art window with bitmap headings and square frames. Turns each agent into a card with a tiny scene showing whether it sleeps, works, finished or needs you. |
| [**cubha/herdr-pixel-quest**](https://github.com/cubha/herdr-pixel-quest) | 3 | Adds a pixel-art dungeon inventory layout and theme to the Herdr app with gold-framed panels and status gems. Plays 8-bit sounds when an agent needs you or finishes. |
| [**darkness184/pixel-mine**](https://github.com/darkness184/pixel-mine) | 2 | Turns the Herdr app workspace into a pixel-art RPG world with animated agent characters, RPG status cards, and ambient effects. Includes a character-creator skill that guides coding agents to build and validate custom animated companions. |
| [**jzetterman/herdr-pixelherd**](https://github.com/jzetterman/herdr-pixelherd) | 1 | Gives the Herdr app a pixel-art sidebar in a DOS-style font that groups spaces and agents per machine and gives each agent an animal sprite. |
| [**rbkuhn/herdr-inferno**](https://github.com/rbkuhn/herdr-inferno) | 1 | Gives the Herdr app a dark gothic action-RPG look with spaces as realms in a torchlit dungeon sidebar. |

**[All 44 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)**

### Herdr app pixel-art offices, buildings and coworker scenes

*27 projects. Layouts and mods that show agents as coworkers, residents or staff in a pixel-art office, building or city.*

| Project | Stars | What it does |
|---|--:|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 84 | Turns the Herdr app into a pixel-art night engineering office where spaces become building floors, machines become metro lines, and each coding agent sits as a pet at a desk. Includes desk drag-and-drop, idle break animations, and a team status bar. |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 22 | Shows coding agents as animated coworkers above Herdr app terminals and jumps to their sessions when clicked. |
| [**michaellandi/herdr-office-layout**](https://github.com/michaellandi/herdr-office-layout) | 9 | Draws Herdr app coding agents and hc helpers as animated blob people in an open-plan office, moving between desks, a lounge, and the front of the room with interactive approval cards. |
| [**funny-it-worked-last-time-gsv/herdr-sit-and-watch**](https://github.com/funny-it-worked-last-time-gsv/herdr-sit-and-watch) | 6 | Adds a Herdr app sidebar that depicts agents as robots at their desks. |
| [**Skaanning/officetime**](https://github.com/Skaanning/officetime) | 4 | Fills the Herdr app window with a top-down pixel office where each local agent is a coworker at a desk and each space is a team. |
| [**s3kzk/herdr-rooms**](https://github.com/s3kzk/herdr-rooms) | 3 | Draws spaces as rooms in a pixel-art building where each agent shows as an occupant dressed for its status. Offers sidebar and top-bar variants. |
| [**trongkhoidev/uc-workspace**](https://github.com/trongkhoidev/uc-workspace) | 3 | Adds a Herdr app layout and companion mods that depict each coding agent as a pixel-art construction worker inside a multi-floor building. Assigns workers to repository floors by folder or terminal output, animates walking and status cues, and scales sprites by session token count. |
| [**zuccs/herdr-office-layout**](https://github.com/zuccs/herdr-office-layout) | 2 | Turns the Herdr app into a pixel-art office where each agent is a worker at a desk, showing who is typing, waiting for you or finished. |

**[All 27 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-offices-buildings-and-coworker-scenes)**

### Herdr app animated pets, creatures and farm scenes

*38 projects. Layouts and mods that turn each agent into an animated pet, Pokemon, blob or farm animal that reacts to its status.*

| Project | Stars | What it does |
|---|--:|---|
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Shows agents as animated Pokémon in the Herdr app and lets users jump to an agent by clicking its sprite. |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 14 | Displays Herdr app agents as animated Pokémon with selectable forms, status reactions, and seasonal scenery. |
| [**mukiwu/herdr-crew-rpg**](https://github.com/mukiwu/herdr-crew-rpg) | 10 | Displays dispatched agents as pixel-art characters in a Herdr app sidebar and battle scene with status and quota information. |
| [**denonmaryland/project-pals**](https://github.com/denonmaryland/project-pals) | 9 | Turns coding agents of any harness into a crew of pals in the Herdr app, with channels as tabs, rooms, tasks, routines and memory. Linux only for now. |
| [**jparkerweb/herdr-layout--code-garden**](https://github.com/jparkerweb/herdr-layout--code-garden) | 6 | Turns coding agents in the Herdr app into animated pixel-art houseplants that grow over time, bloom when finished, and droop for water when waiting on you. Adds a day-and-night pixel sky with wandering garden scenes and a sprout status bar. |
| [**anthonymq/pokemon-herdr**](https://github.com/anthonymq/pokemon-herdr) | 5 | Turns the Herdr app into a Kanto Pokédex layout where each project has a mascot Pokémon and coding agents appear as status sprites on LCD cards. Earns XP from finished turns, commits, and merges to level up a party, evolve Pokémon, and catch wild encounters. |
| [**kwansing14/herdr-koi-pond**](https://github.com/kwansing14/herdr-koi-pond) | 5 | Adds a pixel-art koi pond under the agents list in the Herdr app where koi swim, scatter on click, and change lighting with the time of day. |
| [**giuliocapecchi/herdr-pets**](https://github.com/giuliocapecchi/herdr-pets) | 4 | Adds a Herdr app layout and mods that hatch an animated pixel-art pet for each coding agent across 18 species, rarity grades, and shiny variants. Pets mirror working, needs-you, done, and idle states and open collectible stat cards on click. |
| [**adamentwistle/herdr-woolhill**](https://github.com/adamentwistle/herdr-woolhill) | 2 | Draws your agents as a flock of sheep on a pixel-art hillside along the bottom of the Herdr app window. Sheep graze, rest or hop with live agent state, and the wool you collect pays for upgrades. |

**[All 38 projects →](catalog/02-herdr-app-layouts.md#herdr-app-animated-pets-creatures-and-farm-scenes)**

### Herdr app airport, sports and ship scene layouts

*15 projects. Layouts that map agents onto real-world scenes such as aircraft on runways, tennis players, a soccer pitch or a medieval galley.*

| Project | Stars | What it does |
|---|--:|---|
| [**adamentwistle/herdr-departures**](https://github.com/adamentwistle/herdr-departures) | 4 | Turns the top of the Herdr app window into an airport split-flap board where each coding agent is a flight and agents that need you show as delayed. |
| [**lcalmsky/herdr-control-tower**](https://github.com/lcalmsky/herdr-control-tower) | 2 | Shows agents in the Herdr app as aircraft on four runways for needs-you, working, done and idle, moving them as status changes. |
| [**AnshulKanwar/herdr-atc**](https://github.com/AnshulKanwar/herdr-atc) | 2 | Turns the Herdr app window into an air traffic control tower where agents are aircraft on a radar. Working agents fly the outer rings, blocked ones hold close in and pulse, and finished ones land at the centre. |
| [**ondrapopik/herdr-galley-layout**](https://github.com/ondrapopik/herdr-galley-layout) | 1 | Draws each agent in the Herdr app as a pixel-art rower on a medieval galley, showing who is working, blocked or done. |
| [**OrenTheRed/herdr-themes**](https://github.com/OrenTheRed/herdr-themes) | 1 | Turns coding agents into football players across five club packs for the Herdr app, each shipping a classic themed window and an animated stadium pitch layout. Depicts working, blocked, done, and idle states with dribbling, VAR bubbles, and goal celebrations, plus an SVG generator for adding custom teams. |
| [**AniketShahane/herdr-open**](https://github.com/AniketShahane/herdr-open) | 0 | Turns the Herdr app window into a tennis stadium for your agents, with a court surface you switch with one click. |

**[All 15 projects →](catalog/02-herdr-app-layouts.md#herdr-app-airport-sports-and-ship-scene-layouts)**

### Herdr app color themes and theme generators

*29 projects. Plain color themes for the Herdr app, plus tools that generate or edit themes from a system palette.*

| Project | Stars | What it does |
|---|--:|---|
| [**Codesmith28/gruvbox-herdr-app**](https://github.com/Codesmith28/gruvbox-herdr-app) | 6 | Adds six Gruvbox themes and a contrast-switching mod to the Herdr app. |
| [**alvaroroco/herdr-omarchy-theme**](https://github.com/alvaroroco/herdr-omarchy-theme) | 2 | Adds an omarchy theme to Herdr app Settings that is rewritten from the active Omarchy palette on every theme change, plus a small status pill. |
| [**dtellz/dtellz-dark**](https://github.com/dtellz/dtellz-dark) | 2 | Adds a near-black Herdr app theme with white text and vivid syntax colors. Includes a copy of the standard layout that uses it. |
| [**pedroparra/herdr-monokai**](https://github.com/pedroparra/herdr-monokai) | 1 | Recolors the Herdr desktop app's main window in the classic Monokai palette, with agent states in Monokai yellow, pink and cyan and an orange ring on the focused pane. Adds Monokai and Monokai Dimmed themes that work in any layout, with no mods or code. |
| [**agentic-tool-labs/herdr-theme-studio**](https://github.com/agentic-tool-labs/herdr-theme-studio) | 1 | Edits the Herdr app's look in one window: pick or import a theme, adjust its colors, choose terminal and panel fonts, and style the agents list, with a live preview before saving. |
| [**suree33/herdr-app**](https://github.com/suree33/herdr-app) | 1 | Adds Catppuccin themes for the Herdr app in Latte, Frappe, Macchiato, and Mocha, with previews. |
| [**s3rgiosan/herdr-app-theme-catppuccin-mocha**](https://github.com/s3rgiosan/herdr-app-theme-catppuccin-mocha) | 1 | Applies the Catppuccin Mocha palette to Herdr desktop app terminals, sidebars, panels, and chrome as a standalone dark-mode theme JSON. Leaves your light-mode theme and active layouts untouched. |
| [**sodam-ai/SoDam-Herdr-Settings-Custom**](https://github.com/sodam-ai/SoDam-Herdr-Settings-Custom) | 1 | Adds an in-development Windows Herdr app mod with a Korean-language interface for inspecting settings, keybindings, and themes and creating new accent-colored theme files. Includes safe file-write checks and theme previewing without altering existing configurations. |

**[All 29 projects →](catalog/02-herdr-app-layouts.md#herdr-app-color-themes-and-theme-generators)**

### Herdr app file-icon themes for the Files panel

*5 projects. Mods that add Material, Symbols and other VS Code style icon sets to the Files panel.*

| Project | Stars | What it does |
|---|--:|---|
| [**amster93/herdr-file-icons**](https://github.com/amster93/herdr-file-icons) | 3 | Replaces the Files panel with one that shows VS Code Material Icon Theme icons for files and folders. |
| [**s16777216/herdr-pierre-tree-files**](https://github.com/s16777216/herdr-pierre-tree-files) | 2 | Replaces the Herdr app Files panel with a path-first tree that adds Material icons, compact folder nesting, instant filter search, and Git status markers. |
| [**atleugim/herdr-symbols-icons**](https://github.com/atleugim/herdr-symbols-icons) | 1 | Replaces the Herdr app Files panel with a tree that uses the Symbols file icon theme for VS Code. Icons resolve the way VS Code resolves them and keep their colors. |

**[All 5 projects →](catalog/02-herdr-app-layouts.md#herdr-app-file-icon-themes-for-the-files-panel)**

---

## 3. Herdr app mods and panels

*1243 projects in 61 subcategories. Mods that add sidebars, panels, boards and tools to the Herdr desktop app.* Full list: [catalog/03-herdr-app-mods.md](catalog/03-herdr-app-mods.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=3).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,516 | Adds a Herdr app layout with a skillshare panel for viewing, auditing and syncing skills, agents, MCP servers, plugins and hooks. |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,464 | Adds a SkillsGate toggle and side panel to the Herdr app for browsing, installing, editing, and managing AI coding-agent skills from skills.sh. Works across 20+ agent tools locally and on SSH-connected Herdr machines. |
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,196 | Organizes coding agents in a Herdr app layout with per-space assistants and task cards, running tasks in separate worktrees. |
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,084 | Shows a read-only project map beside Herdr app terminals, using PLAN.md or inferred Git branches and worktrees. |
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 196 | Organizes Herdr app agents in an inbox that groups work by attention state and shows agents across machines. |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 143 | Collects outstanding agent questions, permission asks, tasks, issues, and opportunities into a prioritized Herdr app pane beside your terminal. Works with Claude Code, Codex, and omp and offers recommended quick actions on each item. |
| [**fatwang2/Pulse · herdr**](https://github.com/fatwang2/Pulse/tree/main/herdr) | 127 | Adds a stock and crypto watchlist mod and a matching Herdr app layout with a docked price panel. |
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 89 | Shows local token usage and model activity for Pi, Codex, Claude Code, OpenCode and Antigravity in a Herdr app dashboard. |
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 84 | Collects the herdr-powertools layout and 15 modular Herdr app mods for weekly agent usage forecasts, Spaces grouping, unread agent markers, Git diffs and history, a file editor, project search, quick actions, and Spotify playback. |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 69 | Shows Herdr agents, their work, and items needing attention in an app layout or TUI plugin. |
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 56 | Shows a Git commit graph in the Herdr app and offers branch, merge, rebase, and other repository actions. |
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 44 | Groups Herdr app spaces into colored, collapsible folders using drag-and-drop or project folder rules. |
| [**AkaraChen/2code**](https://github.com/AkaraChen/2code) | 43 | Adds the 2code workstation layout and light and dark themes to the Herdr app, nesting git worktrees under each project with setup and teardown scripts. Includes a syntax-highlighted file editor, diff review with range comments, terminal templates, and a PR top bar. |
| [**wobsoriano/herdr-sim**](https://github.com/wobsoriano/herdr-sim) | 43 | Opens an interactive iOS simulator or Android emulator beside code and terminals in the Herdr app. |
| [**iampedii/herdr-redline**](https://github.com/iampedii/herdr-redline) | 40 | Reviews GitHub pull requests and GitLab merge requests in the Herdr app with worktree checkout, diffs, and inline comments. |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 38 | Collects every question your agents ask in a space, from permission dialogs to plain-text questions, into one side panel of cards in the Herdr app. |
| [**atuinsh/herdr-atuin-threads**](https://github.com/atuinsh/herdr-atuin-threads) | 38 | Lists Atuin-captured coding-agent threads in the Herdr app and resumes a selected session in a new tab. |
| [**ChmaraX/herdr-chat**](https://github.com/ChmaraX/herdr-chat) | 37 | Adds a native chat interface in Herdr app tabs for Pi, Claude Code and Codex, with streamed messages and tool approval cards. |
| [**SaifHarding/herdr-cloudflare**](https://github.com/SaifHarding/herdr-cloudflare) | 36 | Shows Cloudflare Pages and Workers deployment status in the Herdr app header and reports failed deployments. |
| [**MomoChenisMe/speclink**](https://github.com/MomoChenisMe/speclink) | 32 | Adds a Speclink Herdr app panel and companion mods under integrations/herdr to track spec-driven changes, discussions, and review stamps beside your terminals. Launches coding agents on proposed changes in worktrees and triggers quality verification and archive workflows in one click. |

### Herdr app developer workbench suites with Git, PR and file panels

*38 projects. Multi-mod workbenches and layout suites centered on Git diffs or graphs, pull requests, file browsers or editors, worktrees, CI pipelines, and issue trackers.*

| Project | Stars | What it does |
|---|--:|---|
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 84 | Collects the herdr-powertools layout and 15 modular Herdr app mods for weekly agent usage forecasts, Spaces grouping, unread agent markers, Git diffs and history, a file editor, project search, quick actions, and Spotify playback. |
| [**cybertron288/herdr-mods**](https://github.com/cybertron288/herdr-mods) | 22 | Adds Herdr app mods for file browsing, GitHub Actions, JavaScript scripts, session status, Slack and YouTube Music. |
| [**dougcunha/herdr-mods**](https://github.com/dougcunha/herdr-mods) | 12 | Collects Herdr app mods, layouts and themes that dispatch GitHub Actions, follow jobs and show pending repository work, plus agent cards. |
| [**saefty/herdr-corgi**](https://github.com/saefty/herdr-corgi) | 9 | Installs, updates and combines plug-and-play Herdr app mods, including a go-to box for agents, spaces, repos and pull requests, with prompts before touching keys.json. |
| [**allen-hsu/herdr-ranch**](https://github.com/allen-hsu/herdr-ranch) | 9 | Bundles the focus layout and 20 Herdr app mods on macOS for folder-grouped spaces, a Cmd+K command bar, a Kanban board, an agent team timeline, and a multi-tab inspector. Also adds pull-request and Git-graph panels, Claude Code and Codex account switching, session restore, and usage meters. |
| [**s3rgiosan/argus**](https://github.com/s3rgiosan/argus) | 9 | Adds ten Herdr app mods and the Argus layout for monitoring agents, Claude plan usage, tsk tasks, and GitHub or GitLab issues and pull requests. Includes multi-agent job templates, space groups, a stay-awake toggle, and a right-side panel toolbar. |
| [**VladTemp27/herdr-mods**](https://github.com/VladTemp27/herdr-mods) | 7 | Adds Herdr app mods for GitHub issues and pull requests, usage limits, space hibernation, resources, ports, and saved run actions. |
| [**kirinchen/herdr-essentials**](https://github.com/kirinchen/herdr-essentials) | 7 | Bundles a VS Code-style Herdr app layout (k-main) and standalone mods for file and screenshot attachment, UI element picking, multi-agent roundtable chats, and floating desktop windows. Includes custom settings pages for keybindings, profiles, and mod management, plus a sticky-note and character alert mod. |
| [**PostHog/herdr**](https://github.com/PostHog/herdr) | 5 | Collects Herdr app layouts and mods from PostHog, including a sidebar panel for your pull requests, the merge queue and reviews, with an installer that keeps them updated. |

**[All 38 projects →](catalog/03-herdr-app-mods.md#herdr-app-developer-workbench-suites-with-git-pr-and-file-panels)**

### Herdr app agent inbox, session, quota and workspace suites

*29 projects. Multi-mod suites and layout packs centered on agent orchestration, attention inboxes, session recovery, provider quota tracking, and sidebar or tab workflows.*

| Project | Stars | What it does |
|---|--:|---|
| [**Danipulok/herdr-mods**](https://github.com/Danipulok/herdr-mods) | 23 | Bundles the my-t3 layout with three Herdr app mods for organizing spaces into colored rule-based folders, sorting agents by attention, and holding finish alerts while background tasks run. |
| [**iml885203/herdr-mods**](https://github.com/iml885203/herdr-mods) | 2 | Collects Herdr app mods, including kubernetes to browse pods and logs across clusters, agent-history to search and resume past Claude Code and Codex sessions, session-changes to review what a session changed, and attn-next to jump to the agent that needs you. |
| [**jchen0824/herdr-mods**](https://github.com/jchen0824/herdr-mods) | 2 | Collects seven standalone Herdr app mods, including an OpenLens-style multi-cluster Kubernetes panel, an agent artifact inbox, and a searchable session history browser for Claude Code, Codex, Kiro, and OpenCode. Also bundles status-bar usage limits, session revival across restarts, worktree-grouped sidebars, and quick top-bar buttons. |
| [**adhikasp/herdr-app-mods**](https://github.com/adhikasp/herdr-app-mods) | 1 | Adds five mods to the Herdr app, including a command bar that fuzzy-searches spaces, tabs, agents and commands, agent groups, tab names from agent titles and an idle-agent reaper. Installs with one script and removes with a flag. |
| [**PsyChaos/herdr-mods**](https://github.com/PsyChaos/herdr-mods) | 1 | Adds Herdr app mods for multi-agent work: a task board, provider usage limits, machine stats, PR and CI status, ports, Docker, a browser pane, file attach, agent-to-agent team messaging, and a palette group. |
| [**scarrillo/herdr-mods**](https://github.com/scarrillo/herdr-mods) | 1 | Collects the space-icons Herdr app layout and companion mods for picking Lucide, Simple Icons, or Material Symbols space icons from the sidebar. Also includes keyboard-triggered popups for a scratch shell and lazygit plus a macOS Finder opener for the focused terminal folder. |
| [**oleg-koval/herdr-mods**](https://github.com/oleg-koval/herdr-mods) | 1 | Bundles six native Herdr app mod packs covering agent queues, session trees, handoff notes, compact headers, prompt-cache expiry alerts, and pull-request review queues. Includes an installer script, Claude Code hooks, and automated unit tests. |
| [**JacobAtchley/herdr-addons**](https://github.com/JacobAtchley/herdr-addons) | 0 | Collects Herdr app mods, layouts, and themes: Azure DevOps and Datadog panels, Claude Code usage, an agent kanban board, an agent village map, cross-space pane cycling, and Catppuccin themes. |

**[All 29 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-inbox-session-quota-and-workspace-suites)**

### Herdr app small standalone mod packs without layouts

*34 projects. Repositories bundling two to four standalone Herdr app mods that install into an existing layout without platform-specific bridges.*

| Project | Stars | What it does |
|---|--:|---|
| [**linziyanleo/herdr-mods**](https://github.com/linziyanleo/herdr-mods) | 8 | Adds Herdr app mods for multi-root file browsing, file previews and editing, and mod and layout management. |
| [**vinaytiparadi/herdr-mods**](https://github.com/vinaytiparadi/herdr-mods) | 3 | Collects two Herdr app mods: Diff shows what an agent changed in any folder since a baseline, even outside git, and Sessions lists Claude Code, Codex and Kiro sessions on every machine so you can resume, fork or delete them. |
| [**g00rek/herdr-powrpack**](https://github.com/g00rek/herdr-powrpack) | 3 | Adds Browsr, which gives each Herdr app space its own browser tab group, and Spacr, which organizes projects in folders with worktrees, all from one Powr control panel. |
| [**nakamotosai/herdr-agent-panels**](https://github.com/nakamotosai/herdr-agent-panels) | 2 | Collects four Herdr app mods that run on Windows, macOS and Linux: an omp token and cost usage panel, a log of each agent terminal's output, a scheduler for recurring agent tasks, and buttons that switch between the panels. |
| [**posquit0/herdr-mods**](https://github.com/posquit0/herdr-mods) | 2 | Provides two independent Herdr app mods: Floatterm for floating scratch shells and tool overlays scoped to a tab, space, or app, and Analytics for live agent status, token history, and quota tracking. |
| [**cunderw/herdr-mods**](https://github.com/cunderw/herdr-mods) | 1 | Collects Herdr app mods: branch-review for commenting on a branch diff and sending the review to an agent, visible-files to open files named in a terminal, and projects to jump to a repo space. |
| [**obrunogonzaga/herdr-mods**](https://github.com/obrunogonzaga/herdr-mods) | 1 | Collects three Herdr app mods: a GitHub panel of open pull requests and issues that starts an agent on an issue in a new worktree, a servers panel for CPU, memory and Docker containers on every machine, and an ideas bank kept in a Markdown file you choose. |
| [**victor-falcon/herdr-mods**](https://github.com/victor-falcon/herdr-mods) | 1 | Collects four Herdr app mods, including an Agent wall that lays every agent in the space out as panes on one key and restores the window on the second press, and a Claude usage panel with 5-hour and weekly limits per account. Also holds reading-width and smart-split mods. |
| [**latuannetnam/my-herdr-mods**](https://github.com/latuannetnam/my-herdr-mods) | 1 | Collects two native Herdr app mods: `my-files` for browsing the focused folder with live-reloading Markdown previews, and `agent-quota` for status-bar pills and a tabbed quota hub. Tracks Antigravity and OpenAI Codex usage without tokens. |

**[All 34 projects →](catalog/03-herdr-app-mods.md#herdr-app-small-standalone-mod-packs-without-layouts)**

### Herdr app Windows, WSL, remote and TUI-bridged mod suites

*17 projects. Multi-mod bundles tailored for Windows or WSL setups, SSH or Tailscale remote machines, Herdr TUI bridges, or non-English interfaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**n1mb3/herdr-mods**](https://github.com/n1mb3/herdr-mods) | 3 | Collects nine Herdr app mods, a main-conversas layout, and a companion Herdr TUI plugin covering Claude Code conversation history, theme management, directional split menus, compact sidebar icons, and fast Windows folder listing. All interfaces and documentation are in Portuguese. |
| [**adembilge/herdr-adam**](https://github.com/adembilge/herdr-adam) | 1 | Bundles 22 Windows-focused Herdr app mods, six themes, and the ADAM layout into a unified workspace with one central settings window. Adds a custom sidebar, tabs, Claude Code and Cursor status bar, Git and GitHub panels, file browser, notes, Pomodoro, system monitor, Spotify, and Lichess. |
| [**Dot-Fun/herdr-mods**](https://github.com/Dot-Fun/herdr-mods) | 1 | Bundles five Herdr app mods: drag-and-drop tab and pane rearrangement, a bridge for viewing and prompting Herdr TUI agents, tmux-style ctrl-b prefix keys, sidebar machine toggles, and automatic agent session revival after macOS reboots. |
| [**mike-bronner/herdr-extensions**](https://github.com/mike-bronner/herdr-extensions) | 0 | Collects Herdr app mods (browser panel, copy indicator, macOS notification badge, project finder, and usage monitor) and Herdr TUI plugins (project finder, recent-spaces sorter, and TOML workspace layouts) backed by shared Rust crates. Each mod or plugin installs independently. |
| [**Dmitiry1921/herdr-mods**](https://github.com/Dmitiry1921/herdr-mods) | 0 | Bundles the Yggdrasil-inspired ygg layout and seven Herdr app mods for managing local and remote Claude Code and Codex sessions in one window. Combines a grouped project tree, a Codex-style new-session dialog, a context and limits summary panel, a status bar, and voice dictation (Russian UI). |
| [**Geghi/herdr-mods**](https://github.com/Geghi/herdr-mods) | 0 | Collects Herdr app mods for a VS Code-style workbench editor with Git staging, diffs, and history graphs, a Files panel that opens into it, and an agents list grouped by machine and repository. Works over SSH and includes cross-machine sync scripts for Windows and Linux. |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-windows-wsl-remote-and-tui-bridged-mod-suites)**

### Herdr app status-column boards such as Needs you, Working and Done

*21 projects. Layouts and mods that show every agent as a card in status columns such as Needs you, Working and Done, often across several machines.*

| Project | Stars | What it does |
|---|--:|---|
| [**zztalker/herdr-agent-deck**](https://github.com/zztalker/herdr-agent-deck) | 7 | Adds a Herdr app layout with agent cards, space summaries, and an overview board for agents and terminals across machines. |
| [**martinkozle/herdr-corral**](https://github.com/martinkozle/herdr-corral) | 4 | Adds a Kanban board layout where each task card holds the agents you started for it, with their Herdr status, prompt-cache countdown and PR and Jira links. Ships as a layout plus separately usable mods. |
| [**TJbarros/herdboard**](https://github.com/TJbarros/herdboard) | 1 | Adds a kanban board of coding agents to the Herdr app, showing which one needs you and what it is asking. |
| [**JohnWom/herdr-kanban**](https://github.com/JohnWom/herdr-kanban) | 1 | Arranges Herdr app agents and non-agent terminals as cards across Needs you, Working, Waiting, Done, Idle, and Terminals columns with optional machine or space lanes. Adds tab-first card labels, subagent tree navigation, and bundled link previews. |
| [**lukevers/herdr-veroboard**](https://github.com/lukevers/herdr-veroboard) | 1 | Adds the Veroboard Kanban layout to the Herdr app with Blocked, Waiting, Working, and Done lanes, parent-child patch cables, and a launch guard for child tabs. Queues pending agent decisions into one top-bar dialog and connects to Claude Code and Codex hooks. |
| [**PickleHik3/herdr-nightglass**](https://github.com/PickleHik3/herdr-nightglass) | 1 | Adds Nightglass desktop and mobile dark-glass Tokyo Night layouts for the Herdr app, including a Board view that groups agents into Needs you, Working, Done, and Idle columns with quoted questions. Includes a Termux X11 phone inbox layout for one-tap approvals, per-machine color markers, optional usage rings, and a layout-cycle mod. |
| [**kaminskypavel/herdr-nebula**](https://github.com/kaminskypavel/herdr-nebula) | 1 | Adds the nebula-inspired mission control layout and mods to the Herdr app with project icon tabs and Tree, Cards, and Columns views of worktrees and coding-agent sessions. Includes status counts, a New session dialog, presets, and self-titling sessions. |

**[All 21 projects →](catalog/03-herdr-app-mods.md#herdr-app-status-column-boards-such-as-needs-you-working-and-done)**

### Herdr app multi-agent orchestration and supervisor panels

*43 projects. Layouts and panels where a lead agent or a supervisor dispatches tasks to workers, with role templates, task cards and parallel runs.*

| Project | Stars | What it does |
|---|--:|---|
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,196 | Organizes coding agents in a Herdr app layout with per-space assistants and task cards, running tasks in separate worktrees. |
| [**simoncrypta/bercail**](https://github.com/simoncrypta/bercail) | 22 | Adds the Bercail layout to the Herdr app for supervising agents across Git worktrees, with a desk pane for each space. |
| [**adamentwistle/orchi-build**](https://github.com/adamentwistle/orchi-build) | 11 | Adds an Orchi layout for managing Claude Code agents, tickets, agent status, and orchestration in the Herdr app. |
| [**Lakris2407/herdr-mods**](https://github.com/Lakris2407/herdr-mods) | 9 | Adds the Fleet Herdr app layout and mods for agent lists, quotas, build runners, delivery stats and controls. |
| [**CiprianSpiridon/herdr-mission-control**](https://github.com/CiprianSpiridon/herdr-mission-control) | 9 | Adds Mission Control and Classic Herdr app layouts with mods for agent monitoring, Jira, GitHub, GitLab, sessions, tabs and worktree launches. |
| [**jonathan-fielding/herdr-project-coordinator**](https://github.com/jonathan-fielding/herdr-project-coordinator) | 8 | Adds a Projects sidebar to the Herdr app where a Claude Code coordinator delegates tasks to isolated workers and tracks their progress. |
| [**catundercar/dudu**](https://github.com/catundercar/dudu) | 8 | Adds the dudu Herdr app layout and supervisor mods where a manager agent per project dispatches workers in separate Git worktrees, verifies their changes, and tracks progress in a persistent ledger. Surfaces blocked tasks, review requests, and project boards inside the Herdr app. |
| [**meengi07/herdr-bots**](https://github.com/meengi07/herdr-bots) | 8 | Adds the bots Herdr app layout and six mods for running long-lived Claude Code and Codex bots with floating chat windows, multi-bot rooms, and scheduled launchd runs. Tracks per-bot SOUL.md and MEMORY.md files, @mention handoffs, and macOS Notification Center alerts. |
| [**dmazlum/herdr-arena**](https://github.com/dmazlum/herdr-arena) | 6 | Runs a task across multiple agents in separate Git worktrees in the Herdr app and compares or combines their results. |
| [**adamentwistle/herdr-territory**](https://github.com/adamentwistle/herdr-territory) | 4 | Maps Claude Code agent activity across repository files in a Herdr app layout and warns about file collisions. |

**[All 43 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-agent-orchestration-and-supervisor-panels)**

### Herdr app panels for external agent supervisors

*8 projects. Sidebars, task boards, and dashboards that connect the Herdr app to standalone external agent supervisors such as Firstmate, OpenRig, Fleet, Trailboss, and heddle.*

| Project | Stars | What it does |
|---|--:|---|
| [**w4rc0n/herdrig**](https://github.com/w4rc0n/herdrig) | 4 | Adds a sidebar to the Herdr app for an OpenRig rig, with branches for topology, specs, scopes, terminals and needs. Each row opens a full page in its own tab where you can answer requests or message a seat. |
| [**FlitCatz/herdr-firstmate**](https://github.com/FlitCatz/herdr-firstmate) | 0 | Adds a task board for a Firstmate installation, a read-only Files and Changes viewer, and a Board button in the tab bar to the Herdr app window. |
| [**chrisggraham/herdr-firstmate-bearings**](https://github.com/chrisggraham/herdr-firstmate-bearings) | 0 | Adds a sidebar panel for Firstmate, the open-source coding agent supervisor, showing work in progress, open PRs and decisions waiting on you in the Herdr app. |
| [**trailboss-ai/trailboss-herdr**](https://github.com/trailboss-ai/trailboss-herdr) | 0 | Adds Trailboss to the Herdr app with a status bar block, a dashboard on Alt+Shift+T, and agent-aware Files, editor, and Changes panels. Needs the Trailboss CLI. |

**[All 8 projects →](catalog/03-herdr-app-mods.md#herdr-app-panels-for-external-agent-supervisors)**

### Herdr app Spaces sidebars with worktrees, branches and agent status

*33 projects. Spaces sidebar replacements that nest worktrees under repositories and show branch, agent state, pull-request and CI status on each space.*

| Project | Stars | What it does |
|---|--:|---|
| [**AkaraChen/2code**](https://github.com/AkaraChen/2code) | 43 | Adds the 2code workstation layout and light and dark themes to the Herdr app, nesting git worktrees under each project with setup and teardown scripts. Includes a syntax-highlighted file editor, diff review with range comments, terminal templates, and a PR top bar. |
| [**VladTemp27/herdr-orca**](https://github.com/VladTemp27/herdr-orca) | 22 | Adds a Herdr app layout with nested worktrees and agents, GitHub issues and pull requests, usage limits and file panels. |
| [**maxjkfc/herdr-max**](https://github.com/maxjkfc/herdr-max) | 3 | Turns the Herdr app into a developer cockpit with one layout and modular mods that merge Spaces and git worktrees into a single tree with agent and GitHub issue badges. Adds a Ctrl+A prefix like the Herdr TUI, multi-account Claude, Codex and Gemini quota meters, and git graph and remote views. |
| [**felixsjoberg/herdr-mods**](https://github.com/felixsjoberg/herdr-mods) | 3 | Adds the Vantage dark card layout and standalone agent-prs and repo-spaces mods to the Herdr app, grouping spaces under collapsible repository headers. Displays Claude Code and Antigravity task titles alongside live GitHub pull-request and CI status badges. |
| [**himanhsugusain/herdr-github-spaces**](https://github.com/himanhsugusain/herdr-github-spaces) | 2 | Shows spaces as colored bars with PR totals and lists every agent with PR number, CI counts and review decisions, plus a bottom bar with branch, agent counts and watcher health. |
| [**Licoy/herdr-mttnb**](https://github.com/Licoy/herdr-mttnb) | 2 | Builds a coding desk into the Herdr app window with a sidebar of spaces showing git state, folding groups and icons, plus agents and changes panels. |
| [**A-BigTree/tree-agent-tools**](https://github.com/A-BigTree/tree-agent-tools) | 1 | Replaces the Herdr app sidebar with a Multi-Repo Sidebar mod and layout that groups spaces by requirement, repository, git branch, and agent or subagent hierarchy with Powerlevel10k-style git status counts. Includes a toggleable Agents view sorted by priority. |
| [**carlosray/herdr-task-spaces-refined**](https://github.com/carlosray/herdr-task-spaces-refined) | 1 | Adds a Herdr app layout whose sidebar groups agents by host, repository, task, and assigned Git worktree alongside logical managers and GitHub or GitLab review queues. Includes file and changes inspection, session recovery, and automations. |
| [**curfew-herdr/curfew**](https://github.com/curfew-herdr/curfew) | 0 | Sets up a dark Herdr app window for running agents side by side in their own git worktrees, with a sidebar of terminals, git projects and agents. |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)**

### Herdr app one-list sidebars merging Spaces, tabs and agents

*28 projects. Layouts and mods that merge the separate Spaces, Agents and tab lists into one nested sidebar tree.*

| Project | Stars | What it does |
|---|--:|---|
| [**shellscape/herdr-whitby**](https://github.com/shellscape/herdr-whitby) | 28 | Organizes Herdr app spaces into a light project sidebar with nested agents, status dots, and an attention bell. |
| [**lealdacunha/herdr-compact**](https://github.com/lealdacunha/herdr-compact) | 5 | Stacks spaces, current-space tabs, and agents in one slim, translucent Herdr app sidebar with shortcut numbers and a single bottom icon row. Removes the title bar, tab bar, and pane headers. |
| [**pavlo-petrychenko/herdr-config**](https://github.com/pavlo-petrychenko/herdr-config) | 4 | Installs a Herdr app setup with npx herdr-kit: a flat list of spaces and agents, a queue of agents waiting for you, a Claude Code usage bar, a PRs view, and a worktrees popup. Each piece can be chosen separately. |
| [**korolr/herdr-nerd-tree**](https://github.com/korolr/herdr-nerd-tree) | 4 | Turns the Herdr app sidebar into a NERDTree-style tree of spaces, tabs, and terminals with Vim keyboard navigation. Keeps the agents list separate, keeps top tab chips available, and avoids background transcript polling. |
| [**adamentwistle/herdr-space-agents**](https://github.com/adamentwistle/herdr-space-agents) | 2 | Replaces the Herdr app's separate Spaces and Agents lists with one sidebar list. Each space folds, its agents group by status, and agents waiting on you are pinned at the top. |
| [**ingur/herdr-project-spaces**](https://github.com/ingur/herdr-project-spaces) | 2 | Replaces the Herdr app Spaces sidebar with a unified tree that nests herdr-projects, threads, coding agents, and shells under each space. Supports starting threads, reordering or moving projects across spaces by drag-and-drop, and hiding resolved items. |
| [**webtom-ux/herdr-shepherd-layout**](https://github.com/webtom-ux/herdr-shepherd-layout) | 1 | Shows every terminal and agent of every space in one dense borderless list in the Herdr app, with a pixel-art shepherd and flock. |
| [**rdurica/herdr-agents-first**](https://github.com/rdurica/herdr-agents-first) | 1 | Reworks the Herdr app sidebar to list agents on top and plain terminals below with no Spaces list, and starts an agent with ctrl-shift-a. |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)**

### Herdr app sidebars grouped by machine and host

*12 projects. Layouts and sidebars that group spaces and agents under the computer or WSL host they run on.*

| Project | Stars | What it does |
|---|--:|---|
| [**emoss08/herdr-wsl**](https://github.com/emoss08/herdr-wsl) | 8 | Connects a Windows Herdr app layout to a WSL 2 machine so spaces, terminals and repository panels use Linux paths. |
| [**VedangP57/herdr-tui-layout**](https://github.com/VedangP57/herdr-tui-layout) | 3 | Recreates Herdr TUI navigation in the Herdr app with machine-grouped spaces, agent status, tabs, and prefix keys. |
| [**jenthous/herdr-machine-rail**](https://github.com/jenthous/herdr-machine-rail) | 3 | Adds a Slack-style rail of computers to the Herdr app sidebar for picking a machine and then one of its herdr-core sessions. Includes a mod showing machine stats. |
| [**azaeldrm/harns**](https://github.com/azaeldrm/harns) | 2 | Organizes the Herdr app window by machine, with live CPU, RAM and per-GPU load rings in the sidebar and the agents running on each machine. |
| [**jwu/herdr-sidebar-mods**](https://github.com/jwu/herdr-sidebar-mods) | 2 | Replaces the Herdr app Spaces and Agents sidebar panels with versions that show per-machine CPU and memory, a git tail on each space and agent state icons. |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-sidebars-grouped-by-machine-and-host)**

### Herdr app automatic tab and space namers

*16 projects. Mods that rename tabs or spaces on their own from the agent's session title, terminal title, branch or task.*

| Project | Stars | What it does |
|---|--:|---|
| [**SaifHarding/herdr-space-names**](https://github.com/SaifHarding/herdr-space-names) | 2 | Renames each Herdr app space after what its agent is working on, using the agent terminal title, and only changes a name after the title has stayed stable. |
| [**longwave/herdr-auto-tabs**](https://github.com/longwave/herdr-auto-tabs) | 2 | Names Herdr app tabs automatically from the Claude Code conversation title or the running program, widens tabs, and leaves tabs you renamed alone. |
| [**jenthous/herdr-app-auto-tab-titles**](https://github.com/jenthous/herdr-app-auto-tab-titles) | 1 | Names unnamed Herdr app tabs after what their agent is doing, read live from the terminal title. Tabs you name yourself keep your name. |
| [**vampik33/herdr-agent-tab-names**](https://github.com/vampik33/herdr-agent-tab-names) | 0 | Names each tab in the Herdr app after the title of the agent running in it, with spinner glyphs and program names stripped. |
| [**mustafaTokmak/herdr-auto-titles · community/auto-titles**](https://github.com/mustafaTokmak/herdr-auto-titles/tree/main/community/auto-titles) | 0 | Shows live task titles reported by terminals across Herdr app tabs, pane headers, agent rows and the tab picker, keeping manual names pinned. Ships a Rust installer, CLI, JSON API and MCP tools. |
| [**aolmosj/herdr-claude-tabs**](https://github.com/aolmosj/herdr-claude-tabs) | 0 | Names Herdr app tabs after the title Claude Code gives each conversation, with wide tab labels, and leaves tabs you renamed yourself alone. |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-automatic-tab-and-space-namers)**

### Herdr app space folders, groups and tab groups

*35 projects. Mods and layouts that organize spaces into named, colored, foldable folders, workspaces and project groups, with drag and drop or rules.*

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 44 | Groups Herdr app spaces into colored, collapsible folders using drag-and-drop or project folder rules. |
| [**madtocc/herdr-workspaces**](https://github.com/madtocc/herdr-workspaces) | 12 | Adds a workspace level above spaces in the Herdr app, where a workspace is a folder of repos with its own agent instructions. Shows only that workspace's spaces and agents after you pick it in a switcher. |
| [**choam2426/herdr-paddock**](https://github.com/choam2426/herdr-paddock) | 6 | Groups Herdr app spaces by project and shows agents, their status, sessions, and subagents in a sidebar. |
| [**cmg8431/herdr-crest**](https://github.com/cmg8431/herdr-crest) | 4 | Replaces the Spaces sidebar with one that shows each project icon, groups spaces in folders, and marks busy agents and git state. |
| [**pixeline/herdr-projects-mod**](https://github.com/pixeline/herdr-projects-mod) | 2 | Groups Herdr app spaces by project across machines, with agent status, branch, and ahead/behind under one header. Adds buttons to open a URL or terminal, run a confirmed command, or start and stop a dev server. |
| [**suppa-duppa-labs/herdr-space-groups**](https://github.com/suppa-duppa-labs/herdr-space-groups) | 2 | Adds foldable, named groups to the Herdr app Spaces sidebar, with drag and drop between groups. Groups are kept per machine and survive restarts. |
| [**masahosono/herdr-chrome-tab-groups**](https://github.com/masahosono/herdr-chrome-tab-groups) | 2 | Organizes Herdr app spaces into colored, collapsible Chrome-style groups in the sidebar, with a nested tab tree and side-by-side split-pane pills under each space. |
| [**AlexJoom/herdr-space-lists**](https://github.com/AlexJoom/herdr-space-lists) | 2 | Replaces the Herdr app Spaces sidebar with collapsible named lists, pinned spaces at the top, and drag-and-drop organization. Adds an Open in file manager action to the right-click menu for local spaces. |
| [**oocr/Hmux**](https://github.com/oocr/Hmux) | 1 | Lays out the Herdr app with a glass sidebar of agents, sub-agents and user-made session groups, a title bar and a footer showing folder, branch and SSH machines. Includes light and dark themes that crossfade with the system appearance. |

**[All 35 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-folders-groups-and-tab-groups)**

### Herdr app space icons, avatars and sidebar branding

*18 projects. Mods that replace the first-letter space tiles with icons, favicons, avatars, emoji or a custom logo.*

| Project | Stars | What it does |
|---|--:|---|
| [**pilmokim/herdr-pixel-spaces**](https://github.com/pilmokim/herdr-pixel-spaces) | 3 | Adds pixel-art space and agent icons and an agent attention indicator to a Herdr app layout. |
| [**sockiplastsmurfen/herdr-space-icons**](https://github.com/sockiplastsmurfen/herdr-space-icons) | 3 | Replaces letter tiles in the Herdr app Spaces sidebar with each project's favicon, app icon, or logo, fetched locally or from remote hc machines. Includes a right-click icon picker, background tile options, and automatic letter fallback. |
| [**jmcarry/pixel-sessions**](https://github.com/jmcarry/pixel-sessions) | 2 | Styles the Herdr app with pixel-art space avatars, 39 Clawd mascot variants for Claude agents, and clickable short terminal IDs. Also bundles Tailscale and SSH machine setup, a Files and Preview workflow, and local or remote session history. |
| [**juliorr/herdr-space-avatars**](https://github.com/juliorr/herdr-space-avatars) | 1 | Lets you set a custom image per space in the Herdr app's Spaces sidebar through a right-click Set icon menu. Falls back to a per-repo image in the config folder, then the letter tile. |
| [**balcsida/herdr-profile-pictures**](https://github.com/balcsida/herdr-profile-pictures) | 1 | Shows the repo owner's avatar in the Herdr app Spaces sidebar instead of the letter tile. Works with GitHub, GitHub Enterprise, GitLab, Forgejo, and Gitea. |
| [**rgonek/Kolczyk**](https://github.com/rgonek/Kolczyk) | 1 | Gives Herdr app spaces custom icons and colors in the sidebar and compact rail, picked from project favicons, bundled icon libraries, emoji, initials or an image through a right-click picker. |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-icons-avatars-and-sidebar-branding)**

### Herdr app pane headers, terminal IDs and agent labels

*15 projects. Mods that add titles, terminal IDs, model names and info cards to pane headers, tab bars and agent rows.*

| Project | Stars | What it does |
|---|--:|---|
| [**dendenlarin/herdr-terminal-ids**](https://github.com/dendenlarin/herdr-terminal-ids) | 8 | Shows workspace and terminal IDs in the Herdr app agent sidebar and pane headers, and copies an ID when you click it. Lets you point an agent at the right terminal. |
| [**choam2426/herdr-session-titles**](https://github.com/choam2426/herdr-session-titles) | 4 | Shows agent conversation titles in the Herdr app agents list and pane headers. |
| [**juliorr/herdr-cursor-status**](https://github.com/juliorr/herdr-cursor-status) | 3 | Shows terminals running Cursor Agent CLI in the Herdr app Agents panel with Cursor's name and icon and live status, using Cursor hooks. |
| [**justincrich/herdr-ids**](https://github.com/justincrich/herdr-ids) | 2 | Adds a right-click menu in the Herdr app to copy a block of IDs for a space, tab, pane, agent or file that another session can use to find and read it. |
| [**cszhe/herdr-terminal-id-header**](https://github.com/cszhe/herdr-terminal-id-header) | 1 | Shows each terminal's address, such as t16, in the Herdr app pane header, matching $HCTERMINALID in that terminal. Lets you tell terminals apart when scripting with hc. |
| [**prillcode/rotom**](https://github.com/prillcode/rotom) | 1 | Gives each agent in the Herdr app its own info card and adds pane title bars showing directory, branch and machine. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-headers-terminal-ids-and-agent-labels)**

### Herdr app closing, pinning and archiving spaces and tabs

*20 projects. Mods that confirm before closing, reopen closed tabs, pin or archive spaces and add click shortcuts to close tabs.*

| Project | Stars | What it does |
|---|--:|---|
| [**werlang/herdr-space-actions**](https://github.com/werlang/herdr-space-actions) | 3 | Adds right-click actions to Herdr app spaces: pin a space so it persists with no terminals open, open its folder in VS Code (local or SSH), and reveal it in the file manager. |
| [**Hariketsu/herdr-confirm-close**](https://github.com/Hariketsu/herdr-confirm-close) | 3 | Adds a confirm dialog in the Herdr app before cmd-w closes a pane, cmd-shift-w closes a tab or cmd-q quits. |
| [**mustafaTokmak/herdr-reopen-tab**](https://github.com/mustafaTokmak/herdr-reopen-tab) | 2 | Adds Cmd+Shift+T to the Herdr app to reopen the last closed tab in its old place with its name and pane folders. Claude Code and Codex resume their last conversation, and tabs on other machines return to that machine. |
| [**dmazlum/herdr-doubletap**](https://github.com/dmazlum/herdr-doubletap) | 1 | Opens a new terminal in a new tab when you double-click the empty space beside the Herdr app tabs. |
| [**ayayaQ/herdr-quick-close**](https://github.com/ayayaQ/herdr-quick-close) | 1 | Lets you middle-click Herdr app tabs and agent rows to close them, and adds an x button beside each agent. Keeps the existing tab selection, reordering, and menus. |
| [**werlang/herdr-tab-actions**](https://github.com/werlang/herdr-tab-actions) | 0 | Adds right-click actions to the Herdr app: Pin tab and Copy reference on tabs and Copy reference on terminal panes. Also includes new-pane and pane-plus mods. |
| [**markduan/herdr-close-guard**](https://github.com/markduan/herdr-close-guard) | 0 | Asks for confirmation before cmd-w and cmd-shift-w close a Herdr app pane or tab that contains agents. Closes shell-only targets without a prompt. |

**[All 20 projects →](catalog/03-herdr-app-mods.md#herdr-app-closing-pinning-and-archiving-spaces-and-tabs)**

### Herdr app interface tweaks and translations

*14 projects. Small mods that adjust scrolling, hide or rename interface parts, switch tab panels or translate the app into Chinese.*

| Project | Stars | What it does |
|---|--:|---|
| [**funny-it-worked-last-time-gsv/herdr-screenshot-mode**](https://github.com/funny-it-worked-last-time-gsv/herdr-screenshot-mode) | 1 | Hides or renames chosen spaces, machines, and tabs in the Herdr app for screenshots and screen sharing. Also reworks the Spaces and Agents sidebar and adds a demo session. |
| [**mdrmono/herdr-ui-scroll-tweaks**](https://github.com/mdrmono/herdr-ui-scroll-tweaks) | 1 | Adds smooth wheel scrolling and scrollbar thumbs that follow their content to the stock Herdr app panels. Ships as a layout plus companion mods and leaves your theme and terminals unchanged. |
| [**akhilnalliboina/herdr-sidebar-show-hide**](https://github.com/akhilnalliboina/herdr-sidebar-show-hide) | 0 | Adds eye toggles to the Herdr app Spaces and Agents lists that let you hide the spaces and agents you do not want to see. |
| [**ceilf6/herdr-spaces-rename**](https://github.com/ceilf6/herdr-spaces-rename) | 0 | Adds double-click rename to the Herdr app Spaces sidebar, opening the same rename prompt the tab bar uses for tabs. |
| [**AlanWanco/herdr-app-mod-tabs-panel**](https://github.com/AlanWanco/herdr-app-mod-tabs-panel) | 0 | Replaces the Herdr app tabs mod with a copy that keeps the side panel in its current state when you switch spaces, instead of remembering it per space. |
| [**yzj160212/herdr-zh**](https://github.com/yzj160212/herdr-zh) | 0 | Translates the Herdr app interface into Simplified Chinese, including menus, settings, panels and the command palette, and adds a Chinese terminal layout. |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-interface-tweaks-and-translations)**

### Herdr app inboxes of agents waiting on you

*41 projects. Inboxes, unread marks and answer boxes inside the Herdr app that list the agents waiting on you and the questions they ask, so you can answer in one place.*

| Project | Stars | What it does |
|---|--:|---|
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 196 | Organizes Herdr app agents in an inbox that groups work by attention state and shows agents across machines. |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 143 | Collects outstanding agent questions, permission asks, tasks, issues, and opportunities into a prioritized Herdr app pane beside your terminal. Works with Claude Code, Codex, and omp and offers recommended quick actions on each item. |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 69 | Shows Herdr agents, their work, and items needing attention in an app layout or TUI plugin. |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 38 | Collects every question your agents ask in a space, from permission dialogs to plain-text questions, into one side panel of cards in the Herdr app. |
| [**digitaltracer/herdr-plugins**](https://github.com/digitaltracer/herdr-plugins) | 30 | Adds the Command Center Herdr app layout and mods featuring a unified Inbox for blocked agents, Slack asks, failed CI, and review requests alongside a status Board view. Connects Linear issues to agents and includes per-task notes, standup drafts, and Claude Code and Codex usage bars. |
| [**mrolafsson/herdr-recap**](https://github.com/mrolafsson/herdr-recap) | 16 | Lists agent recaps and blocked questions across machines in the Herdr app and Herdr TUI, with replies from the list. |
| [**ergunozyurt/herdr-super-agent**](https://github.com/ergunozyurt/herdr-super-agent) | 13 | Organizes a lead agent’s human decision requests into threaded inbox items in the Herdr app. |
| [**JinJieBeWater/herdr-t3-inbox**](https://github.com/JinJieBeWater/herdr-t3-inbox) | 11 | Adds an attention inbox to the Herdr app sidebar where users can settle finished agents and see them return when work resumes. |
| [**sgomez/herdr-triage**](https://github.com/sgomez/herdr-triage) | 9 | Adds a Herdr app layout with an attention inbox, agent replies, worktrees, Git history, pull requests and issues. |
| [**sachin-philip/herdr-marks-as-unread**](https://github.com/sachin-philip/herdr-marks-as-unread) | 8 | Marks agents as unread in the Herdr TUI or Herdr app sidebar and clears the mark when users return. |

**[All 41 projects →](catalog/03-herdr-app-mods.md#herdr-app-inboxes-of-agents-waiting-on-you)**

### Herdr app desktop and phone alerts for finished agents

*10 projects. Mods that send desktop, Telegram or sound notifications when an agent finishes or needs input, with quiet hours.*

| Project | Stars | What it does |
|---|--:|---|
| [**benjaminsicard/herdr-mods**](https://github.com/benjaminsicard/herdr-mods) | 7 | Adds Herdr app mods for desktop notifications and automatic tab and space names. |
| [**jankeesvw/herdr-omarchy-notifications**](https://github.com/jankeesvw/herdr-omarchy-notifications) | 3 | Forwards Herdr app agent and mod notifications to Omarchy desktop notifications with the session title, agent icon, and status color dot. Clicking a notification focuses or launches the Herdr window straight to that agent. |
| [**adamentwistle/herdr-pageme**](https://github.com/adamentwistle/herdr-pageme) | 2 | Sends a Telegram message with the question and buttons when an agent is blocked, so you can answer from your phone. Stores the bot token in the OS credential store and documents what leaves your machine. |
| [**AlekseyBeketov/herdr-app-notifier**](https://github.com/AlekseyBeketov/herdr-app-notifier) | 1 | Sends native macOS Notification Center alerts when a background Herdr app agent finishes a turn or needs input. Uses a small local Swift helper with no third-party notifier. |
| [**0omin/herdr-agent-toast**](https://github.com/0omin/herdr-agent-toast) | 1 | Adds eight interchangeable in-app notification toast styles to the Herdr app, color-coded by agent and labeled Needs you, Done, or Error. Includes minimal, history, do-not-disturb, retro dialog, HUD, RPG quest, and pixel-creature variants with keyboard jump shortcuts. |

**[All 10 projects →](catalog/03-herdr-app-mods.md#herdr-app-desktop-and-phone-alerts-for-finished-agents)**

### Herdr app go-to popups and number shortcuts for spaces, tabs and agents

*13 projects. Go-to popups and number shortcuts that jump between spaces, tabs, agents and marked terminals.*

| Project | Stars | What it does |
|---|--:|---|
| [**shihyuho/herdr-recall**](https://github.com/shihyuho/herdr-recall) | 6 | Adds a recent and fuzzy switcher for Herdr app spaces, tabs, panes and agents, including their status and location. |
| [**Codesmith28/herdr-telescope**](https://github.com/Codesmith28/herdr-telescope) | 6 | Adds a Telescope-inspired go-to popup mod for the Herdr app that filters spaces, tabs, and panes by typed words and jumps to the selected pane. Shows agent status and a live color terminal preview on the right using hc. |
| [**ibrahimawadhamid/herdr-tab-finder**](https://github.com/ibrahimawadhamid/herdr-tab-finder) | 2 | Opens a searchable, keyboard-first board of every Herdr app tab and coding agent so you can jump to any session or create a missing tab in one keystroke. Surfacing blocked agents at the top, it tracks agent activity, notes, spaces, and remote machines while staying quiet until an agent needs input. |
| [**younesehb/agent-key-modifier**](https://github.com/younesehb/agent-key-modifier) | 2 | Replaces the Herdr app Agents list with alt+1..9 quick-jump shortcuts and held Option/Alt row numbers, bundled in two layout and mod variants. The agents-grouped package also adds custom agent names, icons, colored drag-and-drop groups, and automatic folder grouping rules. |
| [**edgarsgogolevs/herdr-harpoon**](https://github.com/edgarsgogolevs/herdr-harpoon) | 1 | Lets you mark terminals in the Herdr app, on this or any connected machine, and jump back to them with a harpoon-style key popup. |

**[All 13 projects →](catalog/03-herdr-app-mods.md#herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)**

### Herdr app pane focus, movement and resize keys

*28 projects. Mods for pane focus, cycling, equalizing, moving panes between tabs and following the mouse or the screen shape.*

| Project | Stars | What it does |
|---|--:|---|
| [**Tuuxic/herdr-whistle**](https://github.com/Tuuxic/herdr-whistle) | 14 | Adds a vim-inspired modal keyboard mode to the Herdr app that switches between typing and navigation with Ctrl+Space. Moves focus across panes, spaces, tabs, agents, and files with single keys and key sequences while displaying active mode and key hints in a status strip. |
| [**jankeesvw/herdr-focus-to-hover**](https://github.com/jankeesvw/herdr-focus-to-hover) | 7 | Focuses the Herdr app pane under the mouse pointer so users can type without clicking. |
| [**monorkin/herdr-app-hoverfocus**](https://github.com/monorkin/herdr-app-hoverfocus) | 3 | Focuses the Herdr app panel under your cursor without a click. |
| [**TaterDoge/herdr-mods**](https://github.com/TaterDoge/herdr-mods) | 1 | Moves between Herdr app panes and Neovim windows with ctrl+h/j/k/l and resizes them with alt+h/j/k/l, handing the keys to Neovim until its window reaches the edge. Includes a settings dialog for rebinding the keys. |
| [**sebcbi1/herdr-app-edge-nav**](https://github.com/sebcbi1/herdr-app-edge-nav) | 1 | Lets directional keys move focus past the edge of the panes into adjacent tabs and spaces in the Herdr app, and between Neovim windows first when inside Neovim. |
| [**islee23520/herdr-move-to**](https://github.com/islee23520/herdr-move-to) | 1 | Moves the focused Herdr app pane or its whole tab to another space, a new space or another tab while the programs keep running. Opens with alt-m. |
| [**sahksas/herdr-pane-equalize**](https://github.com/sahksas/herdr-pane-equalize) | 1 | Replaces the Herdr app pane header so double-clicking between two side-by-side panes gives every pane in the row equal width. |
| [**dawidope/herdr-nav-history**](https://github.com/dawidope/herdr-nav-history) | 1 | Tracks focused panes, agents, tabs, spaces, and open Files or Changes panels in the Herdr app for browser-style back and forward navigation. Supports mouse side buttons, keyboard shortcuts, and a searchable history list. |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-focus-movement-and-resize-keys)**

### Herdr app dialogs that open a repository or branch as a new space

*18 projects. Dialogs that find a repository or branch and open it as a new space, choosing the folder, agent, model or machine.*

| Project | Stars | What it does |
|---|--:|---|
| [**thomasschafer/kiosk**](https://github.com/thomasschafer/kiosk) | 4 | Finds Git repositories and branches in the Herdr app and opens them as spaces or worktrees. |
| [**Izzy2024/More-Agent-Mod**](https://github.com/Izzy2024/More-Agent-Mod) | 3 | Adds coding agents Herdr does not ship, such as Oh My Pi, Command Code, Kilo Code and Qwen Code, to the + menu from a catalog or a custom command. Installs with npx. |
| [**cgill27/project-presets**](https://github.com/cgill27/project-presets) | 1 | Adds a fuzzy project picker to the Herdr app for local git checkouts. Each project sets whether to open the checkout or a fresh worktree, the branch name template, and which agent starts. |
| [**amster93/herdr-agent-menu**](https://github.com/amster93/herdr-agent-menu) | 1 | Replaces the tab bar's plus menu in the Herdr app with an agent list you control. Pins favorites to the top, hides agents you never start and shows only installed agents. |
| [**calebcauthon/herdr-quicktree**](https://github.com/calebcauthon/herdr-quicktree) | 0 | Adds buttons to the Herdr app Spaces sidebar, one per folder you set up, that open a new space on a fresh git worktree with your chosen agent and a terminal split. |
| [**viko16/herdr-git-repos**](https://github.com/viko16/herdr-git-repos) | 0 | Opens a Cmd+Shift+O search overlay listing local Git projects with path and open state in the Herdr app. Switches to the matching space or creates one. |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)**

### Herdr app docks, floating terminals and command launchers

*21 projects. Floating windows, icon rails, shelves and popups that launch saved commands or tools from the Herdr app window.*

| Project | Stars | What it does |
|---|--:|---|
| [**thuanlm215/herdr-float-space**](https://github.com/thuanlm215/herdr-float-space) | 8 | Adds a floating scratch window with terminal tabs and shared notes to the Herdr app. |
| [**doanhthong/herdr-atd-launcher**](https://github.com/doanhthong/herdr-atd-launcher) | 8 | Adds an Arc-style command palette mod for the Herdr app to launch coding agents, saved project commands, global scripts, and Herdr actions from one keyboard-driven popup. Jumps to running agents or opens saved project folders in new tabs or split panes. |
| [**dendenlarin/herdr-quick-terminal**](https://github.com/dendenlarin/herdr-quick-terminal) | 4 | Opens a persistent herdr-core shell in a centered overlay over the Herdr app with a single shortcut. Supports either one shared shell across every space or separate persistent shells per project folder. |
| [**ernestjsf/herdr-pins**](https://github.com/ernestjsf/herdr-pins) | 1 | Adds a pinned terminal pane to the Herdr app that follows the active space, so lazygit can sit in the same place for every repo. A pin ties a terminal to one space, one machine, or everywhere. |
| [**riyhs/herdr-tool-rail**](https://github.com/riyhs/herdr-tool-rail) | 1 | Adds a 40px icon rail to the right edge of the Herdr app window, like IntelliJ tool windows. Click an icon to open its panel in the side dock; each space keeps its own arrangement. |
| [**JinJieBeWater/herdr-t3-actions**](https://github.com/JinJieBeWater/herdr-t3-actions) | 1 | Adds T3 Code-style actions to the Herdr app top bar: run your last command with one click, pick from a list, and edit or add actions. |
| [**lforato/herdr-workspaces**](https://github.com/lforato/herdr-workspaces) | 1 | Saves Herdr app terminal layouts with tabs, split panes, and per-pane startup commands as projects and grouped profiles. Lets you create, edit, and launch saved workspaces from a keyboard-driven popup. |

**[All 21 projects →](catalog/03-herdr-app-mods.md#herdr-app-docks-floating-terminals-and-command-launchers)**

### Herdr app agent restart, resume and session restore

*26 projects. Mods that bring agents back after a restart, resume the same session in a pane, suspend idle agents or import Herdr TUI sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**dmazlum/herdr-revive**](https://github.com/dmazlum/herdr-revive) | 28 | Restores supported coding-agent sessions after a Herdr app restart and forks conversations into adjacent panes. |
| [**Heretikio/herdr-wake**](https://github.com/Heretikio/herdr-wake) | 20 | Starts herdr-core at boot on macOS and Linux, resumes coding-agent sessions with their original folders and flags after a reboot, and adds a Herdr app Sessions panel for restoring closed sessions. |
| [**thuanlm215/herdr-agent-resume**](https://github.com/thuanlm215/herdr-agent-resume) | 13 | Resumes agent conversations in restored Herdr app terminals after a restart using a keyboard shortcut or optional automatic resume. |
| [**sodam-ai/SoDam-Herdr-Session-Keeper**](https://github.com/sodam-ai/SoDam-Herdr-Session-Keeper) | 6 | Records Claude Code and Codex session IDs per Herdr app pane on Windows and restores conversations via an interactive picker or auto-resume after reboots or restarts. Also applies Herdr app updates with rollback protection while Herdr remains open. |
| [**CiprianSpiridon/herdr-migration**](https://github.com/CiprianSpiridon/herdr-migration) | 4 | Imports Herdr TUI workspaces, tabs, folders, and terminal splits into the Herdr app with backup and verification. |
| [**plopoyop/herdr-agent-sleep**](https://github.com/plopoyop/herdr-agent-sleep) | 3 | Quits agents that stay idle for a few minutes to free memory and lists them under a Sleeping section of the Agents list. Clicking one resumes its full conversation. |
| [**fakie-dev/herdr-suspender**](https://github.com/fakie-dev/herdr-suspender) | 3 | Puts idle Claude Code and Codex sessions in the Herdr app to sleep to free memory while preserving each tab and resuming the same conversation on demand. Ships a companion layout with a Sessions panel and restores running or sleeping tabs across app and computer restarts. |
| [**arhen/herdr-import**](https://github.com/arhen/herdr-import) | 2 | Imports Herdr TUI workspaces, tabs, and agent sessions into the Herdr app from a dialog, resuming each agent's conversation in place. |

**[All 26 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-restart-resume-and-session-restore)**

### Herdr app past-session search and history browsers

*18 projects. Popups and panels that search and resume earlier Claude Code, Codex, OpenCode and Pi sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**atuinsh/herdr-atuin-threads**](https://github.com/atuinsh/herdr-atuin-threads) | 38 | Lists Atuin-captured coding-agent threads in the Herdr app and resumes a selected session in a new tab. |
| [**inlet/herdr-sessions**](https://github.com/inlet/herdr-sessions) | 16 | Adds a Sessions side panel to the Herdr app listing closed Claude Code, Codex, Grok, OpenCode, and Pi sessions with summaries, branch details, costs, and pull requests. Lets you resume any session in a new tab or copy its ID, command, and transcript path. |
| [**avgvi/herdr-hopback**](https://github.com/avgvi/herdr-hopback) | 8 | Adds Herdr app shortcuts and a popup powered by hopback to search, pin, rename, and resume past sessions from Claude Code, Codex, OpenCode, Pi, and other agents. Also lets you jump to already-open sessions, reopen the latest folder session, and fork conversations across agents. |
| [**chetan/herdr-opencode-panel**](https://github.com/chetan/herdr-opencode-panel) | 2 | Adds a right-hand panel listing the OpenCode sessions of the selected terminal project, so you can resume one in a new tab or start fresh. |
| [**dltmdrbtjd/herdr-session-spotlight**](https://github.com/dltmdrbtjd/herdr-session-spotlight) | 1 | Adds a Cmd+K Spotlight search dialog to the Herdr app that indexes local Claude Code and Codex sessions in SQLite FTS5 with search operators and filter chips. Focuses running sessions in their exact terminal pane or resumes ended ones in their original directory. |
| [**lucasmen9527/herdr-session-search**](https://github.com/lucasmen9527/herdr-session-search) | 1 | Adds a `Cmd+Shift+H` full-text search dialog to the Herdr app backed by an incremental SQLite FTS5 trigram index across Claude Code, Codex, OMP, Pi, Gemini CLI, and OpenCode histories. Jumps to matching live terminals or resumes past sessions in a new tab. |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-past-session-search-and-history-browsers)**

### Herdr app plan-usage gauges in the status bar

*30 projects. Status-bar and top-bar gauges that show Claude, Codex and other subscription usage, reset times and pace.*

| Project | Stars | What it does |
|---|--:|---|
| [**nozikov/herdr-usage-limits**](https://github.com/nozikov/herdr-usage-limits) | 16 | Shows Claude Code and Codex subscription limits and session context in the Herdr app status bar. |
| [**dev-gvs/herdr-claude-usage**](https://github.com/dev-gvs/herdr-claude-usage) | 3 | Shows Claude plan usage and reset times in the Herdr app status bar. |
| [**werlang/herdr-usage-status**](https://github.com/werlang/herdr-usage-status) | 3 | Adds one usage gauge to the Herdr app bottom status bar that opens a panel with every available subscription limit. Covers Claude, Antigravity, and other providers, and hides those without data. |
| [**goul4rt/herdr-costusage**](https://github.com/goul4rt/herdr-costusage) | 3 | Adds the costusage layout and standalone usage-meter status-bar mod to track multi-account quotas and API-equivalent token costs across Claude Code, Codex, Antigravity, and local gateways. Opens a detail popover with a 35-day activity heatmap, per-model breakdowns, and live macOS CPU, memory, and port telemetry. |
| [**shentry/herdr-line**](https://github.com/shentry/herdr-line) | 2 | Adds a bottom status bar and live configurator to the Herdr app that passively tracks model, context usage, prompt-cache countdowns, git status, and subscription quotas across Claude Code, Codex, Antigravity, Devin, Pi, and Oh My Pi. Ships with six layout presets, four segment styles, and seven color palettes. |
| [**Abrahamism/herdr-opencode-go-usage**](https://github.com/Abrahamism/herdr-opencode-go-usage) | 1 | Adds a thin bar to the bottom of the Herdr app showing how much of each agent plan is spent, including OpenCode Go rolling and weekly windows, with a detail dialog. |
| [**illegalstudio/herdr-lazyagent**](https://github.com/illegalstudio/herdr-lazyagent) | 1 | Shows the highest used quota across providers as a Herdr app status-bar block and opens a centered usage panel on click. |
| [**berkeatac/herdr-usage-bar**](https://github.com/berkeatac/herdr-usage-bar) | 1 | Shows Codex, Claude, and Cursor subscription usage at the left of the Herdr app bottom bar. A provider picker chooses which to display, and the choice is remembered. |

**[All 30 projects →](catalog/03-herdr-app-mods.md#herdr-app-plan-usage-gauges-in-the-status-bar)**

### Herdr app per-provider quota and rate-limit panels

*35 projects. Side panels, popups, and sidebar blocks that monitor remaining subscription quota windows, reset countdowns, and gateway limits per provider.*

| Project | Stars | What it does |
|---|--:|---|
| [**dorokuma/herdr-magpie**](https://github.com/dorokuma/herdr-magpie) | 4 | Adds the Magpie layout and routing mods to the Herdr app to visualize live LLM gateway topology, multi-account provider quotas, prompt-cache hit rates, and per-request latency. Includes switchable flow themes, account masking, and an offline demo mode. |
| [**adamentwistle/limit-runway · herdr**](https://github.com/adamentwistle/limit-runway/tree/main/herdr) | 3 | Adds a Herdr app panel for monitoring Claude Code and Codex plan limits and pausing or resuming agents through the Runway CLI. |
| [**Delemangi/sandglass**](https://github.com/Delemangi/sandglass) | 3 | Adds a right-side Herdr app panel that tracks remaining plan usage across Claude Code, Codex, GitHub Copilot, Cursor, OpenCode Go, and Antigravity. Reads existing local CLI credentials to query each provider's usage endpoint. |
| [**0xRowdy/herdr-cliproxy**](https://github.com/0xRowdy/herdr-cliproxy) | 2 | Adds two floating windows for a CLIProxyAPI server: one with health, throughput and live provider quota, and a lighter one with account status and everyday account actions. |
| [**iyk2h/herdr-remaining**](https://github.com/iyk2h/herdr-remaining) | 2 | Displays Claude Code and Codex subscription limits and reset countdowns in a native Herdr app sidebar block using existing CLI logins. Offers bar and ring display styles, account pausing and ordering, and diagnostic export on macOS and Linux. |
| [**gabriel-mend/herdr-claude-plan-usage**](https://github.com/gabriel-mend/herdr-claude-plan-usage) | 2 | Adds a collapsible Plan usage sidebar mod to the Herdr app showing 5-hour and 7-day Claude Pro/Max rate-limit bars with reset countdowns. Pairs with herdr-claude-accounts to read limits from a Claude Code status-line hook. |
| [**cunderw/herdr-claude-usage**](https://github.com/cunderw/herdr-claude-usage) | 1 | Shows how much of your Claude 5-hour and weekly limits agents are using in a Herdr app popup, with a forecast of when they run out. |
| [**AlonsoSG0/herdr-opencode-usage**](https://github.com/AlonsoSG0/herdr-opencode-usage) | 1 | Shows your OpenCode Go usage and Zen balance in a narrow floating Herdr app panel, read from credentials OpenCode already stored. |
| [**sjennings/herdr-quota**](https://github.com/sjennings/herdr-quota) | 1 | Shows quota-axi provider quota windows, remaining percentage, and reset time in a native Herdr app pane that refreshes itself. Includes a launcher and an agent skill. |

**[All 35 projects →](catalog/03-herdr-app-mods.md#herdr-app-per-provider-quota-and-rate-limit-panels)**

### Herdr app multi-account switchers and profile launchers

*9 projects. Sidebar panels, tab-bar chips, and dialogs that switch between multiple Claude Code or Codex accounts and launch sessions under separate profile directories.*

| Project | Stars | What it does |
|---|--:|---|
| [**maskshell/herdr-provider-menu**](https://github.com/maskshell/herdr-provider-menu) | 2 | Launches Claude Code and Codex in Herdr app terminals with per-terminal provider identities read from cc-switch without altering global config. Supports copying a session and its workspace to a remote machine to resume under any available provider. |
| [**gabriel-mend/herdr-claude-accounts**](https://github.com/gabriel-mend/herdr-claude-accounts) | 2 | Adds a collapsible Accounts sidebar mod and optional top-bar badge to the Herdr app for switching between separate Claude Code profile folders. Lets users sign in, launch new Claude agents under a chosen account, sign out, or remove profiles. |
| [**hdoria/herdr-cc-accounts**](https://github.com/hdoria/herdr-cc-accounts) | 1 | Runs multiple Claude Code accounts side by side in the Herdr app by assigning a separate CLAUDE_CONFIG_DIR per account. Adds a tab-bar button and panel showing which account each pane uses and letting you add, log into, or remove accounts. |
| [**MrBullet/herdr-accounts**](https://github.com/MrBullet/herdr-accounts) | 0 | Runs multiple Codex and Claude Code accounts side by side in Herdr app panes and displays each account's usage limits and Codex reset credits in one dialog. Includes an optional sidebar status row, English and Turkish UI options, and a Python helper CLI. |
| [**saefty/herdr-corgi-accounts**](https://github.com/saefty/herdr-corgi-accounts) | 0 | Adds an account switcher to the Herdr app that maps spaces and worktrees to separate Claude Code accounts by folder or Git remote rules. Publishes the active context to companion Corgi mods and launches new agents with the matching Claude config directory. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-account-switchers-and-profile-launchers)**

### Herdr app token, cost and context usage dashboards

*28 projects. Dashboards that count tokens, cost, cache hits, context size and skills used by your agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 89 | Shows local token usage and model activity for Pi, Codex, Claude Code, OpenCode and Antigravity in a Herdr app dashboard. |
| [**coldtatooine/brutal-metrics**](https://github.com/coldtatooine/brutal-metrics) | 12 | Adds a brutalist Herdr app layout and metrics panel showing token counts, cache hit rates, Codex plan usage, and segmented context-window bars for Claude Code and Codex agents. Includes one-click compact and clear controls, pixel-art avatars, a live hc send message flowchart, and a Files panel. |
| [**namastex888/worthit**](https://github.com/namastex888/worthit) | 3 | Prices local Claude Code, Codex, and Antigravity logs at API rates in a CLI and Herdr app dialog to show what each subscription plan's weekly limit is worth. Reports tokens out, cost per merged pull request, unused allowance, and open-versus-closed model usage without an account. |
| [**adamentwistle/herdr-wrapped**](https://github.com/adamentwistle/herdr-wrapped) | 2 | Opens an overlay in the Herdr app with a shareable card of your Claude Code stats. Shows tokens, cost, busiest day and peak parallel agents, read from local transcripts. |
| [**gabriel-mend/herdr-claude-context**](https://github.com/gabriel-mend/herdr-claude-context) | 2 | Adds a collapsible Context sidebar mod to the Herdr app showing each Claude Code agent's token count, context-window fill bar, and space name across account profiles. Clicking a row focuses the agent, and a compact button sends /compact when idle or done. |
| [**e-kotov/herdr-cache-hit**](https://github.com/e-kotov/herdr-cache-hit) | 1 | Shows prompt-cache metrics and expiration alerts in Herdr TUI, with an experimental display-only Herdr app mod. |
| [**jgrecoarroyo/herdr-claude-session**](https://github.com/jgrecoarroyo/herdr-claude-session) | 1 | Adds sidebar sections and a page for the Claude Code conversation in the focused terminal, showing 5-hour and weekly usage, context, model, cost and every query sent. Reads local files only. |
| [**Gauravkalia/agent-session-health**](https://github.com/Gauravkalia/agent-session-health) | 1 | Monitors prompt-cache warmth, context growth, session cost, and burn rate for coding agents in a terminal status line and a Herdr app panel. Highlights cold caches and remaining prompts before auto-compaction. |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-token-cost-and-context-usage-dashboards)**

### Herdr app machine vitals and resource monitors

*18 projects. Panels and status bars showing CPU, memory, GPU, disk and network load of one or several machines.*

| Project | Stars | What it does |
|---|--:|---|
| [**mrolafsson/herdr-vitals**](https://github.com/mrolafsson/herdr-vitals) | 8 | Shows machine CPU, memory, disk and network activity in a Herdr app window or Herdr TUI popup, with resource alerts. |
| [**riyhs/herdr-bottom-bar-stats**](https://github.com/riyhs/herdr-bottom-bar-stats) | 2 | Adds a bottom status bar showing the active machine name with CPU, memory, disk and ping, following the active space so remote spaces show their own numbers. |
| [**ananjaemin/herdr-health-watch**](https://github.com/ananjaemin/herdr-health-watch) | 2 | Adds a local-first Herdr app panel that monitors CPU, memory pressure, swap growth, disk storage, and optional processes using the external Vitals collector. Includes configurable health alerts, scoped exclusions, bounded event history, and four UI languages. |
| [**FoxCreate/herdr-vitals-windows**](https://github.com/FoxCreate/herdr-vitals-windows) | 1 | Shows live Windows PC vitals in the Herdr app: CPU per core, memory, swap, load, NVIDIA GPU, network, and disks, with a one-word health check. Ports the Vitals mod, which reads only Linux and macOS. |
| [**bryan-duarte/herdwatch**](https://github.com/bryan-duarte/herdwatch) | 1 | Adds a btop-style console and status pill to the Herdr app for monitoring remote SSH hosts over plain SSH without a server daemon. Displays per-core CPU, memory, disk, running agents, listening ports, Git worktrees, and Docker usage with actions to kill processes, forward ports, or clean up worktrees. |
| [**jeffarese/herdr-stats-mod**](https://github.com/jeffarese/herdr-stats-mod) | 1 | Displays live CPU, memory, GPU, network, disk, and temperature metrics in the Herdr app alongside which agent or terminal is consuming them. Adapts its layout to fit sidebars, the status bar, the tab bar, or an edge drawer. |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-machine-vitals-and-resource-monitors)**

### Herdr app live diagrams of agents and their helpers

*17 projects. Panels and sidebar blocks that show agents, subagents and helpers as a nested tree or live diagram.*

| Project | Stars | What it does |
|---|--:|---|
| [**MarcozVD/herdr-agent-flow**](https://github.com/MarcozVD/herdr-agent-flow) | 11 | Maps agents, subagents and their messages in the current Herdr app space as a live diagram or timeline. |
| [**LeaveMyYard/herdr-panorama**](https://github.com/LeaveMyYard/herdr-panorama) | 3 | Shows Claude Code agent sessions and their subagents in a Herdr TUI swarm view, with native Herdr app sidebar and graph mods. |
| [**adamentwistle/herdr-herd**](https://github.com/adamentwistle/herdr-herd) | 2 | Adds a side panel mapping everything a Claude Code session started, with a row per agent describing what it is doing. |
| [**fedorovvvv/herdr-omp-progress**](https://github.com/fedorovvvv/herdr-omp-progress) | 2 | Shows how many subagents each omp agent has working and its progress in the Herdr app Agents panel, grouped by space. Includes omp extensions that report the data. |
| [**sanshansss/herdr-routing-layout**](https://github.com/sanshansss/herdr-routing-layout) | 2 | Adds a Herdr app layout and Routing panel that animates live Magpie agent-to-model routing alongside per-session context window breakdowns. Keeps the Skillshare panel available while toggling the Routing view beside Files and Changes. |
| [**jenthous/herdr-app-agent-map**](https://github.com/jenthous/herdr-app-agent-map) | 1 | Opens one Herdr app window with a board per computer and a tree of hc session, space, tab, agent, and sub-agents, with jump-to-agent. Shows which agents are waiting for you. |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-live-diagrams-of-agents-and-their-helpers)**

### Herdr app chat views for agent terminals

*16 projects. Mods that render a coding agent's terminal session as a chat with message bubbles, tool cards and a reply box.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-chat**](https://github.com/ChmaraX/herdr-chat) | 37 | Adds a native chat interface in Herdr app tabs for Pi, Claude Code and Codex, with streamed messages and tool approval cards. |
| [**naruse/herdr-chat**](https://github.com/naruse/herdr-chat) | 8 | Adds a chat interface for Claude Code and Codex agents in the Herdr app, with live replies and terminal access. |
| [**AIPIXZ/herdr-chat-plus**](https://github.com/AIPIXZ/herdr-chat-plus) | 6 | Adds a Chat and TUI Herdr app layout for Claude Code, Codex, and Antigravity sessions with rich Markdown rendering, file and diff previews, and queued follow-up messages. Also includes multi-route SSH machine switching, image zoom previews, and Catppuccin light and dark themes. |
| [**tackcrypto1031/tackbear-herdr-mod**](https://github.com/tackcrypto1031/tackbear-herdr-mod) | 4 | Adds a Herdr app layout with a chat-style input box, file and image attachments, and model and reasoning controls. |
| [**adamentwistle/herdr-claude-chat**](https://github.com/adamentwistle/herdr-claude-chat) | 3 | Swaps a live Claude Code session between its terminal and a chat view with one key. |
| [**ryanrozich/herdr-agent-threads**](https://github.com/ryanrozich/herdr-agent-threads) | 3 | Opens a Herdr app pane beside an agent terminal that shows the session as a chat, with each prompt in a bubble and the reply beneath it. |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-chat-views-for-agent-terminals)**

### Herdr app prompt history, turn summaries and agent timelines

*12 projects. Panels that list the prompts you sent, summarize finished turns, replay agent runs or show a plan or tool-call log.*

| Project | Stars | What it does |
|---|--:|---|
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,084 | Shows a read-only project map beside Herdr app terminals, using PLAN.md or inferred Git branches and worktrees. |
| [**dendenlarin/herdr-agent-plans**](https://github.com/dendenlarin/herdr-agent-plans) | 11 | Shows your coding agent's plan beside it in the Herdr app, taken from Claude Code plan mode and Codex Plan Mode. One panel per space. |
| [**adamentwistle/herdr-timelapse**](https://github.com/adamentwistle/herdr-timelapse) | 2 | Adds an overlay to the Herdr app that replays a past Claude Code agent run in 30 seconds to 2 minutes. Shows agents, tool calls and a draggable timeline. |
| [**doominkim/herdr-prompt-jump**](https://github.com/doominkim/herdr-prompt-jump) | 1 | Lists the prompts typed into the focused Claude Code, Codex or omp session in a Herdr app side panel, oldest first. Clicking one jumps the terminal to that point. |
| [**doanhthong/herdr-atd-convo-readmode**](https://github.com/doanhthong/herdr-atd-convo-readmode) | 1 | Opens a Read Mode tab or docked sidebar in the Herdr app that renders agent conversations and copied terminal text as formatted Markdown documents with a prompt table of contents and collapsed tool-call summaries. |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-prompt-history-turn-summaries-and-agent-timelines)**

### Herdr app Git sidebar for staging, stashing and branch switching

*32 projects. Side panels and lazygit launchers for staging, committing, stashing and switching branches in the focused repository.*

| Project | Stars | What it does |
|---|--:|---|
| [**XicuM/smart-git**](https://github.com/XicuM/smart-git) | 22 | Replaces the Herdr app Changes sidebar with a lazygit-style Git panel for files, branches, commits, stashes, worktrees, and submodules. Opens diffs beside terminals and supports line-level staging, interactive rebasing, conflict resolution, and agent-written commit messages. |
| [**LaiqianDS/herdr-mods**](https://github.com/LaiqianDS/herdr-mods) | 11 | Adds a Herdr app Git panel for diffs, staging, commits and branch switching, alongside a file-icons mod. |
| [**sangit0/herdr-code-review**](https://github.com/sangit0/herdr-code-review) | 9 | Adds a VS Code-style Source Control mod with branch switching, push and pull, tabbed diffs and line comments that you can send to a coding agent. |
| [**aBER0724/herdr-git-changes**](https://github.com/aBER0724/herdr-git-changes) | 6 | Adds a Herdr app Git panel for staging, commits, stashes, history, and diff inspection. |
| [**JeHwanYoo/herdr-git-mods**](https://github.com/JeHwanYoo/herdr-git-mods) | 3 | Adds a right-hand Git client pane to the Herdr app for reviewing side-by-side diffs, staging changes, browsing a commit lane graph, and running interactive rebases and branch operations. |
| [**o101k/herdr-lazygit**](https://github.com/o101k/herdr-lazygit) | 2 | Adds a Lazygit button next to Files and Changes in the Herdr app top bar that opens a right-side panel running lazygit for the active space repo. |
| [**arvi/herdr-mod-git-in-changes**](https://github.com/arvi/herdr-mod-git-in-changes) | 2 | Replaces the Herdr app Changes panel with a lazygit-style Git sidebar for staging hunks, inspecting side-by-side diffs, switching branches, viewing commit graphs, and listing pull requests. Includes a palette toggle to switch between the default and improved panel. |
| [**wkruan/herdr-app-perforce**](https://github.com/wkruan/herdr-app-perforce) | 1 | Adds a read-only Perforce panel to the Herdr app right sidebar showing pending changelists for the shown space. |

**[All 32 projects →](catalog/03-herdr-app-mods.md#herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)**

### Herdr app branch-graph overlays with merge and rebase actions

*9 projects. Panels and overlays that draw the branch and commit graph and offer merge, rebase and other history actions.*

| Project | Stars | What it does |
|---|--:|---|
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 56 | Shows a Git commit graph in the Herdr app and offers branch, merge, rebase, and other repository actions. |
| [**TomiXRM/git-grapher**](https://github.com/TomiXRM/git-grapher) | 4 | Adds a git client to the Herdr app with a commit graph, diffs, branches, worktrees, stashes, and common git operations in a tab or pane. |
| [**kaishin/herdr-git-mod**](https://github.com/kaishin/herdr-git-mod) | 0 | Adds a Git panel for the focused terminal's checkout with a commit graph, open pull requests and branch switching. Asks for confirmation before pull, push, branch switch and PR checkout. |
| [**dhoaibao/herdr-mods · git-panel**](https://github.com/dhoaibao/herdr-mods/tree/main/git-panel) | 0 | Opens a repository overlay in the Herdr app with a colored commit graph, everyday git buttons, and views of branches, tags, stashes and the reflog, with cherry-pick, revert, stash and branch actions. |
| [**andreabedini/herdr-jj**](https://github.com/andreabedini/herdr-jj) | 0 | Displays the focused Jujutsu repository as an interactive change graph in a Herdr app pane, dialog, or tab. Tracks workspace tabs, diffs, and status messages while supporting commit, undo, fetch, push, and drag-to-reshape operations. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)**

### Herdr app code-review panes with inline comments and threads

*33 projects. Panes that show an agent's diffs with inline comments, walkthroughs and review threads, then send the feedback back to the agent.*

| Project | Stars | What it does |
|---|--:|---|
| [**iampedii/herdr-redline**](https://github.com/iampedii/herdr-redline) | 40 | Reviews GitHub pull requests and GitLab merge requests in the Herdr app with worktree checkout, diffs, and inline comments. |
| [**vytasgavelis/herdr-reviewer**](https://github.com/vytasgavelis/herdr-reviewer) | 17 | Adds syntax-colored diffs and inline review comments to the Herdr app Changes panel and sends comments to an agent. |
| [**jakub-tucek/herdr-annotator**](https://github.com/jakub-tucek/herdr-annotator) | 11 | Adds code review to the Herdr app with branch and working-tree diffs, inline comments and GitHub pull-request threads for local or SSH worktrees. |
| [**dmazlum/herdr-walkthrough**](https://github.com/dmazlum/herdr-walkthrough) | 11 | Uses Claude Code to turn a repository diff into an ordered, explained walkthrough in the Herdr app. |
| [**jobace78/herdr-hunk-pane**](https://github.com/jobace78/herdr-hunk-pane) | 4 | Opens a hunk pane in the current Herdr app tab showing the uncommitted changes of the git repositories you add to it. Notes written there reach your agents, which answer in the note's thread. |
| [**Mantiq-com/herdr-commit-review**](https://github.com/Mantiq-com/herdr-commit-review) | 3 | Reviews a branch, chosen commits or uncommitted changes like a pull request, with per-file checkboxes and line comments. A small command lets agents read, answer and resolve comments or leave their own. |
| [**rgonek/Juhas**](https://github.com/rgonek/Juhas) | 3 | Reviews your agent's commits, a branch's combined diff or uncommitted work in unified or split view in the Herdr app. Collects line, range and file comments into one review and sends it to your agent. |
| [**yycholla/herdr-easel-mod**](https://github.com/yycholla/herdr-easel-mod) | 2 | Adds a native GPUI review pane beside a coding agent terminal with artifact versions, source, annotations and agent chat. Includes a Rust helper and MCP server. |
| [**chandrasekharan98/herdr-ez-annotate**](https://github.com/chandrasekharan98/herdr-ez-annotate) | 2 | Adds a Herdr app panel for selecting terminal output, marking lines as approved, commented, or flagged for deletion, and sending review notes back to the agent. |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-code-review-panes-with-inline-comments-and-threads)**

### Herdr app Plannotator, Roborev and plan-review panes

*7 projects. Panes that bring external review tools, annotated plans and review jobs into a tab beside the agent.*

| Project | Stars | What it does |
|---|--:|---|
| [**iuliansafta/herdr-plannotator**](https://github.com/iuliansafta/herdr-plannotator) | 1 | Opens Plannotator plan reviews, annotated Markdown files and code reviews in a pane beside your agent in the Herdr app. Lets you comment on text or diff lines, then approve or send feedback back to the agent. |
| [**atayarani/herdr-plannotator-inbox**](https://github.com/atayarani/herdr-plannotator-inbox) | 0 | Shows your Plannotator Inbox threads inside the Herdr app, with a status-bar count and a notification when an agent asks something new. Lets you answer question cards and send replies back to the agent. |
| [**gadenbuie/herdr-mod-plannotator**](https://github.com/gadenbuie/herdr-mod-plannotator) | 0 | Adds a Plannotator tab beside Files and Changes in the Herdr app that lists the Plannotator Inbox threads agents left for you. Lets you read threads, answer questions by clicking choices, mark actions done, and reply. |
| [**gadenbuie/herdr-mod-roborev**](https://github.com/gadenbuie/herdr-mod-roborev) | 0 | Adds a Roborev tab beside Files and Changes in the Herdr app that shows roborev review jobs for the current checkout as a tree of running, queued and done jobs. |

**[All 7 projects →](catalog/03-herdr-app-mods.md#herdr-app-plannotator-roborev-and-plan-review-panes)**

### Herdr app GitHub and GitLab pull request panels

*38 projects. Panels, badges and dialogs that list your pull requests and merge requests with CI, checks and review state.*

| Project | Stars | What it does |
|---|--:|---|
| [**jjangsky/herdr-pr-flow**](https://github.com/jjangsky/herdr-pr-flow) | 11 | Shows agent pull requests in a Herdr app panel with CI, review and post-merge workflow status, plus optional merge and diff comments. |
| [**ashrodan/ship-it**](https://github.com/ashrodan/ship-it) | 4 | Adds pull request status, checks, review threads, and change inspection to the Herdr app. |
| [**noah4520/herdr-pr-list**](https://github.com/noah4520/herdr-pr-list) | 4 | Adds a read-only GitHub pull requests side panel and tab-bar button to the Herdr app using the local gh CLI. Shows the focused branch's pull request alongside your open and review-requested pull requests with review and check status. |
| [**rafael-adcp/herdr-personal-cockpit**](https://github.com/rafael-adcp/herdr-personal-cockpit) | 3 | Adds side panels to the Herdr app window listing your open pull requests across repositories, with Jira and CI checks, next to the terminals. |
| [**lw396/herdr-plugin-github**](https://github.com/lw396/herdr-plugin-github) | 2 | Browses, reads and reviews the Issues and Pull Requests of the current repository in a side panel, modeled on the VS Code GitHub Pull Requests extension. Uses the gh CLI on the machine that hosts the folder. |
| [**rem-aster/herdr-gitlab**](https://github.com/rem-aster/herdr-gitlab) | 2 | Adds a Herdr app side panel for GitLab showing the branch's merge request and pipeline, open merge requests and issues. |
| [**NikosTsompanides/herdr-pr-reviews**](https://github.com/NikosTsompanides/herdr-pr-reviews) | 2 | Adds a side panel that lists GitHub pull requests waiting on your review. One click checks the PR out in its own worktree and starts your coding agent there with a prompt you set. |
| [**jeffarese/herdr-prs**](https://github.com/jeffarese/herdr-prs) | 2 | Adds a Herdr app right-hand sidebar listing open GitHub pull requests across your repositories, grouped by CI check state. Filters by authored, review-requested, draft, or ready-to-merge pull requests with size badges and per-check status indicators. |
| [**NazzarenoGiannelli/herdr-roundup**](https://github.com/NazzarenoGiannelli/herdr-roundup) | 1 | Adds a Herdr app panel that lists open pull requests and issues for the GitHub users and organizations you pick. Lets you read the conversation, comment, and merge without leaving Herdr. |

**[All 38 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-and-gitlab-pull-request-panels)**

### Herdr app worktree setup and per-worktree helpers

*16 projects. Mods that create worktrees with agents, copy ignored files into them, run setup scripts and open a space per worktree.*

| Project | Stars | What it does |
|---|--:|---|
| [**BowgartField/herdr-layout-worktree-bootstrap**](https://github.com/BowgartField/herdr-layout-worktree-bootstrap) | 2 | Copies local files into a new worktree and runs its setup script, and runs teardown on removal, with native progress in the Herdr app. Uses only JavaScript mods and a POSIX sh worker. |
| [**saefty/herdr-corgi-worktrees**](https://github.com/saefty/herdr-corgi-worktrees) | 1 | Tracks local Git checkouts and agent worktrees with unpushed commits or recent changes in a Herdr app panel, with one-click links to open them in an editor or space. Also draws a colored branch-lane commit history tree locally without fetching or modifying repositories. |
| [**SentioLabs/herdr-wt**](https://github.com/SentioLabs/herdr-wt) | 1 | Opens, creates, and removes Git worktrees with worktrunk from a single Herdr app dialog across local and remote machines. |
| [**radiosilence/grove**](https://github.com/radiosilence/grove) | 0 | Opens a git worktree dialog with Worktrees, Pull requests, Issues and Folders tabs behind one search box. Opens the selection as a space, creating the worktree first when needed. |
| [**geooff/herdr-one-agent-one-worktree**](https://github.com/geooff/herdr-one-agent-one-worktree) | 0 | Opens one Herdr app dialog that starts a new space with an agent in its own git worktree, following the one agent, one worktree, one PR pattern. Names the space after the issue and later the PR. |
| [**madwire/herdr-worktreeinclude**](https://github.com/madwire/herdr-worktreeinclude) | 0 | Copies the gitignored files listed in a .worktreeinclude file, such as .env, into every new git worktree of a repo. Works with Herdr's New worktree, Claude Code and plain git worktree add. |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-worktree-setup-and-per-worktree-helpers)**

### Herdr app file explorers and Files panel upgrades

*31 projects. Replacements and add-ons for the Files panel, with trees, git status, tabs, transfers, wrapping and context menus.*

| Project | Stars | What it does |
|---|--:|---|
| [**Srv-02/herdr-filerpro**](https://github.com/Srv-02/herdr-filerpro) | 13 | Adds a Herdr app file panel for browsing and transferring files on local and SSH machines. |
| [**werlang/herdr-file-editor**](https://github.com/werlang/herdr-file-editor) | 6 | Adds a file browser panel and tabbed file viewer to the Herdr app with syntax highlighting, Markdown and SVG previews, image zoom and live filesystem watching. |
| [**vladimiryakimenko/herdr-files-transfer**](https://github.com/vladimiryakimenko/herdr-files-transfer) | 3 | Replaces the Files panel with one that downloads, uploads, renames, moves to Trash or deletes files from a right-click menu, locally and on remote machines over SSH, with VS Code file icons. |
| [**chenweil/herdr-along**](https://github.com/chenweil/herdr-along) | 2 | Adds a right-click menu to the Herdr app Files and Changes panels to copy a file's absolute, relative, or bare name, and a Machines button to toggle herdr-core machines. Ships as a full layout and as standalone panel mods. |
| [**jjongkwann/herdr-files-plus**](https://github.com/jjongkwann/herdr-files-plus) | 1 | Upgrades the Herdr app Files panel with wrapped source lines, rendered Markdown and HTML previews, and native Mermaid diagrams. The open file updates when it changes on disk. |
| [**mchlkim/herdr-file-explorer**](https://github.com/mchlkim/herdr-file-explorer) | 1 | Adds a Files panel showing the focused pane's folder as a lazy tree with git status letters. Opens clicked files in their own tab for editing or colored preview. |
| [**vampik33/herdr-file-tabs**](https://github.com/vampik33/herdr-file-tabs) | 1 | Opens a text file clicked in the Herdr app Files panel in its own tab with rendered Markdown or highlighted code and an Edit button for a terminal editor. Sends other files to the default desktop app. |
| [**bersimao/herdr-agent-files**](https://github.com/bersimao/herdr-agent-files) | 1 | Lists every file a Claude Code or Codex session read, edited, wrote, or mentioned in a toggleable Herdr app side panel. Reveals any selected entry in Finder, Explorer (including WSL paths), or the Linux file manager. |

**[All 31 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-explorers-and-files-panel-upgrades)**

### Herdr app Markdown readers and file previewers

*33 projects. Panes and panels that render Markdown, HTML, PDF and image files next to the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**ryanthedev/herdr-md**](https://github.com/ryanthedev/herdr-md) | 19 | Renders a Markdown file natively in a Herdr app pane with theme colors, real heading sizes, tables, task lists, callouts and images. |
| [**jgrecoarroyo/herdr-markdown**](https://github.com/jgrecoarroyo/herdr-markdown) | 7 | Opens a Markdown file in a rendered viewer beside the conversation when you cmd-click its path in the Herdr app terminal. Includes a picker for paths mentioned in the terminal and reloads as the agent edits. |
| [**gsydler/herdr-cria · file-preview**](https://github.com/gsydler/herdr-cria/tree/main/file-preview) | 6 | Opens one file read-only in a tab or split with a viewer for its type, covering Markdown, PDF, images, CSV and TSV tables, JSON trees and code. Reloads when the file changes on disk. |
| [**ohneda/herdr-markdown-browser**](https://github.com/ohneda/herdr-markdown-browser) | 1 | Adds a Herdr app right-edge panel listing the project's Markdown files and renders the clicked one in a preview pane. |
| [**kissmikijr/herdr-markdown-reader**](https://github.com/kissmikijr/herdr-markdown-reader) | 1 | Opens a Markdown reader in the Herdr app as a dialog, tab or pane beside a terminal, starting in the selected terminal's folder. |
| [**jmoyers/herdr-artifacts**](https://github.com/jmoyers/herdr-artifacts) | 1 | Adds a Herdr app panel beside Files and Changes that lists the claude.ai artifacts published in a Claude Code conversation. Can switch to the whole space and shows other links the agent wrote. |
| [**giacolees/herdr-reader**](https://github.com/giacolees/herdr-reader) | 1 | Adds a Markdown reader and local-file editor to the Herdr app. Opens a document beside a terminal, shows rendered text, and lets you switch to source editing and save. |
| [**sahksas/herdr-image-view**](https://github.com/sahksas/herdr-image-view) | 1 | Opens clicked or Ctrl+clicked terminal image paths and file links in a large dimmed-window overlay inside the Herdr app. Supports both local terminals and remote SSH sessions via hc exec. |
| [**TanviirDev/herdr-preview**](https://github.com/TanviirDev/herdr-preview) | 1 | Adds a Preview panel to the Herdr app that renders live-reloading Markdown and shows HTML files and localhost web pages in a native WebKit view on macOS. Also supports Cmd-clicking Markdown links in terminal output to open them in the panel. |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-markdown-readers-and-file-previewers)**

### Herdr app file and content search dialogs

*7 projects. Fuzzy and ripgrep dialogs that search files by name or content from the focused terminal's folder.*

| Project | Stars | What it does |
|---|--:|---|
| [**napalmpapalam/herdr-find-in-files**](https://github.com/napalmpapalam/herdr-find-in-files) | 2 | Searches the focused terminal repo with ripgrep in a JetBrains-style dialog, showing hits as you type with a preview of the selected lines. |
| [**Mantiq-com/herdr-telescope**](https://github.com/Mantiq-com/herdr-telescope) | 2 | Opens a telescope.nvim-style dialog in the Herdr app that searches files by name or content with fuzzy, exact or regex matching. Previews the match and opens it in your editor at that line. |
| [**arjunmahishi/herdr-file-picker**](https://github.com/arjunmahishi/herdr-file-picker) | 1 | Opens fzf in a centered dialog on Cmd+O over the focused terminal's directory, and runs mapped fzf keys on the picked file in a split or popup. |
| [**andre0xFF/herdr-mods**](https://github.com/andre0xFF/herdr-mods) | 0 | Adds Zed-style project search and replace to the Herdr app, with matches grouped by file, a live preview, regex and glob options, inline replace and undo. Enter opens a match in a viewer pane beside your shell. |

**[All 7 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-and-content-search-dialogs)**

### Herdr app editors and open-in-editor actions

*15 projects. Mods that open the current folder or file in VS Code, Zed or another editor, or embed a small editor in a pane.*

| Project | Stars | What it does |
|---|--:|---|
| [**CacaoRick/herdr-open-vscode**](https://github.com/CacaoRick/herdr-open-vscode) | 7 | Opens the focused Herdr app terminal folder in VS Code locally or through Remote SSH, including SSH-connected WSL. |
| [**ReidenXerx/herdr-editor**](https://github.com/ReidenXerx/herdr-editor) | 3 | Adds tabbed editor and files-editor mods to the Herdr app so you can edit files beside running agents without silently overwriting their disk changes on save. Supports syntax highlighting, project formatters, go-to-line, Markdown preview, and opening files in an external editor. |
| [**tomislavpet/herdr-files-open-with**](https://github.com/tomislavpet/herdr-files-open-with) | 2 | Adds a right-click menu to the Herdr app Files panel that opens a file or folder in VS Code, Preview, Quick Look or the default app. |
| [**XEric7/herdr-vscode-bridge**](https://github.com/XEric7/herdr-vscode-bridge) | 1 | Opens the focused Herdr app terminal folder or clicked terminal file links at their exact line and column in VS Code, including WSL and Remote-SSH sessions. |
| [**edalicioh/herdr-lazyvim-files**](https://github.com/edalicioh/herdr-lazyvim-files) | 0 | Adds an Open in LazyVim action to the Herdr app Files panel preview that sends the file to an existing Neovim pane, asks which one if several, or starts Neovim. Includes a variant keeping Material Icon Theme icons. |
| [**atleugim/herdr-open-with-zed**](https://github.com/atleugim/herdr-open-with-zed) | 0 | Adds an Open with Zed row to the Herdr app + menu that opens the focused terminal's folder in Zed. Tries several launch methods across macOS, Windows and Linux. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-editors-and-open-in-editor-actions)**

### Herdr app note-taking panes and scratchpads

*15 projects. Note-taking mods, from per-space Markdown notes and scratchpads to Obsidian vault and Apple Notes style apps.*

| Project | Stars | What it does |
|---|--:|---|
| [**anderssonq/herdsidian**](https://github.com/anderssonq/herdsidian) | 5 | Adds an Obsidian vault sidebar to the Herdr app for browsing and editing notes beside agents. |
| [**cunderw/herdr-obsidian**](https://github.com/cunderw/herdr-obsidian) | 1 | Opens your Obsidian vault in the Herdr app with note search, in-note search and shared notes between you and your agents. |
| [**rgonek/Sakwa**](https://github.com/rgonek/Sakwa) | 1 | Keeps notes in the Herdr app, one per tab, one per space and one global note, saved as you type. Supports checklists and opening a note in its own tab. |
| [**pbleisch/herdr-reading-list**](https://github.com/pbleisch/herdr-reading-list) | 1 | Adds a Herdr app panel listing files and links that agents put up for you to read. Agents add items with an rl command that takes a file and a note. |
| [**Artunn/notepad**](https://github.com/Artunn/notepad) | 1 | Turns the Herdr app into an Apple Notes-style workspace with folder-organized Markdown notes, a clean note editor, and project-grouped agents. Lets you right-click selected note text or run a full note directly into a new coding agent while tracking Claude Code limits. |
| [**mattsandovalb/herdr-markdown-notes**](https://github.com/mattsandovalb/herdr-markdown-notes) | 0 | Adds a Herdr app panel that browses, searches and edits a folder of Markdown notes, including an Obsidian vault. Offers visual, raw and split editing with autosave and wiki links. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-note-taking-panes-and-scratchpads)**

### Herdr app embedded browsers and window viewers

*14 projects. Mods that show a Chromium browser, a terminal browser or another macOS window inside a Herdr app pane.*

| Project | Stars | What it does |
|---|--:|---|
| [**Abrahamism/herdr-browser**](https://github.com/Abrahamism/herdr-browser) | 7 | Controls a dedicated Chromium browser through CDP and adds a Herdr app panel for listing and switching its tabs. |
| [**DeevsDeevs/deevs-herdr-kit**](https://github.com/DeevsDeevs/deevs-herdr-kit) | 7 | Adds Herdr app mods for viewing and controlling agent-browser sessions and browsing images from agent conversations. |
| [**vedovato/terminal-browser-qa-walk**](https://github.com/vedovato/terminal-browser-qa-walk) | 2 | Opens a terminal-browser window beside your terminals from a popup where you type a URL and choose where it opens. |
| [**Stormxftw/herdr-webtab**](https://github.com/Stormxftw/herdr-webtab) | 2 | Embeds a live Chromium browser tab natively inside the Herdr app that you and Claude Code, Codex, or Pi can share over CDP and MCP. Includes a browser tab strip, console error strip, observe-only toggle, and shell command guard. |
| [**jeffarese/chrome-pane**](https://github.com/jeffarese/chrome-pane) | 1 | Embeds your live, signed-in macOS Chrome session inside a Herdr pane via remote debugging so both you and coding agents can inspect and drive authenticated pages. Ships with a Herdr app mod, tab controls, and an agent skill. |
| [**JohnWom/herdr-link-peek**](https://github.com/JohnWom/herdr-link-peek) | 1 | Previews URLs double-clicked in any Herdr app terminal inside a floating overlay browser or metadata card without stealing keyboard focus. Supports keeping the page as a space tab or opening it in your default browser. |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-embedded-browsers-and-window-viewers)**

### Herdr app diagram, drawing and generated-UI panes

*15 projects. Panes that draw Mermaid flowcharts, codebase maps, Excalidraw sketches, annotated screenshots and agent-written UI.*

| Project | Stars | What it does |
|---|--:|---|
| [**chappse6/herdr-blueprint-app**](https://github.com/chappse6/herdr-blueprint-app) | 27 | Displays agent-written Mermaid flowcharts beside Herdr app sessions and sends clicked diagram changes back to the agent. |
| [**lukachi/openGPUI**](https://github.com/lukachi/openGPUI) | 3 | Draws native UI an agent writes in OpenUI Lang, such as forms, tables, charts and diagrams, in a Herdr app pane. Sends button clicks and form values back to the agent. |
| [**MarcozVD/herdr-pizarra**](https://github.com/MarcozVD/herdr-pizarra) | 1 | Adds a shared whiteboard beside your terminal as a Herdr app mod, Herdr TUI plugin, and Claude Code plugin with pen, shapes, arrows, notes, and screens. Sends PNG snapshots, scene JSON, and human edit diffs directly to coding agents. |
| [**petertornstrand/herdr-app-diagrams**](https://github.com/petertornstrand/herdr-app-diagrams) | 1 | Draws Mermaid flowcharts requested from an agent, such as session plans, processes, or data models, in a Herdr app side panel or pane with pan, zoom, and macOS PNG export. Lets you annotate boxes in edit mode to send diagram or code updates back to the agent and retains unpinned diagrams for 30 days. |
| [**zengjie/herdr-floorplan**](https://github.com/zengjie/herdr-floorplan) | 1 | Explores Floorplan codebase architecture maps in a native Herdr app tab so you can trace dependencies, inspect call paths, and generate maps or ask questions with Codex. |
| [**PieterLuypaert/chartroom**](https://github.com/PieterLuypaert/chartroom) | 0 | Adds a Herdr app panel that draws an interactive map of a codebase, with parts as cards and lines for what uses what. Uses your own Claude to name parts and describe files, and answers questions about any piece. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-diagram-drawing-and-generated-ui-panes)**

### Herdr app copy, quote, selection and dictation helpers

*28 projects. Mods that copy, quote or pick text from terminal output, synchronize typing across panes or dictate speech into an agent.*

| Project | Stars | What it does |
|---|--:|---|
| [**korolr/herdr-prompt-editor**](https://github.com/korolr/herdr-prompt-editor) | 3 | Replaces the external prompt editor for Ctrl+G in Claude Code, Codex, and Pi with a docked multi-line text editor inside the Herdr app pane. Preserves unsent drafts, supports undo and redo, and submits prompts on Enter. |
| [**jspoynor/herdr-copy-on-select**](https://github.com/jspoynor/herdr-copy-on-select) | 2 | Copies text to the clipboard as soon as you release the mouse after selecting in any Herdr app terminal. |
| [**zamonia500/herdr-copy-mode**](https://github.com/zamonia500/herdr-copy-mode) | 2 | Opens a terminal's screen and scrollback read-only in nvim in a new tab, giving the Herdr app a tmux or WezTerm-style keyboard copy mode. Yanks go to the system clipboard. |
| [**ohneda/herdr-sync-panes**](https://github.com/ohneda/herdr-sync-panes) | 1 | Types into every terminal of one Herdr app tab at once, like tmux synchronize-panes. A tab bar pill shows the sync state and stops it with a click. |
| [**saefty/herdr-corgi-dictate**](https://github.com/saefty/herdr-corgi-dictate) | 1 | Adds local, private dictation to the Herdr app: press a key, speak, and the transcribed text lands in the focused terminal, ready to edit before sending. |
| [**georgeaf18/herdr-dictate**](https://github.com/georgeaf18/herdr-dictate) | 1 | Adds local, on-device voice-to-text dictation to Herdr app terminals on Apple Silicon Macs using Parakeet TDT v3 and Silero VAD. Toggles recording with Cmd+M or an optional floating mic button and pastes transcribed text at the prompt without submitting. |
| [**RoverWillemars/Herdr-Voice-Agent**](https://github.com/RoverWillemars/Herdr-Voice-Agent) | 0 | Reads agents' replies aloud in a floating banner in the Herdr app, summarizing long ones with Claude Haiku, and lets you speak a prompt to the focused agent. Uses Piper voices chosen per agent. |
| [**Theyisuskill/herdr-voice**](https://github.com/Theyisuskill/herdr-voice) | 0 | Adds a dictation control to the Herdr app layout status row that records, transcribes and delivers speech into the focused terminal, with a cancel control and a five-minute cap. |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-copy-quote-selection-and-dictation-helpers)**

### Herdr app Linear issue panels

*9 projects. Panels and popups that list, filter and edit your Linear issues and start an agent on one.*

| Project | Stars | What it does |
|---|--:|---|
| [**dantech99/herdr-linear**](https://github.com/dantech99/herdr-linear) | 3 | Lists your open Linear issues with filters and an Agent button on each that starts a coding agent on it in a fresh git worktree. |
| [**jenthous/herdr-app-linear**](https://github.com/jenthous/herdr-app-linear) | 1 | Opens a floating Linear window in the Herdr app with your open issues and the selected issue's description, images and comments. |
| [**nu0ma/herdr-linear-board**](https://github.com/nu0ma/herdr-linear-board) | 1 | Shows your open Linear issues as a board of state columns in a Herdr app popup, with project and text filters. An Agent button on a card starts a coding agent in a new git worktree, with no Linear API key needed. |
| [**benbugraer/lineardr**](https://github.com/benbugraer/lineardr) | 0 | Adds a Herdr app panel for your assigned Linear issues, with search, state filters, details, comments, and issue creation and editing. An Agent button opens the linear-agent dialog to start an agent on the issue. |
| [**lucasprag/herdr-linear-panel**](https://github.com/lucasprag/herdr-linear-panel) | 0 | Lists Linear issues in a Herdr app side panel, grouped by status, with saved views written as short queries. Opens issues and changes their status, priority and assignee when your key allows. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-linear-issue-panels)**

### Herdr app GitHub, Jira and self-hosted issue panels

*22 projects. Panels that list issues and tickets from GitHub, Jira, Plane, OneDev and Kaneo and start an agent on one.*

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/herdr-issues**](https://github.com/jankeesvw/herdr-issues) | 18 | Adds a GitHub issues panel to the Herdr app for reading, commenting on, assigning, and closing issues. |
| [**greenflagged/herdr-forge**](https://github.com/greenflagged/herdr-forge) | 13 | Opens GitHub or GitLab project panels in the Herdr app and hands issues or merge requests to agents. |
| [**demirelio/herdr-fizzy**](https://github.com/demirelio/herdr-fizzy) | 2 | Embeds Fizzy boards, cards, and notifications in the Herdr app side panel through the fizzy CLI. Supports editing and moving cards across lanes and inserting or launching card references into coding agents. |
| [**sockiplastsmurfen/herdr-codebasehq**](https://github.com/sockiplastsmurfen/herdr-codebasehq) | 2 | Adds a Codebase HQ tickets panel and Kanban board to the Herdr app, matched automatically to the focused repository's git remote. Lets you search, filter, read, reply to, and create tickets or start coding agents on them. |
| [**hilmimuktitama/herdr-app-jira-peek**](https://github.com/hilmimuktitama/herdr-app-jira-peek) | 1 | Adds a Herdr app panel that watches the focused terminal for Jira issue keys and shows the matching issue beside it. Connects to Jira with the access you grant and ships docs, security policy and changelog. |
| [**mbaljeetsingh/herdr-tasks**](https://github.com/mbaljeetsingh/herdr-tasks) | 0 | Adds a Tasks panel beside Files and Changes in the Herdr app that lists your GitHub project board cards for the current repo. Starts a worktree and agent for a card and shows Claude and Codex plan usage in the status bar. |
| [**tuix-app/tuix · packages/herdr**](https://github.com/tuix-app/tuix/tree/main/packages/herdr) | 0 | Adds a Tuix button to the Herdr app tab bar that opens a panel of your Tuix issues for the current space's project. Starts coding agents to fix them and needs a Tuix account to sign in. |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-jira-and-self-hosted-issue-panels)**

### Herdr app spec, plan-file and ticket-file panels

*18 projects. Panels that read repository specs, plans and file-based tickets such as OpenSpec, Concord, kata and Wayfinder.*

| Project | Stars | What it does |
|---|--:|---|
| [**MomoChenisMe/speclink**](https://github.com/MomoChenisMe/speclink) | 32 | Adds a Speclink Herdr app panel and companion mods under integrations/herdr to track spec-driven changes, discussions, and review stamps beside your terminals. Launches coding agents on proposed changes in worktrees and triggers quality verification and archive workflows in one click. |
| [**yacoubb/herdr-app-mods**](https://github.com/yacoubb/herdr-app-mods) | 6 | Adds a Herdr app Wayfinder panel that graphs Markdown decision tickets and starts tickets in Claude Code tabs. |
| [**AshMcConnell/herdr-openspec**](https://github.com/AshMcConnell/herdr-openspec) | 5 | Shows OpenSpec changes and task lists in a Herdr app panel and lets users update tasks or archive changes. |
| [**CorrectRoadH/Concord · concord**](https://github.com/CorrectRoadH/Concord/tree/master/concord) | 0 | Adds a Herdr app panel for reading a project's Concord specs next to a coding agent, with the spec document list, Markdown body, linked tests and implementing code. |
| [**gadenbuie/herdr-mod-kata**](https://github.com/gadenbuie/herdr-mod-kata) | 0 | Shows the space's kata issues as a read-only tree in a Herdr app panel, with status, branch and text filters and a detail view. Adds a Kata button beside Files and Changes when the tab-host mod is installed. |
| [**josedugu/sdd-focused**](https://github.com/josedugu/sdd-focused) | 0 | Adds a Specs panel to the Herdr app for spec-driven development that lists the active project's Markdown spec files by status such as Pending and Paused. |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-spec-plan-file-and-ticket-file-panels)**

### Herdr app project task boards and to-do lists

*34 projects. Project task boards, per-agent to-do lists, beads panels and local task managers that track work and hand tasks to agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**mjanjic01/herdr-kelpie**](https://github.com/mjanjic01/herdr-kelpie) | 6 | Adds a kanban board to the Herdr app where teams of agents plan, build, review and test tasks across Backlog to Done columns for each repo or worktree. |
| [**softspike-io/kanbaa**](https://github.com/softspike-io/kanbaa) | 5 | Adds a Kanban task board to the Herdr app backed by plain Markdown files in a repository's to-do folder. Lets users move cards across five statuses and launch a coding agent in a new tab on a selected task. |
| [**imaknas/brunna · integrations/herdr**](https://github.com/imaknas/brunna/tree/main/integrations/herdr) | 2 | Adds a Herdr app panel for brunna, showing open questions and to-dos across projects, agent mail between projects, and scheduler health, with a toast when something new needs you. |
| [**duartecaldascardoso/caldas-stack**](https://github.com/duartecaldascardoso/caldas-stack) | 1 | Adds a keyboard-driven kanban board to the Herdr app, with each board a markdown file and cards that start agents and link pull requests. Includes snappy-diff for reviewing a branch or pull request and sending comments to an agent. |
| [**anakafeel/herdr-nightshift**](https://github.com/anakafeel/herdr-nightshift) | 1 | Adds a drag-and-drop Kanban queue mod to the Herdr app that dispatches up to N coding tasks concurrently in isolated git worktrees using chosen herdr-core agent templates. Supports chained task dependencies, execution timeouts, and optional auto-merge after review. |
| [**domasHka-mods/kanban**](https://github.com/domasHka-mods/kanban) | 1 | Adds a Kanban board mod for the Herdr app that reads and edits project Markdown backlogs in a tab, split, or overlay, with epic and task views and live file watching. Supports dragging cards across columns, editing task checklists in place, and launching coding agents from tasks; documentation is in Russian. |
| [**lealdacunha/herdr-md-tasks**](https://github.com/lealdacunha/herdr-md-tasks) | 1 | Lists every task from a Markdown vault in a vim-driven Herdr app dialog grouped by Overdue, Today, Upcoming, and Someday. Lets you toggle, schedule, or add tasks to today's daily note and open task lines in Neovim through `herdr-nvim`. |
| [**Srv-02/herdr-hermeskanban**](https://github.com/Srv-02/herdr-hermeskanban) | 1 | Embeds a live Kanban board for the Hermes agent running on the focused pane's machine inside a slim Herdr app panel. Lets users filter, move, comment on, unblock, and create Hermes tasks with notifications when tasks finish, fail, or need attention. |
| [**alex-roc/herdr-taskr**](https://github.com/alex-roc/herdr-taskr) | 0 | Adds a local task manager to the Herdr app that groups projects, repositories, tasks and the agents working on them. Lists what needs you first, such as an agent waiting or a finished task to review. |

**[All 34 projects →](catalog/03-herdr-app-mods.md#herdr-app-project-task-boards-and-to-do-lists)**

### Herdr app deployment, CI and monitoring panels

*10 projects. Panels for Vercel, Cloudflare, Supabase, n8n, PostHog and Sentry that show deployments, failed pipelines and live events.*

| Project | Stars | What it does |
|---|--:|---|
| [**SaifHarding/herdr-cloudflare**](https://github.com/SaifHarding/herdr-cloudflare) | 36 | Shows Cloudflare Pages and Workers deployment status in the Herdr app header and reports failed deployments. |
| [**SaifHarding/herdr-flowdeck**](https://github.com/SaifHarding/herdr-flowdeck) | 4 | Monitors n8n workflows from Herdr by drawing each workflow as a live graph with runs overlaid, grouping failures by cause and toasting on failure. Read-only, keeps keys in the system keychain, and includes a demo instance. |
| [**Applelo/herdr-pipelines**](https://github.com/Applelo/herdr-pipelines) | 0 | Adds a Pipelines button to the Herdr app status bar that turns red with a count when a pipeline fails. Opens a popup of GitLab, Bitbucket and GitHub pipelines per repo and deploy environment. |
| [**shoobah/herdr-sentry**](https://github.com/shoobah/herdr-sentry) | 0 | Opens a Herdr app popup of your Sentry issues with the latest exception, stack and tags of each. Resolves, archives or takes an issue and starts an agent on it. |
| [**antonyjaen/herdr-supabase-vercel-insights**](https://github.com/antonyjaen/herdr-supabase-vercel-insights) | 0 | Adds a Herdr app panel showing the Supabase databases and Vercel deployments of the current space's project, plus a tab with charts for a group of projects. |

**[All 10 projects →](catalog/03-herdr-app-mods.md#herdr-app-deployment-ci-and-monitoring-panels)**

### Herdr app container, database and cloud browsers

*17 projects. Read-only panels for Docker containers, Postgres, AWS, Coder workspaces, daemons and local dev environments.*

| Project | Stars | What it does |
|---|--:|---|
| [**iankressin/herdr-postgres-notebook**](https://github.com/iankressin/herdr-postgres-notebook) | 3 | Adds a PostgreSQL notebook browser mod to the Herdr app for organizing SQL queries in folders and viewing results as tables, column summaries, or 15 chart types. Connects to your local Claude Code or Codex CLI to write, fix, and edit queries in plain English. |
| [**iml885203/orbit · integrations/herdr-app**](https://github.com/iml885203/orbit/tree/main/integrations/herdr-app) | 2 | Controls local Orbit environments from the Herdr app, with services, logs, traces and SQL panels. Requires the Orbit CLI. |
| [**tedeling/herdr-postgres**](https://github.com/tedeling/herdr-postgres) | 2 | Adds a read-only Postgres browser tab to the Herdr app with databases, schemas, tables, the first 50 rows, and row search. A sidebar list opens the browser for a chosen database. |
| [**aviv-baruch/herdr-containers**](https://github.com/aviv-baruch/herdr-containers) | 1 | Adds a Containers panel to the Herdr app sidebar listing Docker containers on this machine, including dev containers. |
| [**gaspb/furet**](https://github.com/gaspb/furet) | 1 | Provides a lightweight Postgres and ClickHouse database explorer for Herdr app, standalone GPUI, and terminal CLI use. Auto-discovers Docker databases, opens remote connections read-only by default, manages tunnels, and exposes furet query to coding agents. |
| [**matthisk/herdr-sbx**](https://github.com/matthisk/herdr-sbx) | 1 | Adds two Herdr app mods for Docker Sandboxes (`sbx`): a Sandboxes sidebar panel with CPU, memory, and disk usage plus start, stop, and shell actions, and sandbox badges on the Agents panel. |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-container-database-and-cloud-browsers)**

### Herdr app task runners, simulators and device launchers

*9 projects. Panels that run build tasks, launch configurations, Android or iOS simulators and device flows.*

| Project | Stars | What it does |
|---|--:|---|
| [**wobsoriano/herdr-sim**](https://github.com/wobsoriano/herdr-sim) | 43 | Opens an interactive iOS simulator or Android emulator beside code and terminals in the Herdr app. |
| [**ernestjsf/herdr-devices**](https://github.com/ernestjsf/herdr-devices) | 8 | Adds a Herdr app side panel for iOS and Android devices and simulators, with device actions and Maestro flow runs. |
| [**zayser99/herdr-mods · launch**](https://github.com/zayser99/herdr-mods/tree/main/launch) | 2 | Adds a sidebar panel to the Herdr app that turns .vscode/launch.json configurations and tasks into play buttons. Each one runs in its own tab with restart and stop controls; the UI text is Spanish. |
| [**dev-gvs/herdr-android-run**](https://github.com/dev-gvs/herdr-android-run) | 0 | Runs the Android Studio style build, install and launch flow from Shift+F10 in an Android project, on a connected phone or emulator. Offers Wi-Fi pairing when no device is connected. |
| [**rgonek/Ciupaga**](https://github.com/rgonek/Ciupaga) | 0 | Finds tasks in Make, Just, Task, Mise, package.json, Composer and Deno files and runs them from a picker in the Herdr app. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-task-runners-simulators-and-device-launchers)**

### Herdr app dialogs for connecting spaces to other machines

*22 projects. Host pickers, SFTP browsers, Wake-on-LAN, WSL and Tailcat dialogs for connecting Herdr app spaces to other machines.*

| Project | Stars | What it does |
|---|--:|---|
| [**thebends2k/herdr-ssh-hosts**](https://github.com/thebends2k/herdr-ssh-hosts) | 5 | Adds a searchable SSH host picker and two-pane SFTP browser to the Herdr app sidebar. |
| [**bugrax/herdr-roam**](https://github.com/bugrax/herdr-roam) | 2 | Migrates a live Herdr app space and its Claude Code or Antigravity CLI sessions to another connected machine. Pauses agents cleanly between turns, rewrites session paths, recreates tabs and folders, and rolls back automatically on failure. |
| [**plopoyop/herdr-wake-on-lan**](https://github.com/plopoyop/herdr-wake-on-lan) | 1 | Lists the remote machines from hc machine ls in the Herdr app and sends a Wake-on-LAN magic packet to ones that stop answering. Offers the same wake action in a toast. |
| [**MayouiY/herdr-ssh-sidebar**](https://github.com/MayouiY/herdr-ssh-sidebar) | 1 | Lists all open `ssh`, `autossh`, and custom-wrapper sessions across machines in a Herdr app sidebar panel, sorted by recent use. Includes a read-only `herdr-ssh` CLI so coding agents can find and read open SSH terminal output. |
| [**brig-sh/herdr-brig-mod**](https://github.com/brig-sh/herdr-brig-mod) | 1 | Adds New Brig sandbox and Remove Brig sandbox dialogs to the Herdr app to run coding agents inside isolated Brig microVMs on macOS or Linux. Boots each microVM, registers it as a herdr-core machine, mounts the project folder, and opens a Herdr space on it. |
| [**ecylmz/herdr-hosts**](https://github.com/ecylmz/herdr-hosts) | 1 | Opens a hierarchical SSH host picker in the Herdr app from ~/.ssh/config with saved folders, notes, and one-click host spaces. |
| [**mrolafsson/herdr-teleport**](https://github.com/mrolafsson/herdr-teleport) | 0 | Moves a coding agent to another machine from the Herdr app in one key, carrying its conversation, branch and uncommitted work. The agent continues there with its context intact. |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-for-connecting-spaces-to-other-machines)**

### Herdr app panels for design, API and developer tools

*14 projects. Panels for single developer tools such as an API client, Figma viewer, LaTeX builder, dependency tree and skill sync.*

| Project | Stars | What it does |
|---|--:|---|
| [**runkids/figlens · herdr**](https://github.com/runkids/figlens/tree/main/herdr) | 31 | Adds a figlens layout and panel for viewing local Figma designs and handing screens to agents in the Herdr app. |
| [**greenflagged/herdr-greenflagged**](https://github.com/greenflagged/herdr-greenflagged) | 10 | Displays project dependency trees in the Herdr app and optionally marks npm dependencies with Greenflagged review verdicts. |
| [**boraeresici/security-audit-kit**](https://github.com/boraeresici/security-audit-kit) | 2 | Adds a Herdr app side panel for viewing local security scan results across secrets, SAST, dependency CVEs, IaC, and containers. Runs pinned repository scans and sends findings to coding agents such as Claude Code and Codex for triage. |
| [**Squantomas/herdr-macos-automation**](https://github.com/Squantomas/herdr-macos-automation) | 2 | Adds an Automations section to the Herdr app sidebar for viewing, running, pausing, and editing scheduled macOS launchd jobs. Uses Claude Code to summarize existing jobs or generate new scripts and launchd plists. |
| [**lucasprag/herdr-automate-everything · app**](https://github.com/lucasprag/herdr-automate-everything/tree/main/app) | 1 | Adds a side panel listing scheduled automations that run a shell script or a coding agent on a cron schedule. Lets you run, pause, edit or delete each one and browse run history. |
| [**paperbenni/herdr-latex**](https://github.com/paperbenni/herdr-latex) | 1 | Compiles LaTeX on the selected local or remote machine from a Herdr app toolbar button. Downloads the PDF and opens it in your local viewer, refreshing it when the project rebuilds. |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-panels-for-design-api-and-developer-tools)**

### Herdr app skills, MCP and agent config panels

*11 projects. Side panels and modals for browsing, editing, auditing, and syncing coding-agent skills, MCP servers, templates, and provider configurations.*

| Project | Stars | What it does |
|---|--:|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,516 | Adds a Herdr app layout with a skillshare panel for viewing, auditing and syncing skills, agents, MCP servers, plugins and hooks. |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,464 | Adds a SkillsGate toggle and side panel to the Herdr app for browsing, installing, editing, and managing AI coding-agent skills from skills.sh. Works across 20+ agent tools locally and on SSH-connected Herdr machines. |
| [**yourconscience/tackroom**](https://github.com/yourconscience/tackroom) | 9 | Adds a Herdr app side panel for tackroom, which syncs skills, rules, MCP servers, hooks, and agent roles across 16 coding-agent harnesses with commit pinning, security audits, and a 72-hour cooldown. Shows sync state, pinned sources, and scheduled jobs with controls to sync or toggle harnesses and crons. |
| [**o101k/herdr-hc-templates**](https://github.com/o101k/herdr-hc-templates) | 1 | Adds a Templates button and side panel to the Herdr app for listing, editing, duplicating, removing, and running herdr-core (hc) agent templates. Opens template files in $EDITOR and edits symlink targets cleanly when templates are managed by skillshare. |
| [**AlexJoom/herdr-skills-manager**](https://github.com/AlexJoom/herdr-skills-manager) | 0 | Adds a Herdr app dialog to pin routine skills, check whether each skill has run in the current project using Claude Code transcripts, and send missing skills to an agent in one click. Also browses all installed project, personal, and plugin skills. |

**[All 11 projects →](catalog/03-herdr-app-mods.md#herdr-app-skills-mcp-and-agent-config-panels)**

### Herdr app listening-port viewers

*9 projects. Sidebar chips and panels that list the TCP ports your spaces and the machine are listening on, with the owning process, and open or free them.*

| Project | Stars | What it does |
|---|--:|---|
| [**sherlockliu/herdr-berth**](https://github.com/sherlockliu/herdr-berth) | 2 | Lists every listening TCP port on the machine in the Herdr app with the process, project and Docker container that holds it. |
| [**teknologist/herdr-space-ports**](https://github.com/teknologist/herdr-space-ports) | 1 | Shows the listening TCP ports under each space in the Herdr app sidebar. Click a port to open it or forward it over SSH from another machine. |
| [**unickhow/herdr-port-manager**](https://github.com/unickhow/herdr-port-manager) | 1 | Adds a right-side Herdr app panel that lists every listening port on the machine and the process holding it. Lets you stop one process or several at once. |
| [**djf1982/herdr-port-chips**](https://github.com/djf1982/herdr-port-chips) | 0 | Shows each space's and agent's live ports as clickable links in the Herdr app sidebar, for testing several worktrees at once. |
| [**liltom-eth/herdr-port-forward**](https://github.com/liltom-eth/herdr-port-forward) | 0 | Forwards ports opened in remote SSH terminals in the Herdr app automatically, matching VS Code and Cursor behavior. Adds a status-row Ports panel listing each port, forwarded address, running process, origin, manual add, and close controls. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-listening-port-viewers)**

### Herdr app now-playing bars and media players

*9 projects. Players and now-playing bars for Spotify, Apple Music, YouTube and local files inside the Herdr app window.*

| Project | Stars | What it does |
|---|--:|---|
| [**craigday/retrowave-herdr**](https://github.com/craigday/retrowave-herdr) | 1 | Displays the RetroWave macOS LED audio spectrum analyzer live inside a Herdr app layout block or floating window. |
| [**alfonsoHR98/herdr-apple-music**](https://github.com/alfonsoHR98/herdr-apple-music) | 0 | Shows the macOS Music now-playing bar with playback buttons at the foot of the Herdr app sidebar. Searches the local library or the Apple Music catalog. |
| [**dogebonker/herdr-player**](https://github.com/dogebonker/herdr-player) | 0 | Opens a floating music player in the Herdr app that plays YouTube links, Spotify links and local files. It wears classic Winamp .wsz skins from a built-in store. |
| [**slashpot/herdr-mods**](https://github.com/slashpot/herdr-mods) | 0 | Adds a music remote to the bottom of the Herdr app sidebar showing what Apple Music, Spotify, Podcasts or a browser tab is playing, with playback buttons. Runs on macOS and Windows 11. |
| [**a88as/herdify**](https://github.com/a88as/herdify) | 0 | Adds a Spotify player to the Herdr app with cover art, playback controls, seek and volume bars. Docks in the sidebar or status bar area, or floats; macOS only. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-now-playing-bars-and-media-players)**

### Herdr app games, timers and break-time extras

*15 projects. Small in-window games, lessons, timers and feeds to use while agents work.*

| Project | Stars | What it does |
|---|--:|---|
| [**Ghamza-Jd/herdr-lichess**](https://github.com/Ghamza-Jd/herdr-lichess) | 3 | Adds a Lichess side panel to the Herdr app for puzzles, live games, and playing opponents or the computer. |
| [**adamentwistle/herdr-crawlspace**](https://github.com/adamentwistle/herdr-crawlspace) | 2 | Opens a first-person shooter in a dialog over the Herdr app window to play while agents work, with three levels and a boss. |
| [**adamentwistle/herdr-jumpy-critter**](https://github.com/adamentwistle/herdr-jumpy-critter) | 2 | Opens a one-button flappy-style game in a dialog over the Herdr app window to play while agents work. |
| [**jsainthilaire/herdr-pomodoro**](https://github.com/jsainthilaire/herdr-pomodoro) | 2 | Adds a pomodoro timer chip to the tab bar that, after a break, reports which agents are waiting on you and which finished. |
| [**ryanthedev/herdr-time**](https://github.com/ryanthedev/herdr-time) | 2 | Adds a customizable clock, countdown timers, stopwatches, and one-off or repeating reminders to the Herdr app status bar. Includes animated timer icons, a full reminder list popover, and flashing banners when reminders ring. |
| [**dmazlum/herdr-feed**](https://github.com/dmazlum/herdr-feed) | 1 | Opens a Herdr app pane beside the working agent that rotates short tech cards such as news, tips, releases and videos, and closes when the agent finishes. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-games-timers-and-break-time-extras)**

### Herdr app mail, calendar, chat and watchlist panels

*13 projects. Panels for everyday life beside the terminal, such as mail, calendar, Mattermost, stock watchlists and time tracking.*

| Project | Stars | What it does |
|---|--:|---|
| [**fatwang2/Pulse · herdr**](https://github.com/fatwang2/Pulse/tree/main/herdr) | 127 | Adds a stock and crypto watchlist mod and a matching Herdr app layout with a docked price panel. |
| [**jordan13p/wickline**](https://github.com/jordan13p/wickline) | 3 | Displays a stock and crypto watchlist with prices, charts, and freshness indicators in a Herdr app pane. |
| [**dotoridot/paper-trade**](https://github.com/dotoridot/paper-trade) | 3 | Adds a Korean stock paper-trading panel to the Herdr app with live KOSPI and KOSDAQ quotes, candle charts, order books, and virtual order execution. Uses Claude Code to interview you for an investor profile, build a portfolio plan, and explain automated or manual trades. |
| [**dev-gvs/herdr-mattermost**](https://github.com/dev-gvs/herdr-mattermost) | 1 | Puts Mattermost channels, threads, reactions, and unread counts in a Herdr app panel beside your terminals. |
| [**blastin-dev/clocktopus-cli · apps/cli/herdr**](https://github.com/blastin-dev/clocktopus-cli/tree/main/apps/cli/herdr) | 1 | Adds a Clocktopus button and task panel to the default Herdr app window, showing project tasks and the agents working on them, with actions to open a worktree for a branch. |

**[All 13 projects →](catalog/03-herdr-app-mods.md#herdr-app-mail-calendar-chat-and-watchlist-panels)**

### Herdr app mod managers, updaters and launchers

*17 projects. Tools that list, enable, install, update, group and open the Herdr app mods you have installed.*

| Project | Stars | What it does |
|---|--:|---|
| [**wapenshaw/herdr-customize**](https://github.com/wapenshaw/herdr-customize) | 10 | Edits settings and keybindings for Herdr TUI and the Herdr app, with theme and extension management. |
| [**jslowack/herdr-ranch**](https://github.com/jslowack/herdr-ranch) | 3 | Adds a button to the Herdr app tab bar for every installed mod that declares one, with mods for GitHub issues, pull requests and reviews. |
| [**s16777216/herdr-mod-manager**](https://github.com/s16777216/herdr-mod-manager) | 3 | Adds the mod-manager overlay and companion mods-nav-btn sidebar button to search, toggle, duplicate, and isolate Herdr app mods between mods and mods-disabled folders. Hot-swaps mods directly into active layout slots without editing JSON files. |
| [**adamentwistle/herdr-mod-toggles**](https://github.com/adamentwistle/herdr-mod-toggles) | 2 | Adds a top-bar dropdown listing the mods you can open, marking open ones and opening or closing one with a click. |
| [**gadenbuie/herdr-mod-tab-host**](https://github.com/gadenbuie/herdr-mod-tab-host) | 2 | Adds a shared tab-bar section to the Herdr app where each contributing mod gets its own button that opens its tab in the side panel. Avoids editing the layout for every new mod. |
| [**manastalukdar/herdr-pkg**](https://github.com/manastalukdar/herdr-pkg) | 2 | Installs, updates and removes Herdr app mods and layouts, recording where each came from and the commit you have. Adopts mods you installed earlier and keeps your own edits when updating. |

**[All 17 projects →](catalog/03-herdr-app-mods.md#herdr-app-mod-managers-updaters-and-launchers)**

---

## 4. Agent status, MCP and notifications

*62 projects in 6 subcategories. Status reporters, MCP servers, chat bridges and alerts that connect agents to herdr-core.* Full list: [catalog/04-status-mcp-and-notifications.md](catalog/04-status-mcp-and-notifications.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4).

**Top 12 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Monitors and steers Herdr agents by voice from an iPhone app or a Herdr app layout and panel. |
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 24 | Reports DeepSeek Harness agent state to herdr-core via OSC 7501 and displays sessions in a Herdr app panel. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Includes the bub-herdr plugin in the Bub contrib monorepo to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Adds a stable MCP and OAuth bridge for remote web planners to inspect and control local Herdr workspaces. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks Spanish status announcements on CPU using Kyutai Pocket TTS and Phonon when agents finish or wait for input, with both a Herdr TUI plugin and a Herdr app status-bar mod. Supports remote audio over SSH without reading message contents aloud. |
| [**decocms/chat**](https://github.com/decocms/chat) | 10 | Connects Herdr and herdr-core (hc) workspaces to deco.chat collaborative agent rooms through a CLI runner and setup script. Opens a Claude Code or Codex workspace per enabled room and jumps to matching workspaces from room links. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Bridges DeepSeek Harness desktop and web sessions into herdr-core as hc terminals with live status updates. Lets agents start, read, and reply to DSH sessions via hc while syncing approval prompts between both interfaces. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Adds Claude Code MCP tools for managing agents and terminals across Herdr TUI and herdr-core, including remote hosts and session history. |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 4 | Bridges a running DeepSeek Harness (dsh) web session to herdr-core and other OSC 7501 supervisors with live lifecycle records. Allows operators to steer turns, inspect status, and approve or reject permission requests from the terminal. |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 3 | Connects ChatGPT, Claude, or any MCP client to the coding agents running in Herdr through the PeerBand relay. Ships the peerband CLI and a Herdr plugin; the relay is a hosted service. |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo Dev CLI sessions and reports them as live agents in Herdr. |
| [**gillesdandrea/bob-shim**](https://github.com/gillesdandrea/bob-shim) | 3 | Reports IBM Bob idle, working, blocked, and done states to herdr-core and the Herdr app through OSC 7501 hooks and a command shim. Adds IBM Bob to the Start an agent menu and supports session resume after restarts. |

### MCP and ACP bridges for AI clients

*8 projects. Expose Herdr panes, workspaces, and agent sessions to ChatGPT, Claude Desktop, and other MCP or ACP clients.*

| Project | Stars | What it does |
|---|--:|---|
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Adds a stable MCP and OAuth bridge for remote web planners to inspect and control local Herdr workspaces. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Adds Claude Code MCP tools for managing agents and terminals across Herdr TUI and herdr-core, including remote hosts and session history. |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 3 | Connects ChatGPT, Claude, or any MCP client to the coding agents running in Herdr through the PeerBand relay. Ships the peerband CLI and a Herdr plugin; the relay is a hosted service. |
| [**nytafar/herdr-spawn**](https://github.com/nytafar/herdr-spawn) | 1 | Exposes an MCP tool that starts coding agents on your machines from a chat prompt, with a Claude Code Remote Control link when available. |

**[All 8 projects →](catalog/04-status-mcp-and-notifications.md#mcp-and-acp-bridges-for-ai-clients)**

### Bridges to other terminals and agent platforms

*14 projects. Connect Herdr workspaces and agents with tmux, Rex, Tern, and external agent platforms.*

| Project | Stars | What it does |
|---|--:|---|
| [**decocms/chat**](https://github.com/decocms/chat) | 10 | Connects Herdr and herdr-core (hc) workspaces to deco.chat collaborative agent rooms through a CLI runner and setup script. Opens a Claude Code or Codex workspace per enabled room and jumps to matching workspaces from room links. |
| [**DarkoKuzmanovic/tern-herd**](https://github.com/DarkoKuzmanovic/tern-herd) | 2 | Adds a Luau plugin for the Tern terminal to watch and steer herdr-core terminals and coding agents in a parent-child tree. Includes status filters, an activity inbox, read-only watch viewers, and confirmed send or interrupt actions. |
| [**yjsoon/herdrex-bridge**](https://github.com/yjsoon/herdrex-bridge) | 2 | Exposes live herdr-core (hc) terminals as windows inside a Rex session so Herdr agents can be watched and controlled from any Rex client. Includes observe-only mode, single-pass sync, and a systemd user service. |
| [**M1racleShih/herdr-agent-bridge**](https://github.com/M1racleShih/herdr-agent-bridge) | 1 | Bridges personal agents such as Hermes Agent and Grok Bot to Pi and Codex CLI sessions running inside `herdr-core` terminals. Dispatches follow-up rounds in the same session, verifies worktree diffs and test exit codes, and lets users take over the live TUI at any time. |
| [**jnotsknab/muxswarm-herdr-integrations**](https://github.com/jnotsknab/muxswarm-herdr-integrations) | 1 | Connects Mux-Swarm sessions with the Herdr app and herdr-core (hc) through status hooks, hc templates, agent tools, and /herdr commands. Bundles Graph, Board, Wall, Zen, and Ops layouts along with muxbar, agents-mux, and mux-follow Herdr app mods to inspect and steer subagents and followed files. |
| [**yycholla/herdr-rex-bridge**](https://github.com/yycholla/herdr-rex-bridge) | 0 | Adds a Rex section to the Herdr app sidebar and a bridge that opens Rex sessions, windows and terminals as Herdr spaces, tabs and panes. Shows connection state per server and creates spaces from the sidebar. |

**[All 14 projects →](catalog/04-status-mcp-and-notifications.md#bridges-to-other-terminals-and-agent-platforms)**

### Agent status reporters and telemetry exporters

*22 projects. Report coding-agent lifecycle states via OSC 7501 or socket APIs and export workspace activity feeds.*

| Project | Stars | What it does |
|---|--:|---|
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 24 | Reports DeepSeek Harness agent state to herdr-core via OSC 7501 and displays sessions in a Herdr app panel. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Includes the bub-herdr plugin in the Bub contrib monorepo to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Bridges DeepSeek Harness desktop and web sessions into herdr-core as hc terminals with live status updates. Lets agents start, read, and reply to DSH sessions via hc while syncing approval prompts between both interfaces. |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 4 | Bridges a running DeepSeek Harness (dsh) web session to herdr-core and other OSC 7501 supervisors with live lifecycle records. Allows operators to steer turns, inspect status, and approve or reject permission requests from the terminal. |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo Dev CLI sessions and reports them as live agents in Herdr. |
| [**gillesdandrea/bob-shim**](https://github.com/gillesdandrea/bob-shim) | 3 | Reports IBM Bob idle, working, blocked, and done states to herdr-core and the Herdr app through OSC 7501 hooks and a command shim. Adds IBM Bob to the Start an agent menu and supports session resume after restarts. |
| [**jakobbeyer/herdr-kharka**](https://github.com/jakobbeyer/herdr-kharka) | 2 | Writes what a machine's Herdr runs into kharka on every change by following Herdr's event stream. Lets any tool read agents from all machines through a local replica. |

**[All 22 projects →](catalog/04-status-mcp-and-notifications.md#agent-status-reporters-and-telemetry-exporters)**

### Chat bots, messaging bridges and webhook alerts

*9 projects. Send agent alerts over webhooks or push channels and run two-way prompt or approval threads in Slack, Discord, Telegram, Zulip, and Raft.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Sends Telegram alerts when agents finish or need input and routes replies back to Herdr TUI or herdr-core agents. |
| [**yatping/herdr-push**](https://github.com/yatping/herdr-push) | 2 | Sends Telegram, Discord, Slack, ntfy, Bark or webhook alerts when a Herdr app or Herdr TUI agent is blocked, done or in error. Lets you answer from Telegram with buttons for the agent's numbered choices or by replying. |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Sends Telegram, Discord, or Slack alerts when Herdr TUI agents become idle, blocked, or done, with per-status filters. |
| [**THL-AI/herdr-link**](https://github.com/THL-AI/herdr-link) | 1 | Mirrors Herdr spaces and tabs into Discord or Telegram threads so you can read agent replies, answer questions, and approve or deny permission prompts from your phone. Includes a Herdr app bar mod to toggle desk or away push modes and a JSON-RPC adapter protocol for other chat apps. |
| [**paper3300/herdr-slackbot**](https://github.com/paper3300/herdr-slackbot) | 0 | Sends Slack DMs when Claude Code or Codex agents in the Herdr app or Herdr TUI finish, with buttons to answer permission prompts. Lets you send prompts to agents from Slack. |

**[All 9 projects →](catalog/04-status-mcp-and-notifications.md#chat-bots-messaging-bridges-and-webhook-alerts)**

### Voice control, dictation and audio alerts

*5 projects. Steer agents by voice, dictate into panes, and play spoken summaries or sound effects on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Monitors and steers Herdr agents by voice from an iPhone app or a Herdr app layout and panel. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks Spanish status announcements on CPU using Kyutai Pocket TTS and Phonon when agents finish or wait for input, with both a Herdr TUI plugin and a Herdr app status-bar mod. Supports remote audio over SSH without reading message contents aloud. |
| [**shanev/herdr-voice**](https://github.com/shanev/herdr-voice) | 1 | Lets you start, ask about, and stop Herdr agents by voice through Hermes or the Vux agent. Ships skills for the Herdr TUI and herdr-core plus a desk-alerts plugin. |

**[All 5 projects →](catalog/04-status-mcp-and-notifications.md#voice-control-dictation-and-audio-alerts)**

### Remote access and SSH helpers

*4 projects. Share Herdr sessions across machines over SSH, Tailscale, and QUIC and forward remote links locally.*

| Project | Stars | What it does |
|---|--:|---|
| [**jeffarese/herdr-remote-open**](https://github.com/jeffarese/herdr-remote-open) | 1 | Forwards localhost ports and sign-in callbacks over SSH so links, dev servers, and OAuth logins triggered on remote Herdr machines open on your local Mac. Displays remote images, Markdown files, and terminal-printed screenshots in a floating Herdr app viewer. |
| [**Syndim/herdr-devtunnel**](https://github.com/Syndim/herdr-devtunnel) | 1 | Connects remote herdr-core instances over owner-only private Microsoft Dev Tunnels without SSH. Bridges a server hc session to loopback and registers it as a Herdr machine on the client. |
| [**TolemyW/bash-screen**](https://github.com/TolemyW/bash-screen) | 0 | Lets an agent operate GUI apps on a remote Linux host over SSH, with a live preview pane in Herdr. Reads the accessibility tree and falls back to screenshots. |

**[All 4 projects →](catalog/04-status-mcp-and-notifications.md#remote-access-and-ssh-helpers)**

---

## 5. Worktrees, sessions, editors and terminal

*88 projects in 13 subcategories. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.* Full list: [catalog/05-worktrees-sessions-and-editors.md](catalog/05-worktrees-sessions-and-editors.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5).

**Top 14 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Reviews code diffs, files, and plans in a terminal UI with inline line annotations that pipe back to coding agents. Ships Claude Code, Codex, OpenCode, and Pi plugins that launch revdiff as a Herdr TUI tab or split or a Herdr app overlay. |
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 397 | Opens a persistent Neovim sidebar in Herdr with file search and annotations that can be sent to agents. |
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 308 | Updates Herdr tab titles automatically based on active workspace tasks to keep development contexts organized. |
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Shows agent activity in the Herdr TUI sidebar, grouping workspaces and worktrees and highlighting waiting or stale sessions. |
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors branches, worktrees, diffs, stashes, and commits across multiple Git repositories from a terminal dashboard and VS Code extension. Detects live Herdr TUI, Herdr app, and herdr-core agent sessions and opens or focuses their panes and tabs. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Ports vim-tmux-navigator behavior to Herdr. Direction keys move within Vim or Neovim until an edge is reached, then shift focus to the adjacent Herdr pane based on the pane's foreground process. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Shows agent review and approval prompts in the terminal and reports attention status to the Herdr app through OSC 7501. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Uses a lightweight LLM to derive short workspace and tab names from pane activity, replacing generic numbers or directory labels with current task summaries. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Shows which Herdr agents need attention and lets users jump to panes or start agents. |
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Finds visible file paths and web links on the terminal screen, lets the user select one with fuzzy search, and opens it in a separate split without disturbing the main pane. |
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Shows context meters and provider rate limits for agents running in Herdr. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Reviews Git status and diffs, edits files in Neovim, stages or discards hunks, and commits from a Herdr panel. |
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | Launches and switches between Herdr project workspaces using a sesh-style fuzzy directory picker. |
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr workspaces into Rex with their tabs, splits, folders, and agent conversations. |

### Neovim, Vim and terminal-editor setups

*6 projects. Plugins, pane navigators and terminal setups that connect Vim or Neovim with Herdr panes and agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 397 | Opens a persistent Neovim sidebar in Herdr with file search and annotations that can be sent to agents. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Ports vim-tmux-navigator behavior to Herdr. Direction keys move within Vim or Neovim until an edge is reached, then shift focus to the adjacent Herdr pane based on the pane's foreground process. |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 34 | Runs a background Neovim daemon whose splits, focusable floats, and tab pages open as real terminal panes across Herdr TUI, the Herdr app, Rex, tmux, and Zellij. Shares buffers, registers, undo history, and language servers across attached terminals. |
| [**takagiy/herdr-core.nvim**](https://github.com/takagiy/herdr-core.nvim) | 1 | Runs a Neovim-based TUI client for herdr-core that organizes terminal and coding-agent sessions into repository spaces with live status icons, OS notifications, and automatic cwd syncing. Restores terminal layouts across Neovim restarts and resumes agent conversations for Claude Code, Codex, Pi, OpenCode, and other CLIs. |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#neovim-vim-and-terminal-editor-setups)**

### VS Code, Emacs, Obsidian and prompt-editor bridges

*5 projects. Extensions and external editor apps that control Herdr spaces, agents and prompts from outside the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 4 | Adds a three-pane Herdr workbench inside Emacs with a spaces and agents sidebar, an embedded Herdr terminal, and a toggleable Overview, Changes, and Files drawer. Supports directional window navigation, fuzzy jumping to attention-needing agents, and ghostel, vterm, or eat backends. |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Edits prompts in a Linux desktop app and sends them to terminal agents running in Herdr, tmux, or Orca. |
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 2 | Opens Herdr TUI or herdr-core agents as live terminal tabs in Obsidian and renders Claude Code sessions in a native view. |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#vs-code-emacs-obsidian-and-prompt-editor-bridges)**

### Workspace pickers, launchers and session managers

*10 projects. Searchable pickers, declarative config launchers, and cross-multiplexer managers for opening and jumping between Herdr workspaces and sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | Launches and switches between Herdr project workspaces using a sesh-style fuzzy directory picker. |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 24 | Displays sessions and coding agents across tmux, Zellij, and Herdr in a zero-dependency Python sidebar and fullscreen dashboard. Supports live previews, one-key jumping, and creating, renaming, or killing sessions. |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 17 | Searches live workspace metadata, pane output, and optional archived conversations across the Herdr TUI and app, then jumps to or resumes a match. |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Discovers VS Code tasks and project commands such as npm and Cargo scripts and launches them in Herdr TUI tabs or panes. |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Launches tmuxinator-style project configurations into tmux sessions, Herdr TUI workspaces, or Herdr desktop spaces. |

**[All 10 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-pickers-launchers-and-session-managers)**

### Workspace restore, agent resume and session forks

*14 projects. Tools that save and restore Herdr layouts, hibernate or auto-resume idle agents, and fork conversations into new panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr workspaces into Rex with their tabs, splits, folders, and agent conversations. |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 12 | Saves the programs, working directories, layouts and agent conversations in your panes, then relaunches them after a Herdr restart from retained snapshots or reusable named workspaces. Runs as a Herdr TUI plugin and as a Herdr app mod with a dialog for saving and relaunching. |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free memory and resumes them in the same Herdr TUI pane. |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Saves Herdr workspace layouts and commands for later restoration through an fzf picker. |
| [**hmu332233/herdr-agent-restart**](https://github.com/hmu332233/herdr-agent-restart) | 3 | Restarts an idle Claude Code, Codex, Grok, or AGY agent in the same Herdr pane and resumes its session. |
| [**emiwltz/pi-personal**](https://github.com/emiwltz/pi-personal) | 3 | Runs a persistent personal Pi coding agent inside herdr-core that restarts automatically after crashes or reboots and is managed through the pp terminal menu. Lets you steer runs, switch models, and exchange files over a built-in Telegram channel. |

**[All 14 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-restore-agent-resume-and-session-forks)**

### Multi-plugin bundles, icons and themes

*4 projects. Multi-plugin repositories, color themes, and shareable program icon packs for Herdr workspaces and agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Collects Herdr TUI plugins for agent inboxes, command palettes, Git views, project running and zen mode. |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Adds Flexoki light and dark themes to Herdr TUI, including an automatic appearance option. |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Bundles bash plugins for guiding many agents: an agent inbox, issue dispatch, fleet board, landing review, second opinion, stuck detector, and worktree cleanup. Includes Herdr app mods and a hub popup with live counts. |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#multi-plugin-bundles-icons-and-themes)**

### Git worktree and multi-repo workspace tools

*5 projects. Helpers that spin up Git worktrees or multi-repo universes as ready-to-run Herdr workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Installs a global git post-checkout hook and companion Herdr app panel to copy ignored files like .env and run per-repository setup commands on every new worktree. |
| [**bfreed/herdr-corral**](https://github.com/bfreed/herdr-corral) | 1 | Creates Git worktrees with environment files, dependencies, and Herdr TUI tabs for agents and development servers. |
| [**cirdes/herdr-reviewq**](https://github.com/cirdes/herdr-reviewq) | 1 | Creates a git worktree and Herdr workspace for each GitHub pull request that requests your review, runs the repo setup commands and removes the worktree after the PR leaves your queue. Adds a Herdr TUI panel with pending reviews, worktree state and CI; panel text is in Portuguese. |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#git-worktree-and-multi-repo-workspace-tools)**

### Live diff reviewers and turn checkpoints

*4 projects. In-pane diff viewers and checkpoint tools for reviewing and annotating agent edits turn by turn.*

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Reviews code diffs, files, and plans in a terminal UI with inline line annotations that pipe back to coding agents. Ships Claude Code, Codex, OpenCode, and Pi plugins that launch revdiff as a Herdr TUI tab or split or a Herdr app overlay. |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Shows changes from each agent turn for incremental diff review in Herdr TUI. |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Creates Hunk review checkpoints at Herdr agent turn boundaries so users can review changes since the previous turn. |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#live-diff-reviewers-and-turn-checkpoints)**

### Git status, pull request and issue panels

*7 projects. Source-control dashboards, PR badges and repository issue boards embedded in Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors branches, worktrees, diffs, stashes, and commits across multiple Git repositories from a terminal dashboard and VS Code extension. Detects live Herdr TUI, Herdr app, and herdr-core agent sessions and opens or focuses their panes and tabs. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Reviews Git status and diffs, edits files in Neovim, stages or discards hunks, and commits from a Herdr panel. |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists the open pull requests and issues of the current repo in a Herdr side pane, with review state, checks, and labels. Works with GitHub, GitLab, and self-hosted instances. |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks each Claude Code or Codex pane in Herdr with the pull requests its session touched as open, merged or closed icons. Adds a Changes panel and a workspace, worktree and session tree. |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#git-status-pull-request-and-issue-panels)**

### File managers, link openers and in-pane previews

*7 projects. Browse files, extract paths and links, capture rendered replies, and preview Markdown, diagrams, or web pages in split panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Finds visible file paths and web links on the terminal screen, lets the user select one with fuzzy search, and opens it in a separate split without disturbing the main pane. |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 50 | Opens browser previews beside coding agents in Herdr and shares console errors, network requests, screenshots, and selected page content. |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 8 | Extracts file paths and URLs from recent pane output and Claude Code transcripts, then presents them in a fuzzy finder for quick opening. |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Shows live Mermaid diagram previews for Claude Code and Codex output inside Herdr. |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#file-managers-link-openers-and-in-pane-previews)**

### Pane navigation, tiled overviews and keybinding helpers

*4 projects. Utilities for moving across panes, tiling live agent grids and learning Herdr shortcuts.*

| Project | Stars | What it does |
|---|--:|---|
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Coaches Herdr app keyboard shortcuts by toasting the missed hotkey whenever you navigate spaces, tabs, or panes with the mouse. Tracks key-versus-mouse counts, ranks shortcuts to learn, and lets you bind unused actions from one panel. |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | Navigates across Herdr panes, tabs, and workspaces with fast keyboard jump shortcuts. |
| [**CodeForBreakfast/herdr-pane-links**](https://github.com/CodeForBreakfast/herdr-pane-links) | 0 | Focuses a Herdr TUI pane when you Ctrl-click a herdr.invalid pane link. Lets an agent hand you a link to its own pane instead of written directions. |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#pane-navigation-tiled-overviews-and-keybinding-helpers)**

### Sidebar agent grouping, attention and approval overlays

*9 projects. Sidebar trees, fleet overlays, and prompt monitors that group agents by project and surface waiting, blocked, or approval-needed sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Shows agent activity in the Herdr TUI sidebar, grouping workspaces and worktrees and highlighting waiting or stale sessions. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Shows agent review and approval prompts in the terminal and reports attention status to the Herdr app through OSC 7501. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Shows which Herdr agents need attention and lets users jump to panes or start agents. |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Adds a live sidebar progress for slow shell commands, not just coding agents. |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Shows Claude Code and Codex session graphs and a fleet view for Herdr TUI agents. |

**[All 9 projects →](catalog/05-worktrees-sessions-and-editors.md#sidebar-agent-grouping-attention-and-approval-overlays)**

### Automatic tab and workspace namers

*6 projects. Tools that rename Herdr tabs and workspaces from AI summaries or active agent session titles.*

| Project | Stars | What it does |
|---|--:|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 308 | Updates Herdr tab titles automatically based on active workspace tasks to keep development contexts organized. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Uses a lightweight LLM to derive short workspace and tab names from pane activity, replacing generic numbers or directory labels with current task summaries. |
| [**zee-sh/herdr-auto-rename**](https://github.com/zee-sh/herdr-auto-rename) | 0 | Names Herdr tabs and pane borders after each agent's session name, live, including Claude Code's /rename. Includes Herdr app mods. |
| [**cokekitten/pi-recap**](https://github.com/cokekitten/pi-recap) | 0 | Summarizes recent activity and can synchronize session titles with Herdr or tmux. |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#automatic-tab-and-workspace-namers)**

### Quota, context and system resource monitors

*7 projects. Sidebar meters, status bars, and telemetry panes tracking provider rate limits, context usage, and machine CPU or memory.*

| Project | Stars | What it does |
|---|--:|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Shows context meters and provider rate limits for agents running in Herdr. |
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 34 | Shows Linux CPU and memory use per Herdr workspace relative to total capacity. |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 1 | Adds one sidebar row per Claude Code, Codex, or Antigravity CLI agent with its context-window use, from a single dependency-free Python file. Sidebar configuration can turn readings above 50% red. |
| [**EMRahman/herdr-usage-monitor**](https://github.com/EMRahman/herdr-usage-monitor) | 0 | Shows percent of subscription allowance remaining in the Herdr tab bar, with a modal for limits and reset countdowns. Covers Claude Code, Codex, Cursor, Grok, Copilot, and more. |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#quota-context-and-system-resource-monitors)**

---

## 6. Apps, clients and installation

*158 projects in 22 subcategories. Desktop, mobile and web clients, companion apps and installers for herdr-core.* Full list: [catalog/06-apps-and-installation.md](catalog/06-apps-and-installation.md) · [Interactive Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6).

**Top 19 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,404 | Opens Herdr TUI and herdr-core terminal sessions in a native desktop client. |
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,350 | Packages the Herdr app, herdr-core, and Herdr TUI as daily-updated Nix flake derivations alongside other AI coding agent tools. Supports running or installing each binary on macOS and Linux via Nix. |
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,734 | Shows terminal agents in a phone web app and lets users answer them remotely. |
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 958 | Supervises Herdr agents from an iOS console with SSH terminals, QR pairing, and push notifications. |
| [**nwverse/persona**](https://github.com/nwverse/persona) | 477 | Monitors and drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI sessions across Herdr TUI and Herdr app hosts from iPhone, iPad, Android, Mac, Apple Watch, Vision Pro, and web clients. Supports live progress tracking, prompt approvals, and cross-device handoffs. |
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 395 | Combines Herdr agents from multiple machines in an installable phone web app. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 161 | Connects mobile devices to Herdr as an agent-native SSH client designed specifically for multiplexer workflows. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 140 | Builds malleable native desktop apps in Rust, GPUI, and Luau that you or coding agents can reshape live without restarting. Uses herdr-core as its preferred persistent terminal backend and offers one-click herdr-core installation inside the app. |
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Opens local and SSH-hosted Herdr TUI, tmux, and Zellij sessions in a native macOS terminal with worktree creation. |
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Connects local and SSH Herdr TUI hosts to a web control plane for viewing agents, terminals, files, and changes on desktop or mobile. |
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 75 | Shows agent conversations in a native macOS app or Herdr app layout and lets users answer prompts. |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 75 | Streams Herdr TUI or herdr-core sessions to a self-hosted browser and mobile PWA, with a TUI plugin for opening and sharing panes. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 68 | Connects desktop, browser and phone clients to herdr-core terminals across an encrypted machine mesh. |
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Runs herdr servers in the Omarchy bar, with every agent inside them, and a click that lands you on the one you picked. |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 59 | Runs a macOS-native terminal multiplexer on top of herdr-core (hc) combining Ghostty terminal panels, an in-app browser, and Markdown viewers in spatial workspaces. Exposes a c11 hc CLI adapter and agent skills so coding agents can inspect and message panes. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Dispatches coding agents from a native macOS and Linux Kanban board and runs them in persistent herdr-core terminals. Supports per-card Git worktrees, YAML workflows, and inline diff review. |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 41 | Provides a Rust terminal UI client for herdr-core (hc) on Linux and macOS with a space and agent sidebar, tabs, split panes, and floating shell overlays. Shares spaces and tabs with the Herdr desktop app locally or over SSH and supports clipboard image paste over SSH. |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 41 | Shows agents across Herdr TUI sessions on a local browser board and jumps to panes needing attention. |
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked Claude Code, OpenCode, Codex CLI, Pi, and Convoy sessions in a native macOS notch drop or pill. Focuses the exact Herdr pane via Herdr's CLI with one click alongside Ghostty, iTerm2, tmux, and Orca. |

### Native macOS terminal clients

*6 projects. Native macOS apps that open Herdr and herdr-core terminal sessions with attention tracking and host switching.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Opens local and SSH-hosted Herdr TUI, tmux, and Zellij sessions in a native macOS terminal with worktree creation. |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 59 | Runs a macOS-native terminal multiplexer on top of herdr-core (hc) combining Ghostty terminal panels, an in-app browser, and Markdown viewers in spatial workspaces. Exposes a c11 hc CLI adapter and agent skills so coding agents can inspect and message panes. |
| [**rarce/wooloo**](https://github.com/rarce/wooloo) | 14 | Connects a native macOS client to Herdr sessions with terminals, file browsing, editing, and Git tools. |
| [**contursofran/contr**](https://github.com/contursofran/contr) | 2 | Provides a native macOS client for herdr-core built in Go and MyGo with a project and agent-hierarchy sidebar. Collects blocked prompts and questions in a top notch while showing a worktree file tree and Claude or Codex plan usage. |

**[All 6 projects →](catalog/06-apps-and-installation.md#native-macos-terminal-clients)**

### Herdr app forks and custom builds

*5 projects. Downstream forks and patched distributions of the Herdr desktop app with custom mods, builds or defaults.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**NakiriYuuzu/Yuzora**](https://github.com/NakiriYuuzu/Yuzora) | 8 | Runs persistent herdr-core agent sessions alongside an editor, Git tools, and remote connections in a native macOS or Windows workspace built on herdr-app. |
| [**ruchira-edirisinghe/zendr**](https://github.com/ruchira-edirisinghe/zendr) | 3 | Packages a downstream desktop app, core daemon, and terminal UI derived from Herdr with native Windows x64 and ARM64 builds plus macOS ARM64 support. Adds custom notification controls, agent status summaries, and a built-in code reviewer alongside Herdr-compatible mods and layouts. |
| [**obqyuxi/herdr-universal-preview**](https://github.com/obqyuxi/herdr-universal-preview) | 1 | Builds a patched macOS Apple Silicon Herdr app distribution (DD-up) that adds a nativeView mod API for in-window PDF, Office, image, and media previews alongside an embedded Chromium side browser. Bundles the files-plus, browser, and tabs-plus mods, the dd-up layout, and a HarmonyOS companion bridge. |

**[All 5 projects →](catalog/06-apps-and-installation.md#herdr-app-forks-and-custom-builds)**

### Desktop agent-team and chat apps

*5 projects. Desktop clients that show Herdr agent conversations, queues and team task boards.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 75 | Shows agent conversations in a native macOS app or Herdr app layout and lets users answer prompts. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Dispatches coding agents from a native macOS and Linux Kanban board and runs them in persistent herdr-core terminals. Supports per-card Git worktrees, YAML workflows, and inline diff review. |
| [**captjt/wheelhouse**](https://github.com/captjt/wheelhouse) | 3 | Tracks Claude Code, Codex, Antigravity, and Pi sessions across Herdr and Rex as signed dockets in a macOS SwiftUI app and mobile web UI. Includes an attention inbox, phone chat, blind pull-request reviews, Linear-triggered build runs, and annotated image prompts. |

**[All 5 projects →](catalog/06-apps-and-installation.md#desktop-agent-team-and-chat-apps)**

### Windows, Linux and cross-platform desktop clients

*11 projects. Native Windows, Linux and cross-platform desktop workbenches and clients for herdr-core.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,404 | Opens Herdr TUI and herdr-core terminal sessions in a native desktop client. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 140 | Builds malleable native desktop apps in Rust, GPUI, and Luau that you or coding agents can reshape live without restarting. Uses herdr-core as its preferred persistent terminal backend and offers one-click herdr-core installation inside the app. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 68 | Connects desktop, browser and phone clients to herdr-core terminals across an encrypted machine mesh. |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 41 | Provides a Rust terminal UI client for herdr-core (hc) on Linux and macOS with a space and agent sidebar, tabs, split panes, and floating shell overlays. Shares spaces and tabs with the Herdr desktop app locally or over SSH and supports clipboard image paste over SSH. |
| [**getshepherd/shepherd**](https://github.com/getshepherd/shepherd) | 16 | Runs a native macOS and Linux interface for Herdr TUI workspaces and agent status, with experimental herdr-core support. |

**[All 11 projects →](catalog/06-apps-and-installation.md#windows-linux-and-cross-platform-desktop-clients)**

### Desktop tray and Linux bar widgets

*4 projects. Status-bar, system-tray and always-on-top desktop widgets that surface Herdr agent states and jump to panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Runs herdr servers in the Omarchy bar, with every agent inside them, and a click that lands you on the one you picked. |
| [**shu-go/hcagents**](https://github.com/shu-go/hcagents) | 0 | Shows a frameless, always-on-top desktop and system-tray window listing every herdr-app and herdr-core (hc) agent grouped by status with collapsible subagent trees. Clicking a row switches Herdr to that agent's space and tab, with pin controls, auto-hide, and custom CSS theming. |
| [**jmmaranan/omarchy-herdr-core**](https://github.com/jmmaranan/omarchy-herdr-core) | 0 | Adds an Omarchy shell bar widget that monitors live coding agents and persistent terminals from herdr-core (hc) and the Herdr app. Supports status filtering, attention badges, and one-click jumping to any space, tab, or pane in Hyprland. |

**[All 4 projects →](catalog/06-apps-and-installation.md#desktop-tray-and-linux-bar-widgets)**

### iPhone and iPad clients

*9 projects. Native iOS and iPadOS apps that connect to Herdr agents over SSH, Mosh or USB.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 958 | Supervises Herdr agents from an iOS console with SSH terminals, QR pairing, and push notifications. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 161 | Connects mobile devices to Herdr as an agent-native SSH client designed specifically for multiplexer workflows. |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Connects an iPhone or iPad to herdr-core over SSH to inspect agent status, answer prompts and use terminals. |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 9 | Connects an iPhone or iPad to Herdr TUI or herdr-core over SSH to browse agents and send terminal input. |
| [**forsakesoul/palmhelm**](https://github.com/forsakesoul/palmhelm) | 2 | Syncs coding-agent conversations running in Herdr panes to an iPhone and Mac companion app for reading replies, queuing prompts, and handling approvals over LAN or Tailscale. Hosts releases, a privacy policy, and an MIT-licensed handoff skill. |

**[All 9 projects →](catalog/06-apps-and-installation.md#iphone-and-ipad-clients)**

### Android clients

*15 projects. Native Android apps that monitor Herdr workspaces and answer agent prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**makefunstuff/herdr-android**](https://github.com/makefunstuff/herdr-android) | 20 | Monitors and answers coding agents running in Herdr and herdr-core across machines from a native Android app over SSH. Offers QR pairing, an attention-sorted task list, agent chat transcripts, approval cards, live terminal access, and code or pull-request inspection. |
| [**nimrc/bellterm**](https://github.com/nimrc/bellterm) | 9 | Connects Android devices over SSH to Herdr daemons using libghostty-vt, supporting jump hosts, SSH config import, and Keystore-encrypted keys and passwords. Displays workspaces, tabs, split panes, and agent states while forwarding needs-input and done alerts as Android notifications. |
| [**finik/shepherd**](https://github.com/finik/shepherd) | 6 | Connects an Android phone to Herdr TUI or herdr-core over SSH to read agent conversations and answer prompts. |
| [**tajchert/flocket**](https://github.com/tajchert/flocket) | 3 | Lets an Android app check, answer and steer the coding agents running in Herdr on your machines through herdr-core. Supports several hosts and federated machines; iOS is planned. |
| [**HoneyPaptan/simple**](https://github.com/HoneyPaptan/simple) | 2 | Runs and steers coding agents in Herdr panes from an Android app over Tailscale or LAN using a Go daemon with pinned TLS. Supports starting Claude Code, OpenCode, and Cursor sessions, answering permission prompts from notifications, reviewing diffs, and queuing messages offline. |
| [**trevarj/goatr**](https://github.com/trevarj/goatr) | 1 | Connects Android phones and tablets to herdr-core machines over paired, end-to-end encrypted iroh tunnels or pinned-host-key SSH. Ships a desktop pairing bridge and Nix packaging alongside the Android client based on Zagal. |

**[All 15 projects →](catalog/06-apps-and-installation.md#android-clients)**

### Cross-platform mobile clients and relays

*9 projects. Mobile clients and host relays supporting both iOS and Android alongside desktop or web views.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**nwverse/persona**](https://github.com/nwverse/persona) | 477 | Monitors and drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI sessions across Herdr TUI and Herdr app hosts from iPhone, iPad, Android, Mac, Apple Watch, Vision Pro, and web clients. Supports live progress tracking, prompt approvals, and cross-device handoffs. |
| [**Crosery/herdr-pocket**](https://github.com/Crosery/herdr-pocket) | 9 | Connects Herdr terminals and coding agents across macOS, Windows, and Linux to iOS, Android, HarmonyOS NEXT, desktop, and web clients through a host daemon and self-hosted relay. Supports encrypted peer-to-peer links, worktree isolation, terminal previews, and real-time voice control. |
| [**juanibiapina/herdr-mobile**](https://github.com/juanibiapina/herdr-mobile) | 3 | Lets an Android or iOS app watch, start and talk to coding agents on all your machines over SSH by running herdr-core connect there. Needs no server or relay on the machines. |
| [**0xroylee/herdr-mobile-app**](https://github.com/0xroylee/herdr-mobile-app) | 0 | Provides an Expo mobile and web client paired with a Bun bridge to monitor and interact with herdr-core and Herdr app agents. Connects over Tailscale Serve or a Noise-protected Cloudflare Tunnel with QR-code device pairing. |
| [**FaintGhost/herdr-nsgo**](https://github.com/FaintGhost/herdr-nsgo) | 0 | Monitors and drives Claude Code, Codex, Antigravity, Pi, and OMP sessions across herdr-core hosts from a pure Go and NSGo client for Android, iOS, macOS, Linux, and Windows. Combines a structured chat view with an interactive VT terminal, multi-host CorePool approvals, file and Git diff browsing, and voice dictation. |

**[All 9 projects →](catalog/06-apps-and-installation.md#cross-platform-mobile-clients-and-relays)**

### macOS menu bar agent trackers

*8 projects. Lightweight macOS menu bar apps that surface Herdr agent states and jump to blocked panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Monitors Herdr TUI and herdr-core agents from the macOS menu bar and opens their sessions. |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Adds a macOS menu bar app that shows which Herdr agents are blocked, working, or finished, and opens an agent in Herdr with a click. |
| [**akiarostami/herdbar**](https://github.com/akiarostami/herdbar) | 1 | Tracks Claude Code agents in the macOS menu bar by reading herdr-core events, grouping sessions into Needs you, Working, Done, and Idle with live counts. Displays custom banners or macOS notifications with the last message and jumps straight to the agent's space and tab in the Herdr app. |
| [**olohmann/herdr-core-bar**](https://github.com/olohmann/herdr-core-bar) | 1 | Tracks blocked, finished, and working coding agents across local and remote herdr-core (hc) machines from a native macOS menu bar app. Shares read state with the Herdr app, sends notifications, shows GitHub Copilot credit usage, and focuses an agent's Herdr pane in one click. |

**[All 8 projects →](catalog/06-apps-and-installation.md#macos-menu-bar-agent-trackers)**

### macOS notch panels and floating widgets

*6 projects. MacBook notch and floating desktop overlays for watching and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked Claude Code, OpenCode, Codex CLI, Pi, and Convoy sessions in a native macOS notch drop or pill. Focuses the exact Herdr pane via Herdr's CLI with one click alongside Ghostty, iTerm2, tmux, and Orca. |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Shows agent activity and lets users answer prompts from a macOS notch or menu-bar panel. |
| [**Hariketsu/herdr-perch**](https://github.com/Hariketsu/herdr-perch) | 0 | Shows Herdr agents in the MacBook notch, colored by the most urgent one, with a hover list grouped by Needs you, Done, Working, and Idle. Click a row to focus the agent's pane. |
| [**cagriy/herdr-notch-releases**](https://github.com/cagriy/herdr-notch-releases) | 0 | Distributes macOS Herdr Notch release downloads and its update feed. |

**[All 6 projects →](catalog/06-apps-and-installation.md#macos-notch-panels-and-floating-widgets)**

### Web workbenches and agent boards

*5 projects. Self-hosted browser workbenches and status boards for managing Herdr sessions across hosts.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Connects local and SSH Herdr TUI hosts to a web control plane for viewing agents, terminals, files, and changes on desktop or mobile. |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 41 | Shows agents across Herdr TUI sessions on a local browser board and jumps to panes needing attention. |
| [**ChrisSku/briardr**](https://github.com/ChrisSku/briardr) | 2 | Serves a self-hosted web app next to Herdr that lets you watch, answer and steer agents from a phone, tablet or desktop browser. Adds file, diff and preview panels and Web Push alerts. |

**[All 5 projects →](catalog/06-apps-and-installation.md#web-workbenches-and-agent-boards)**

### Phone web dashboards and chat apps

*17 projects. Mobile-first web dashboards and chat PWAs for watching Herdr agents and answering prompts.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,734 | Shows terminal agents in a phone web app and lets users answer them remotely. |
| [**luiscleto/shepherdr**](https://github.com/luiscleto/shepherdr) | 26 | Adds a phone-friendly web interface for Herdr: monitor agents, receive notifications, open real terminals, and send files. |
| [**lntvan166/paddock**](https://github.com/lntvan166/paddock) | 8 | Groups Herdr agents by state in a phone-sized dashboard and lets users answer prompts. |
| [**arcnessai/arcdr**](https://github.com/arcnessai/arcdr) | 5 | Shows Herdr agents on a phone or browser over Tailscale and lets users answer prompts. |
| [**AnnasCookies/bordr**](https://github.com/AnnasCookies/bordr) | 5 | Opens a mobile web workspace over Tailscale for reading and controlling Herdr agents and panes. |
| [**sroberts/tally**](https://github.com/sroberts/tally) | 1 | Shows which Herdr agents need you on a phone web page or a hardware pad, and lets you approve, interrupt, or dictate. Reaches the phone over Tailscale. |

**[All 17 projects →](catalog/06-apps-and-installation.md#phone-web-dashboards-and-chat-apps)**

### Self-hosted web terminals and session sharing

*6 projects. Browser terminal relays and encrypted session-sharing links for Herdr and herdr-core.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 395 | Combines Herdr agents from multiple machines in an installable phone web app. |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 75 | Streams Herdr TUI or herdr-core sessions to a self-hosted browser and mobile PWA, with a TUI plugin for opening and sharing panes. |
| [**afloury/wherdr**](https://github.com/afloury/wherdr) | 20 | Runs a self-hosted web client for following Herdr sessions, using terminals, and replying to agents from a browser or phone. |
| [**nick1udwig/libertty**](https://github.com/nick1udwig/libertty) | 1 | Serves a mobile web terminal over Tailscale with dictation repair and a Connect Herdr option. Lets you view and drive Herdr sessions from a phone. |

**[All 6 projects →](catalog/06-apps-and-installation.md#self-hosted-web-terminals-and-session-sharing)**

### Hardware controllers, wearables and desk displays

*7 projects. Physical macro decks, controllers, smartwatches, smart glasses and desk displays for monitoring and steering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | Drives an ESP32-S3 desk display that monitors live Herdr coding-agent states and alerts. |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Remaps Logitech MX Master 4 and other mouse buttons on macOS and opens a radial Herdr agent wheel around the pointer with haptic alerts. Jumps to agents and answers questions or permission prompts directly from the wheel. |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 5 | Drives the Herdr app with a DualShock 4 controller and on-device Whisper speech-to-text, pairing a macOS menu-bar HUD with an arcade sidebar panel and layout. Maps D-pad, triggers, rumble, and lightbar feedback to pane navigation, approvals, and agent status. |
| [**gabrielmarcano/agent-watch**](https://github.com/gabrielmarcano/agent-watch) | 1 | Sends coding-agent permission prompts and questions from Herdr to a Wear OS watch, phone, or macOS menu bar, where you can allow, deny, or reply. Uses a Go host bridge and a self-hosted relay with no open ports. |

**[All 7 projects →](catalog/06-apps-and-installation.md#hardware-controllers-wearables-and-desk-displays)**

### Desktop pets and game-world agent viewers

*4 projects. Animated desktop pets, pixel-art offices and game worlds driven by live Herdr agent states.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Shows live Herdr agents as animated characters in a desktop village. |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Shows macOS desktop pets for Herdr TUI agents that move to your pointer when an agent is blocked. |
| [**fabandrade88/tamagoxtix · herdr**](https://github.com/fabandrade88/tamagoxtix/tree/main/herdr) | 4 | Adds a pixel-monster status display, usage charts and a powerline-style status line to Herdr TUI. |

**[All 4 projects →](catalog/06-apps-and-installation.md#desktop-pets-and-game-world-agent-viewers)**

### Agent sandboxes, microVMs and remote hosts

*7 projects. Local containers, microVMs, cloud sandboxes and server images that isolate and host Herdr agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**feroult/swarmbox**](https://github.com/feroult/swarmbox) | 8 | Isolates Claude Code, Antigravity, OpenCode, and Codex agents in a persistent rootless Podman container with automatic Git worktrees and live herdr-core sessions. Includes a self-hosted desktop and phone Web Studio, an SSH terminal cockpit, an optional task-routing operator, and offline Whisper voice input. |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Runs Claude Code or Codex from a Herdr worktree on a Prized sandbox or box, and pauses the sandbox when the pane closes. Needs the prized CLI and a Prized login. |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provides a TypeScript SDK and CLI for cloud sandbox providers with a --with herdr add-on that registers sandboxes as remote Herdr machines over Tailscale SSH. Emits OSC 7501 status inside herdr-core terminals and cleans up registered machines on teardown. |
| [**progamesigner/sleipnir**](https://github.com/progamesigner/sleipnir) | 1 | Builds a container image that runs herdr-core and Herdr TUI under s6 with Tailscale, Moshi, and agent CLIs, so the Herdr app can connect to a hosted agent fleet over SSH. |

**[All 7 projects →](catalog/06-apps-and-installation.md#agent-sandboxes-microvms-and-remote-hosts)**

### Keep-awake and sleep control helpers

*9 projects. Sleep-prevention toggles and watchers that keep your machine awake while Herdr agents work.*

| Project | Stars | What it does |
|---|--:|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 2 | Keeps macOS awake via caffeinate while Herdr TUI or Herdr app agents are working, on a schedule, or always on. Provides a mode-picker panel, Herdr actions, an optional tab-bar badge, and a CLI. |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Adds a toggle button to the Herdr app tab bar that prevents display and idle sleep using caffeinate on macOS and gnome-session-inhibit or systemd-inhibit on Linux. Releases its own sleep lock automatically when Herdr quits or when clicked again. |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Keeps a Mac awake from a Herdr app toolbar chip and menu with On, Agent, and Timer modes, optional display-on support, and power-adapter triggers. Includes a guarded closed-lid mode with battery, thermal, and root fail-safe cutoffs, plus English and Korean localization. |
| [**amuif/herdr-keep-awake**](https://github.com/amuif/herdr-keep-awake) | 0 | Adds a status-bar dropdown to the Herdr app that prevents sleep always, only while agents are running, or never. Works across macOS, Linux, and Windows without external dependencies. |
| [**Umupa/herdr-better-awake**](https://github.com/Umupa/herdr-better-awake) | 0 | Adds a coffee-cup toggle mod to the Herdr app status bar that prevents system or display sleep until clicked again, for a set timer, or until all agents finish. Uses caffeinate on macOS, systemd-inhibit on Linux, and PowerShell on Windows. |

**[All 9 projects →](catalog/06-apps-and-installation.md#keep-awake-and-sleep-control-helpers)**

### Prompt helpers, auto-approvers and credential dialogs

*7 projects. Helpers that manage agent prompts, auto-approve permissions, sync instruction files and store secrets.*

| Project | Stars | What it does |
|---|--:|---|
| [**aryrabelo/gar**](https://github.com/aryrabelo/gar) | 2 | Lets coding agents hand interactive shell commands such as sudo or ssh prompts to a human to run in a real PTY and read back JSON output and exit codes. Labels the Herdr terminal via hc, integrates with a gar-run Herdr app dialog, and notifies the requesting agent over hc send. |
| [**EMRahman/herdr-prompts**](https://github.com/EMRahman/herdr-prompts) | 1 | Saves recurring prompts in a Herdr app sidebar mod and pastes them into the active pane on click for review. Supports drag-and-drop reordering, full-text hover tooltips, and direct submission through hc send. |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 1 | Keeps Claude Code, Codex, Antigravity/Gemini, and Grok aligned on one shared herdr.md instruction file and activity log. Includes a Herdr app editor panel with file-locked saving and automatic sync to each CLI's global config. |
| [**moonquddus/cruise-ctrl**](https://github.com/moonquddus/cruise-ctrl) | 0 | Answers Claude Code permission prompts with Yes so long tasks keep going, as a wrapper script plus a Herdr plugin and app mod. Passes your keyboard through so you can still intervene. |

**[All 7 projects →](catalog/06-apps-and-installation.md#prompt-helpers-auto-approvers-and-credential-dialogs)**

### Pane utilities, simulators and service monitors

*4 projects. Standalone tools for launching editors, simulators, cluster job tables and service dashboards in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays internet radio in a terminal and visualizes Herdr TUI agents in an interactive Agent Planets view. |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm and PBS clusters over SSH and shows a live job table in a pane, plus a per-machine scheduler token in the Herdr sidebar. |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds the iOS Simulator in a Herdr pane beside your coding agent. Gives the agent commands to launch apps and read logs, crashes and events. |

**[All 4 projects →](catalog/06-apps-and-installation.md#pane-utilities-simulators-and-service-monitors)**

### Nix flakes and system modules

*4 projects. Nix flakes, Home Manager modules and NixOS or nix-darwin packages that install and configure Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,350 | Packages the Herdr app, herdr-core, and Herdr TUI as daily-updated Nix flake derivations alongside other AI coding agent tools. Supports running or installing each binary on macOS and Linux via Nix. |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Installs Nix packages for the Herdr app, herdr-core, and Herdr TUI, with Home Manager and NixOS modules for the TUI. |
| [**rodeyseijkens/herdr-app-nix**](https://github.com/rodeyseijkens/herdr-app-nix) | 1 | Packages the prebuilt Linux releases of the Herdr desktop app and herdr-core (hc) as a Nix flake with NixOS, Home Manager, and overlay modules for x86_64 and ARM64. |

**[All 4 projects →](catalog/06-apps-and-installation.md#nix-flakes-and-system-modules)**

### Environment setups, shell tools and plugin directories

*6 projects. Workspace environment installers, shell helpers, session reloaders and browsable plugin directories for Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | Provides a browsable web directory for discovering and filtering Herdr plugins. |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Configures an integrated Herdr, ghq, and Claude Code workspace environment mapping one branch to each agent worktree. |
| [**spfr/tuidev**](https://github.com/spfr/tuidev) | 3 | Installs a terminal dev environment for coding agents with an optional Herdr pack, including a Herdr config and SSH machines. Also sandboxes Claude Code and Codex and can undo the install. |
| [**TH571/herdr-project-toolkit**](https://github.com/TH571/herdr-project-toolkit) | 1 | Separates AI coding agent scratch work areas from machine-partitioned deliverable store areas and creates or trashes matching Herdr app spaces with CLI commands and agent skills. Also syncs skills across agent directories and pre-configures project AGENTS.md and Claude Code permissions. |

**[All 6 projects →](catalog/06-apps-and-installation.md#environment-setups-shell-tools-and-plugin-directories)**

### Client SDKs and mod or layout starter templates

*4 projects. Client libraries for the herdr-core socket API and starter templates for building Herdr app mods and layouts.*

| Project | Stars | What it does |
|---|--:|---|
| [**marcelomendoncasoares/hc_client**](https://github.com/marcelomendoncasoares/hc_client) | 0 | Provides an unofficial pure-Dart client for herdr-core (hc) with typed JSON-RPC terminal calls, a reconnecting terminal mirror, and read-only or interactive stream attachment. Includes FakeHcCore and test fakes for testing integrations in-process. |
| [**oleg-koval/herdr-layout-starter**](https://github.com/oleg-koval/herdr-layout-starter) | 0 | Provides a generic Herdr desktop layout starter template with a working layout JSON, staged installer, Charter quality checks, and Gitleaks pre-commit hooks. Validates bundle installs into HERDR_APP_HOME without touching personal settings or keys. |
| [**oleg-koval/herdr-mod-starter**](https://github.com/oleg-koval/herdr-mod-starter) | 0 | Provides a generic Herdr app mod starter template with a working agent-status panel, pure domain logic, staged installer, Charter checks, and automated tests. Validates installation into HERDR_APP_HOME without modifying personal configs. |

**[All 4 projects →](catalog/06-apps-and-installation.md#client-sdks-and-mod-or-layout-starter-templates)**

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
