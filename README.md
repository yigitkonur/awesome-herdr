# Awesome Herdr [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated plain-English index of tools built for **[Herdr](https://herdr.dev/)**, the app and runtime for running coding agents on every machine you own.

Official links: [Website](https://herdr.dev/) · [Download](https://herdr.dev/download/) · [GitHub](https://github.com/herdrdev) · [Gallery](https://herdr.dev/gallery/) · [Guide](https://herdr.dev/guide/) · [herdr-core](https://herdr.dev/core/) · [Herdr TUI](https://herdr.dev/tui/) · [TUI Plugins](https://herdr.dev/tui/plugins/) · [Agent Skill](https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md) · [Socket API](https://herdr.dev/tui/docs/socket-api/)

## Download Herdr

<p>
  <a href="https://releases.herdr.dev/app/Herdr.dmg"><img src="https://img.shields.io/badge/macOS-Download_.dmg-000000?style=for-the-badge&logo=apple&logoColor=white" alt="Download Herdr for macOS" height="40"></a>
  <a href="https://herdr.dev/download/"><img src="https://img.shields.io/badge/Windows-x86__64-0078D4?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0wIDBoMTF2MTFIMHpNMTMgMGgxMXYxMUgxM3pNMCAxM2gxMXYxMUgwek0xMyAxM2gxMXYxMUgxM3oiLz48L3N2Zz4=" alt="Install Herdr on Windows" height="40"></a>
  <a href="https://herdr.dev/download/"><img src="https://img.shields.io/badge/Linux-x86__64_·_arm64-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Install Herdr on Linux" height="40"></a>
</p>

<p>
  <a href="https://apps.apple.com/app/id6828898364"><img src="assets/badges/app-store.svg" alt="Download on the App Store" height="40"></a>
  <a href="https://play.google.com/store/apps/details?id=dev.herdr.app"><img src="assets/badges/google-play.png" alt="Get it on Google Play" height="40"></a>
</p>

```sh
# macOS (Apple silicon) and Linux (x86_64, arm64)
curl -fsSL https://releases.herdr.dev/app/install.sh | sh
# Windows (x86_64), in PowerShell
powershell -c "irm https://releases.herdr.dev/app/install.ps1 | iex"
```

The desktop app installs [herdr-core](https://herdr.dev/core/) and updates itself. The iPhone, iPad, and Android apps connect to herdr-core over SSH. The original terminal app, [Herdr TUI](https://herdr.dev/tui/), installs with `curl -fsSL https://herdr.dev/install.sh | sh`.

> [!NOTE]
> **Herdr v2** (the Herdr app and herdr-core `hc`) is listed first: each section shows the top projects, and the full v2 lists live in this repo's [catalog/](catalog/) files. **Classic Herdr (v1, Herdr TUI)** projects are listed further down in [Herdr v1 (TUI) plugins](#herdr-v1-tui-plugins), collapsed by default, with full lists in [catalog/v1/](catalog/v1/).

---

## Contents

1. [Run and orchestrate agents (141)](#1-run-and-orchestrate-agents)
   - [Official Herdr projects and skill (5)](#official-herdr-projects-and-skill)
   - [Skills that teach agents to operate Herdr (6)](#skills-that-teach-agents-to-operate-herdr)
   - [Orchestration skills for lead agents (15)](#orchestration-skills-for-lead-agents)
   - [Lead-agent coordinators with worker tabs (10)](#lead-agent-coordinators-with-worker-tabs)
   - [Fleet control planes and CLI harnesses (11)](#fleet-control-planes-and-cli-harnesses)
   - [Role-based agent teams with planners and reviewers (13)](#role-based-agent-teams-with-planners-and-reviewers)
   - [Agent team definitions and role profiles (4)](#agent-team-definitions-and-role-profiles)
   - [Subagent spawning, routing and task delegation (8)](#subagent-spawning-routing-and-task-delegation)
   - [Cross-machine agent clusters and meshes (4)](#cross-machine-agent-clusters-and-meshes)
   - [Peer messaging, mailboxes and context handoffs (9)](#peer-messaging-mailboxes-and-context-handoffs)
   - [Fleet monitoring dashboards and human-decision queues (6)](#fleet-monitoring-dashboards-and-human-decision-queues)
   - [Code review and builder-reviewer agent pairs (4)](#code-review-and-builder-reviewer-agent-pairs)
   - [Task pipelines and review-gated workflows (8)](#task-pipelines-and-review-gated-workflows)
   - [Tracker-driven agent factories (5)](#tracker-driven-agent-factories)
   - [Issue and pull-request browsers that launch agents (4)](#issue-and-pull-request-browsers-that-launch-agents)
   - [Kanban and shared task boards for agents (5)](#kanban-and-shared-task-boards-for-agents)
   - [Scheduled agent routines and cron jobs (8)](#scheduled-agent-routines-and-cron-jobs)
   - [Prompt queues, wake-ups and event triggers (5)](#prompt-queues-wake-ups-and-event-triggers)
   - [Pi subagents and Herdr control extensions (6)](#pi-subagents-and-herdr-control-extensions)
   - [Pi foremen and crews that coordinate workers (5)](#pi-foremen-and-crews-that-coordinate-workers)
2. [Herdr app layouts and themes (434)](#2-herdr-app-layouts-and-themes)
   - [Herdr app multi-layout packs (18)](#herdr-app-multi-layout-packs)
   - [Herdr app compact sidebar and borderless window layouts (32)](#herdr-app-compact-sidebar-and-borderless-window-layouts)
   - [Herdr app layouts with built-in usage and system panels (14)](#herdr-app-layouts-with-built-in-usage-and-system-panels)
   - [Herdr app layouts that look like a code editor (22)](#herdr-app-layouts-that-look-like-a-code-editor)
   - [Herdr app layouts with Files, Changes and Git panels (46)](#herdr-app-layouts-with-files-changes-and-git-panels)
   - [Herdr app dark and monochrome minimal layouts (17)](#herdr-app-dark-and-monochrome-minimal-layouts)
   - [Herdr app layouts in named color palettes such as Catppuccin, Nord and Dracula (35)](#herdr-app-layouts-in-named-color-palettes-such-as-catppuccin-nord-and-dracula)
   - [Herdr app glass, islands and floating-card layouts (28)](#herdr-app-glass-islands-and-floating-card-layouts)
   - [Herdr app layouts that imitate other desktops, apps and devices (35)](#herdr-app-layouts-that-imitate-other-desktops-apps-and-devices)
   - [Herdr app cyberpunk, sci-fi and anime layouts (48)](#herdr-app-cyberpunk-sci-fi-and-anime-layouts)
   - [Herdr app pixel-art RPG, retro game and franchise layouts (42)](#herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)
   - [Herdr app pixel-art offices, buildings and coworker scenes (26)](#herdr-app-pixel-art-offices-buildings-and-coworker-scenes)
   - [Herdr app animated pets, creatures and farm scenes (35)](#herdr-app-animated-pets-creatures-and-farm-scenes)
   - [Herdr app airport, sports and ship scene layouts (13)](#herdr-app-airport-sports-and-ship-scene-layouts)
   - [Herdr app color themes and theme generators (18)](#herdr-app-color-themes-and-theme-generators)
   - [Herdr app file-icon themes for the Files panel (5)](#herdr-app-file-icon-themes-for-the-files-panel)
3. [Herdr app mods and panels (1100)](#3-herdr-app-mods-and-panels)
   - [Herdr app multi-mod bundles and personal collections (100)](#herdr-app-multi-mod-bundles-and-personal-collections)
   - [Herdr app status-column boards such as Needs you, Working and Done (16)](#herdr-app-status-column-boards-such-as-needs-you-working-and-done)
   - [Herdr app multi-agent orchestration and supervisor panels (46)](#herdr-app-multi-agent-orchestration-and-supervisor-panels)
   - [Herdr app Spaces sidebars with worktrees, branches and agent status (32)](#herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)
   - [Herdr app one-list sidebars merging Spaces, tabs and agents (27)](#herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)
   - [Herdr app sidebars grouped by machine and host (12)](#herdr-app-sidebars-grouped-by-machine-and-host)
   - [Herdr app automatic tab and space namers (15)](#herdr-app-automatic-tab-and-space-namers)
   - [Herdr app space folders, groups and tab groups (32)](#herdr-app-space-folders-groups-and-tab-groups)
   - [Herdr app space icons, avatars and sidebar branding (15)](#herdr-app-space-icons-avatars-and-sidebar-branding)
   - [Herdr app pane headers, terminal IDs and agent labels (13)](#herdr-app-pane-headers-terminal-ids-and-agent-labels)
   - [Herdr app closing, pinning and archiving spaces and tabs (18)](#herdr-app-closing-pinning-and-archiving-spaces-and-tabs)
   - [Herdr app interface tweaks and translations (12)](#herdr-app-interface-tweaks-and-translations)
   - [Herdr app inboxes of agents waiting on you (40)](#herdr-app-inboxes-of-agents-waiting-on-you)
   - [Herdr app desktop and phone alerts for finished agents (9)](#herdr-app-desktop-and-phone-alerts-for-finished-agents)
   - [Herdr app go-to popups and number shortcuts for spaces, tabs and agents (13)](#herdr-app-go-to-popups-and-number-shortcuts-for-spaces-tabs-and-agents)
   - [Herdr app pane focus, movement and resize keys (24)](#herdr-app-pane-focus-movement-and-resize-keys)
   - [Herdr app dialogs that open a repository or branch as a new space (15)](#herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)
   - [Herdr app docks, floating terminals and command launchers (19)](#herdr-app-docks-floating-terminals-and-command-launchers)
   - [Herdr app agent restart, resume and session restore (25)](#herdr-app-agent-restart-resume-and-session-restore)
   - [Herdr app past-session search and history browsers (16)](#herdr-app-past-session-search-and-history-browsers)
   - [Herdr app plan-usage gauges in the status bar (27)](#herdr-app-plan-usage-gauges-in-the-status-bar)
   - [Herdr app per-provider quota panels and Claude account switchers (36)](#herdr-app-per-provider-quota-panels-and-claude-account-switchers)
   - [Herdr app token, cost and context usage dashboards (22)](#herdr-app-token-cost-and-context-usage-dashboards)
   - [Herdr app machine vitals and resource monitors (15)](#herdr-app-machine-vitals-and-resource-monitors)
   - [Herdr app live diagrams of agents and their helpers (14)](#herdr-app-live-diagrams-of-agents-and-their-helpers)
   - [Herdr app chat views for agent terminals (13)](#herdr-app-chat-views-for-agent-terminals)
   - [Herdr app prompt history, turn summaries and agent timelines (12)](#herdr-app-prompt-history-turn-summaries-and-agent-timelines)
   - [Herdr app Git sidebar for staging, stashing and branch switching (28)](#herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)
   - [Herdr app branch-graph overlays with merge and rebase actions (8)](#herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)
   - [Herdr app code-review panes with inline comments and threads (28)](#herdr-app-code-review-panes-with-inline-comments-and-threads)
   - [Herdr app Plannotator, Roborev and plan-review panes (7)](#herdr-app-plannotator-roborev-and-plan-review-panes)
   - [Herdr app GitHub and GitLab pull request panels (32)](#herdr-app-github-and-gitlab-pull-request-panels)
   - [Herdr app worktree setup and per-worktree helpers (15)](#herdr-app-worktree-setup-and-per-worktree-helpers)
   - [Herdr app file explorers and Files panel upgrades (26)](#herdr-app-file-explorers-and-files-panel-upgrades)
   - [Herdr app Markdown readers and file previewers (30)](#herdr-app-markdown-readers-and-file-previewers)
   - [Herdr app file and content search dialogs (6)](#herdr-app-file-and-content-search-dialogs)
   - [Herdr app editors and open-in-editor actions (15)](#herdr-app-editors-and-open-in-editor-actions)
   - [Herdr app note-taking panes and scratchpads (15)](#herdr-app-note-taking-panes-and-scratchpads)
   - [Herdr app embedded browsers and window viewers (12)](#herdr-app-embedded-browsers-and-window-viewers)
   - [Herdr app diagram, drawing and generated-UI panes (13)](#herdr-app-diagram-drawing-and-generated-ui-panes)
   - [Herdr app copy, quote, selection and dictation helpers (22)](#herdr-app-copy-quote-selection-and-dictation-helpers)
   - [Herdr app Linear issue panels (9)](#herdr-app-linear-issue-panels)
   - [Herdr app GitHub, Jira and self-hosted issue panels (21)](#herdr-app-github-jira-and-self-hosted-issue-panels)
   - [Herdr app spec, plan-file and ticket-file panels (14)](#herdr-app-spec-plan-file-and-ticket-file-panels)
   - [Herdr app project task boards and to-do lists (33)](#herdr-app-project-task-boards-and-to-do-lists)
   - [Herdr app deployment, CI and monitoring panels (8)](#herdr-app-deployment-ci-and-monitoring-panels)
   - [Herdr app container, database and cloud browsers (16)](#herdr-app-container-database-and-cloud-browsers)
   - [Herdr app task runners, simulators and device launchers (7)](#herdr-app-task-runners-simulators-and-device-launchers)
   - [Herdr app dialogs for connecting spaces to other machines (15)](#herdr-app-dialogs-for-connecting-spaces-to-other-machines)
   - [Herdr app panels for design, API and developer tools (24)](#herdr-app-panels-for-design-api-and-developer-tools)
   - [Herdr app listening-port viewers (8)](#herdr-app-listening-port-viewers)
   - [Herdr app now-playing bars and media players (8)](#herdr-app-now-playing-bars-and-media-players)
   - [Herdr app games, timers and break-time extras (12)](#herdr-app-games-timers-and-break-time-extras)
   - [Herdr app mail, calendar, chat and watchlist panels (13)](#herdr-app-mail-calendar-chat-and-watchlist-panels)
   - [Herdr app mod managers, updaters and launchers (17)](#herdr-app-mod-managers-updaters-and-launchers)
4. [Agent status, MCP and notifications (64)](#4-agent-status-mcp-and-notifications)
   - [MCP and ACP bridges for AI clients (8)](#mcp-and-acp-bridges-for-ai-clients)
   - [Bridges to other terminals and agent platforms (11)](#bridges-to-other-terminals-and-agent-platforms)
   - [Agent status reporters and telemetry exporters (23)](#agent-status-reporters-and-telemetry-exporters)
   - [Chat bots and messaging bridges for Slack, Discord and Telegram (7)](#chat-bots-and-messaging-bridges-for-slack-discord-and-telegram)
   - [Desktop, phone and webhook notifications (4)](#desktop-phone-and-webhook-notifications)
   - [Voice control, dictation and audio alerts (6)](#voice-control-dictation-and-audio-alerts)
   - [Remote access and SSH helpers (5)](#remote-access-and-ssh-helpers)
5. [Worktrees, sessions, editors and terminal (103)](#5-worktrees-sessions-editors-and-terminal)
   - [Neovim, Vim and terminal-editor setups (9)](#neovim-vim-and-terminal-editor-setups)
   - [VS Code, Emacs, Obsidian and prompt-editor bridges (5)](#vs-code-emacs-obsidian-and-prompt-editor-bridges)
   - [Workspace pickers and session managers (9)](#workspace-pickers-and-session-managers)
   - [Declarative workspace and project launchers (4)](#declarative-workspace-and-project-launchers)
   - [Workspace restore, agent resume and session forks (12)](#workspace-restore-agent-resume-and-session-forks)
   - [Herdr TUI plugin collections (5)](#herdr-tui-plugin-collections)
   - [Git worktree and multi-repo workspace tools (7)](#git-worktree-and-multi-repo-workspace-tools)
   - [Live diff reviewers and turn checkpoints (5)](#live-diff-reviewers-and-turn-checkpoints)
   - [Git status, pull request and issue panels (6)](#git-status-pull-request-and-issue-panels)
   - [File managers, path hints and reply capture (4)](#file-managers-path-hints-and-reply-capture)
   - [Markdown, diagram and browser previews (4)](#markdown-diagram-and-browser-previews)
   - [Pane navigation, tiled overviews and keybinding helpers (5)](#pane-navigation-tiled-overviews-and-keybinding-helpers)
   - [Sidebar agent grouping and attention overlays (7)](#sidebar-agent-grouping-and-attention-overlays)
   - [Workspace marks, themes and approval prompts (6)](#workspace-marks-themes-and-approval-prompts)
   - [Automatic tab and workspace namers (5)](#automatic-tab-and-workspace-namers)
   - [Subscription quota and context monitors (6)](#subscription-quota-and-context-monitors)
   - [System resource and custom status displays (4)](#system-resource-and-custom-status-displays)
6. [Apps, clients and installation (167)](#6-apps-clients-and-installation)
   - [Native macOS terminal clients (9)](#native-macos-terminal-clients)
   - [Desktop agent-team and chat apps (6)](#desktop-agent-team-and-chat-apps)
   - [Windows, Linux and cross-platform desktop clients (16)](#windows-linux-and-cross-platform-desktop-clients)
   - [iPhone and iPad clients (13)](#iphone-and-ipad-clients)
   - [Android clients (10)](#android-clients)
   - [Cross-platform mobile clients and relays (5)](#cross-platform-mobile-clients-and-relays)
   - [macOS menu bar agent trackers (6)](#macos-menu-bar-agent-trackers)
   - [macOS notch panels and floating widgets (5)](#macos-notch-panels-and-floating-widgets)
   - [Linux bar, tray and desktop widgets (6)](#linux-bar-tray-and-desktop-widgets)
   - [Web workbenches and agent boards (9)](#web-workbenches-and-agent-boards)
   - [Phone web dashboards and chat apps (15)](#phone-web-dashboards-and-chat-apps)
   - [Self-hosted web terminals and session sharing (6)](#self-hosted-web-terminals-and-session-sharing)
   - [Hardware key grids, pads and controllers (6)](#hardware-key-grids-pads-and-controllers)
   - [Wearable, desk and secondary displays (6)](#wearable-desk-and-secondary-displays)
   - [Desktop pets and game-world agent viewers (7)](#desktop-pets-and-game-world-agent-viewers)
   - [Local sandboxes and microVMs for agents (5)](#local-sandboxes-and-microvms-for-agents)
   - [Cloud sandboxes, containers and remote servers (10)](#cloud-sandboxes-containers-and-remote-servers)
   - [Keep-awake and sleep control helpers (8)](#keep-awake-and-sleep-control-helpers)
   - [Prompt helpers, auto-approvers and credential dialogs (5)](#prompt-helpers-auto-approvers-and-credential-dialogs)
   - [Pane utilities, simulators and service monitors (5)](#pane-utilities-simulators-and-service-monitors)
   - [Package managers, environment setups and plugin directories (9)](#package-managers-environment-setups-and-plugin-directories)
7. [Herdr v1 (TUI) plugins (2760)](#herdr-v1-tui-plugins)
8. [Resources](#resources)
9. [Reference](#reference)

---

## 1. Run and orchestrate agents

*141 projects in 20 subcategories. Supervisors, delegation tools, coding loops, queues, and reusable workflow packs for running one or many agents.* Full list: [catalog/01-run-and-orchestrate.md](catalog/01-run-and-orchestrate.md).

**Top 18 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**herdrdev/herdr**](https://github.com/herdrdev/herdr) | 53,700 | Runs the official Herdr TUI for organizing agents and terminals. The official [SKILL.md](https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md) teaches agents to control its workspaces, tabs, and panes. |
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,221 | Supervises coding agents in separate Herdr TUI tabs and isolated Git worktrees. Supports Claude Code, Pi, Codex, OpenCode, and other agent harnesses. |
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,713 | Runs the official Herdr desktop app for terminals and coding agents on macOS, Windows, and Linux. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,002 | Runs persistent terminals and coding agents through the herdr-core runtime, with commands to start, message and wait for work on local or remote machines. |
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 630 | Connects Pi coding-agent sessions with direct 1:1 messaging, live status, and guided session handovers. Resolves live Herdr TUI and Herdr app locations and opens missing peer sessions in new Herdr project panes. |
| [**ogulcancelik/pi-extensions**](https://github.com/ogulcancelik/pi-extensions) | 580 | Extends Pi with overlays, parallel agent spawners, session recall, and direct Herdr pane control. |
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Wraps repositories with a file-backed workflow harness, typed guard hooks, and CodeGraph context for long-running Claude Code, Codex, and Pi tasks. Uses herdr-core (hc) as its peer-terminal runtime for agent dispatch, collaboration, and acceptance reviews. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Runs a lead agent and parallel coding lanes in Herdr TUI tabs, with resource guards and a gated merge workflow. |
| [**boadij/pi-herdsman**](https://github.com/boadij/pi-herdsman) | 245 | Delegates work to asynchronous Pi agents in Herdr TUI, with nested delegation and fleet supervision. |
| [**wanshuiyin/SuperARIS**](https://github.com/wanshuiyin/SuperARIS) | 210 | Runs a persistent research team in Herdr with a lead agent and engineering and writing roles. |
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Provides reusable Agent Skills including hc-agent and herdr-agent for managing AI coding-agent worker fleets in the Herdr app and Herdr TUI. Keeps a root orchestrator pane while spawning, prompting, monitoring, and tearing down split workers. |
| [**chengyixu/oh-my-herdr**](https://github.com/chengyixu/oh-my-herdr) | 98 | Organizes Codex, Pi, and Claude Code profiles with persistent instructions in shared coding spaces using a separate Herdr-derived runtime. |
| [**joelhooks/pi-bellwether**](https://github.com/joelhooks/pi-bellwether) | 93 | Exposes Herdr agent, pane, and session controls as Pi slash commands and LLM tools. It provides reusable start, send, read, focus, and stop operations for higher-level Pi workflows. |
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs asynchronous Pi subagents and approval-based review workflows entirely inside Herdr. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Turns one Claude Code session into a coordinator that dispatches, monitors, and cleans up up to three parallel worker sessions in separate Git worktrees and Herdr app tabs. Includes a background fleet watcher, backlog tracking, a cleanup skill, and a companion Herdr layout. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Enforces an evidence-gated engineering workflow across Claude Code, Codex, Droid, Pi, and OpenCode with phase skills, task briefs, and a contract validator. Includes a Herdr socket adapter with guarded prompt delivery and a turn-based lead loop. |
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules recurring prompts and cron jobs that run agents in fresh Herdr worktrees. It supports task-specific MCP settings, collision protection, persistent run history, and a live monitoring board. |
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches coding agents to run background work, communicate with peers and operate across machines using herdr-core. |

### Official Herdr projects and skill

*5 projects. Core runtimes, desktop and terminal interfaces, official layouts, and installation packages maintained by the Herdr team.*

| Project | Stars | What it does |
|---|--:|---|
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,713 | Runs the official Herdr desktop app for terminals and coding agents on macOS, Windows, and Linux. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,002 | Runs persistent terminals and coding agents through the herdr-core runtime, with commands to start, message and wait for work on local or remote machines. |
| [**herdrdev/herdr**](https://github.com/herdrdev/herdr) | 53,700 | Runs the official Herdr TUI for organizing agents and terminals. The official [SKILL.md](https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md) teaches agents to control its workspaces, tabs, and panes. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 34 | Shows a collection of Herdr app window layouts including Board, Chat, Mission, Pasture and Threads, plus a tmux-style prefix mod. |
| [**herdrdev/herdr-nix**](https://github.com/herdrdev/herdr-nix) | 29 | Installs hash-verified Herdr TUI release binaries through Nix and offers a Cachix binary cache. |

### Skills that teach agents to operate Herdr

*6 projects. Installable agent skills and rule sets that teach coding agents how to control panes, tabs, and herdr-core sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches coding agents to run background work, communicate with peers and operate across machines using herdr-core. |
| [**bext1998/herdr-core-skills**](https://github.com/bext1998/herdr-core-skills) | 9 | Provides an Agent Skill, specification, and drop-in rule set teaching coding agents how to run persistent terminals and manage layouts with hc and herdr-app across macOS, Linux, Windows, and WSL. |
| [**yangyang0507/herdr-skill**](https://github.com/yangyang0507/herdr-skill) | 3 | Refines Herdr agent coordination by replacing vague status polling with output markers and structured messages. Messages include sender, reply target, and task type, and a dependency-free `herdr-msg` Bash helper is included. |
| [**promovaweb/herdrfy**](https://github.com/promovaweb/herdrfy) | 3 | Teaches Claude Code, Codex, and OpenCode agents to detect their active surface and orchestrate panes, tabs, and sibling agents across both Herdr TUI and the Herdr app via hc. Includes reference guides, installation prompts, and automated skill tests in Portuguese. |

**[All 6 projects →](catalog/01-run-and-orchestrate.md#skills-that-teach-agents-to-operate-herdr)**

### Orchestration skills for lead agents

*15 projects. Agent skills and runbooks that let a coordinator session spawn, steer, and verify worker agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Provides reusable Agent Skills including hc-agent and herdr-agent for managing AI coding-agent worker fleets in the Herdr app and Herdr TUI. Keeps a root orchestrator pane while spawning, prompting, monitoring, and tearing down split workers. |
| [**digitaltracer/agent-skills**](https://github.com/digitaltracer/agent-skills) | 6 | Provides Claude Code skills including council, which coordinates planning, implementation, and cross-review across Claude, Codex, and OpenCode tabs in Herdr or herdr-core. Also includes skills for commits, pull requests, review triage, and CI failure diagnosis. |
| [**eteplus/agent-workbench**](https://github.com/eteplus/agent-workbench) | 2 | Defines a multi-agent workflow where Claude Code or Pi acts as Main and delegates sub-tasks to Pi agents through Herdr. Covers task grading, model routing and review gates; docs are Chinese. |
| [**conscientiousness/herdr-pstack-orchestrator**](https://github.com/conscientiousness/herdr-pstack-orchestrator) | 2 | Adds Agent Skills for running visible multi-model coding teams across Pi, Codex and Claude Code in Herdr panes. Adds pstack review loops with a controller and workers. |
| [**friendsfriend/agentic-coding · herdr-manager**](https://github.com/friendsfriend/agentic-coding/tree/main/agent-definitions/skills/herdr-manager) | 1 | Teaches an agent to manage OpenSpec implementation workspaces through Herdr TUI. |
| [**Hariketsu/herdr-orch**](https://github.com/Hariketsu/herdr-orch) | 1 | Teaches coordinator agents to orchestrate external Codex and Antigravity CLI workers through herdr-core (hc) with bounded delegation, worktree isolation, and independent verification. Includes modular model-profile reference cards. |

**[All 15 projects →](catalog/01-run-and-orchestrate.md#orchestration-skills-for-lead-agents)**

### Lead-agent coordinators with worker tabs

*10 projects. Coordinators where a lead session dispatches parallel workers into separate tabs and isolated Git worktrees.*

| Project | Stars | What it does |
|---|--:|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,221 | Supervises coding agents in separate Herdr TUI tabs and isolated Git worktrees. Supports Claude Code, Pi, Codex, OpenCode, and other agent harnesses. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Runs a lead agent and parallel coding lanes in Herdr TUI tabs, with resource guards and a gated merge workflow. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Turns one Claude Code session into a coordinator that dispatches, monitors, and cleans up up to three parallel worker sessions in separate Git worktrees and Herdr app tabs. Includes a background fleet watcher, backlog tracking, a cleanup skill, and a companion Herdr layout. |
| [**andrebrov/drover**](https://github.com/andrebrov/drover) | 10 | Coordinates Claude Code, Codex and other agents in Herdr TUI with task dispatch, isolated worktrees and cross-harness review. |
| [**selimdizer/lonca**](https://github.com/selimdizer/lonca) | 6 | Runs a lead-and-lane multi-agent workflow where one planner dispatches Claude Code, Codex, OpenCode, and other agents into visible Herdr tabs and isolated Git worktrees. Enforces command shims, cross-model reviews, security checks, and risk-tiered pull-request merge gates with optional night mode. |

**[All 10 projects →](catalog/01-run-and-orchestrate.md#lead-agent-coordinators-with-worker-tabs)**

### Fleet control planes and CLI harnesses

*11 projects. Command-line control planes and harnesses for launching, supervising, and recovering multi-agent fleets.*

| Project | Stars | What it does |
|---|--:|---|
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 23 | Monitors live agent output and orchestrates multi-agent workspaces across Herdr, OpenCode, and Claude sessions. |
| [**mupt-ai/context-drop**](https://github.com/mupt-ai/context-drop) | 20 | Provides a Herdr-backed meta-harness for orchestrating autonomous coding agents. |
| [**ShenghaiWang/helm**](https://github.com/ShenghaiWang/helm) | 2 | Provides an agent harness on top of Herdr for coordinating coding workflows. |
| [**hkandala/orchestratr**](https://github.com/hkandala/orchestratr) | 2 | Runs and schedules Claude, Codex, and other coding agents in Herdr through a CLI, TypeScript SDK, or installable skill. |
| [**floor/teamcli**](https://github.com/floor/teamcli) | 2 | Runs a roster of agents from different vendors as a team in Herdr panes from a Node CLI. Watches for idle seats and nudges the operator. |

**[All 11 projects →](catalog/01-run-and-orchestrate.md#fleet-control-planes-and-cli-harnesses)**

### Role-based agent teams with planners and reviewers

*13 projects. Multi-agent workflows that split work across dedicated planner, builder, and reviewer roles.*

| Project | Stars | What it does |
|---|--:|---|
| [**wanshuiyin/SuperARIS**](https://github.com/wanshuiyin/SuperARIS) | 210 | Runs a persistent research team in Herdr with a lead agent and engineering and writing roles. |
| [**zanuartri/herdr-rig**](https://github.com/zanuartri/herdr-rig) | 11 | Uses a manager agent to dispatch tickets to workers and reviewers in Herdr TUI or the Herdr app, with an optional desktop board. |
| [**TheMickeyDodger/dodging-infinity**](https://github.com/TheMickeyDodger/dodging-infinity) | 3 | Coordinates Herdr engineering agents around approved missions, tracking progress, review evidence, and delivery decisions. |
| [**GenaroSalomone/foreman**](https://github.com/GenaroSalomone/foreman) | 3 | Runs coding agents in two separated roles on Herdr TUI or the Herdr app: a read-only planner that writes task briefs and isolated worktree executors that build and report back without polling. Supports Claude Code, Pi, and Antigravity with automated reviews, secret guards, and a cockpit mod. |
| [**Taimoorkhan1122/herdr-crew**](https://github.com/Taimoorkhan1122/herdr-crew) | 3 | Coordinates role-based coding agent teams in Herdr app tabs using a Lead agent, a Manager agent, isolated Git worktrees, and a shared tsk board. Supports Claude Code, OpenCode, and Command Code with declarative agent profiles and review-gated workflows. |

**[All 13 projects →](catalog/01-run-and-orchestrate.md#role-based-agent-teams-with-planners-and-reviewers)**

### Agent team definitions and role profiles

*4 projects. Declarative team configs and role profile kits for launching repeatable agent crews.*

| Project | Stars | What it does |
|---|--:|---|
| [**chengyixu/oh-my-herdr**](https://github.com/chengyixu/oh-my-herdr) | 98 | Organizes Codex, Pi, and Claude Code profiles with persistent instructions in shared coding spaces using a separate Herdr-derived runtime. |
| [**sodam-ai/SoDam-Herdr-Orchestration-Kit**](https://github.com/sodam-ai/SoDam-Herdr-Orchestration-Kit) | 5 | Manages Markdown role definitions for multiple Claude Code windows in Herdr on Windows, generating role cards, tab plans, and portable export bundles with automatic backups. Includes a PowerShell management tool and an optional Herdr app panel. |
| [**rarce/herdr-crew**](https://github.com/rarce/herdr-crew) | 4 | Starts Claude Code, Codex and Pi roles in Herdr TUI tabs from a versioned crew file and shows a status board. |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#agent-team-definitions-and-role-profiles)**

### Subagent spawning, routing and task delegation

*8 projects. Tools that route tasks, spawn subagent panes, and return results to a parent coding session.*

| Project | Stars | What it does |
|---|--:|---|
| [**scotthuang/agent-knock-knock**](https://github.com/scotthuang/agent-knock-knock) | 7 | Lets OpenClaw, Pi or DeepSeek Harness delegate to existing Claude Code and Codex sessions in Herdr TUI and follow their progress. |
| [**justn-hyeok/brgr**](https://github.com/justn-hyeok/brgr) | 5 | Lets a Codex or Claude Code session hand tasks to Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, Pi, and other workers in split Herdr panes, answering their trust and update prompts. Each result comes back sealed for the lead agent to accept or reject; deciding closes the pane and removes the worktree when nothing would be lost. |
| [**arvkonstantin/herdr-codex-subagents**](https://github.com/arvkonstantin/herdr-codex-subagents) | 4 | Opens temporary read-only Herdr panes for Codex subagents and closes them when their work finishes. |
| [**sirkirby/routr**](https://github.com/sirkirby/routr) | 4 | Routes coding tasks to Claude Code, Codex, Cursor, Antigravity and Kiro workers in Herdr TUI panes or Herdr app tabs. |

**[All 8 projects →](catalog/01-run-and-orchestrate.md#subagent-spawning-routing-and-task-delegation)**

### Cross-machine agent clusters and meshes

*4 projects. Bridges, clusters, and meshes that dispatch and connect agents across multiple machines or shared rooms.*

| Project | Stars | What it does |
|---|--:|---|
| [**runchr-works/herdr-mesh**](https://github.com/runchr-works/herdr-mesh) | 15 | Connects multiple Herdr instances into a coordinated mesh over Model Context Protocol. |
| [**vibegui/vibebook.dev · herdr-plugin**](https://github.com/vibegui/vibebook.dev/tree/main/herdr-plugin) | 7 | Connects Vibebook rooms to Herdr TUI and opens a Claude Code session for each room. |
| [**quangdang46/herdr_cluster**](https://github.com/quangdang46/herdr_cluster) | 2 | Spawns, prompts, and monitors coding agents across macOS, Linux, Windows, and WSL2 workers from one controller CLI over mutual TLS using Herdr's NDJSON socket API. Supports zero-config pairing, resource-aware worker selection, and JSON output for agent orchestration. |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#cross-machine-agent-clusters-and-meshes)**

### Peer messaging, mailboxes and context handoffs

*9 projects. Mailboxes, relays, and context bridges for direct agent-to-agent messaging and session handovers.*

| Project | Stars | What it does |
|---|--:|---|
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 630 | Connects Pi coding-agent sessions with direct 1:1 messaging, live status, and guided session handovers. Resolves live Herdr TUI and Herdr app locations and opens missing peer sessions in new Herdr project panes. |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 40 | Connects Pi, Claude Code, Codex, Copilot, OMP, and Antigravity sessions in Herdr or tmux so they can address, message, and open visible siblings without sharing auth, tools, or transcripts. Includes a Herdr integration for pi and Claude Code. |
| [**alepar/herdr-threads**](https://github.com/alepar/herdr-threads) | 6 | Sends durable messages between Claude Code, Codex, Antigravity and Hermes agents across Herdr TUI sessions and machines. |
| [**quangdang46/herdr_cross_session_messaging**](https://github.com/quangdang46/herdr_cross_session_messaging) | 2 | Gives coding agents in the same Herdr project a SQLite-backed message pool for peer discovery, threaded messages, and automatic delivery retries via a local router daemon. Ships as a Rust CLI, Unix-socket client, Herdr TUI plugin, and agent skill. |
| [**fuad-daoud/relay**](https://github.com/fuad-daoud/relay) | 1 | Automates the plan/report handoff between planner and builder AI coding agent panes running under herdr. |

**[All 9 projects →](catalog/01-run-and-orchestrate.md#peer-messaging-mailboxes-and-context-handoffs)**

### Fleet monitoring dashboards and human-decision queues

*6 projects. Live status boards and attention queues that surface blocked agents and pending human decisions.*

| Project | Stars | What it does |
|---|--:|---|
| [**mohseenrm/zj-agent-mob**](https://github.com/mohseenrm/zj-agent-mob) | 12 | Monitors coding agent fleets with Herdr-inspired workflows and pane observation. |
| [**RamonsDka/gs3-sidebar**](https://github.com/RamonsDka/gs3-sidebar) | 9 | Shows a read-only sidebar for Pi and Gentle Shell in Herdr TUI, including agent status, context, Git and subagents. |
| [**zyrre/corgi**](https://github.com/zyrre/corgi) | 1 | Shows a dashboard card per project in Herdr with its supervisor's latest message and worker states, naming every blocked worker. Adds a supervisor that runs them and an Omarchy bar widget. |
| [**orascope/herdr-tower**](https://github.com/orascope/herdr-tower) | 0 | Shows on one screen which Claude Code, Codex, Gemini, and opencode agents in Herdr TUI are working, waiting for you, or finished. Requires Herdr TUI 0.9.0 or newer. |

**[All 6 projects →](catalog/01-run-and-orchestrate.md#fleet-monitoring-dashboards-and-human-decision-queues)**

### Code review and builder-reviewer agent pairs

*4 projects. Paired agent workflows that debate plans, check diffs, and run automated pull-request reviews.*

| Project | Stars | What it does |
|---|--:|---|
| [**captjt/rex-reviewer**](https://github.com/captjt/rex-reviewer) | 11 | Automates multi-agent GitHub pull-request reviews on top of herdr-core or Rex when a review is requested. Checks out each PR into isolated worktrees for parallel Codex or Claude Code reviewers, verifies findings with a checker agent, and queues checked reviews via a macOS menu bar app. |
| [**JlassiRafet/IGRIS**](https://github.com/JlassiRafet/IGRIS) | 4 | Coordinates a builder agent and a separate reviewer agent in Herdr panes and isolated git worktrees, gating completion on a user-chosen test command. Walks through setup, tool checks, and config review in a six-step terminal UI. |
| [**HYPERVAPOR/herdr-pair-coding**](https://github.com/HYPERVAPOR/herdr-pair-coding) | 1 | Runs worker and reviewer agent pairs in Herdr panes, each pair in its own worktree, with a watchdog that keeps the pair moving. Installs as agent skills and works with pi. |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#code-review-and-builder-reviewer-agent-pairs)**

### Task pipelines and review-gated workflows

*8 projects. Structured multi-stage coding pipelines that move tasks from plan to pull request through approval gates.*

| Project | Stars | What it does |
|---|--:|---|
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Wraps repositories with a file-backed workflow harness, typed guard hooks, and CodeGraph context for long-running Claude Code, Codex, and Pi tasks. Uses herdr-core (hc) as its peer-terminal runtime for agent dispatch, collaboration, and acceptance reviews. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Enforces an evidence-gated engineering workflow across Claude Code, Codex, Droid, Pi, and OpenCode with phase skills, task briefs, and a contract validator. Includes a Herdr socket adapter with guarded prompt delivery and a turn-based lead loop. |
| [**robi42/factory**](https://github.com/robi42/factory) | 4 | Runs Claude Code planning and building alongside Codex reviews in Herdr TUI, with Beads tracking tasks. |
| [**DanielFGray/foreman**](https://github.com/DanielFGray/foreman) | 2 | Dispatches coding agents across a task backlog through a pipeline you draw: author, review, and land, with approval gates. Includes a Herdr app pane that shows the pipeline and tasks. |

**[All 8 projects →](catalog/01-run-and-orchestrate.md#task-pipelines-and-review-gated-workflows)**

### Tracker-driven agent factories

*5 projects. Autonomous pipelines that watch GitHub or Jira issues and drive tasks through to pull requests.*

| Project | Stars | What it does |
|---|--:|---|
| [**freethinkel/shepherd**](https://github.com/freethinkel/shepherd) | 16 | Controls plane for coding agents on top of Herdr: tracker task in, pull request out. |
| [**tomoasleep/herdr-symphony**](https://github.com/tomoasleep/herdr-symphony) | 3 | Reads issues from GitHub Projects, creates `gwq` worktrees, and runs one OpenCode agent per issue inside Herdr workspaces. |
| [**eeshdarthvader/kiln**](https://github.com/eeshdarthvader/kiln) | 2 | Watches labeled GitHub issues and Jira tickets to run a multi-stage Claude Code pipeline through planning, implementation, review, and pull requests inside Dockerized Herdr terminals. Enforces configurable autonomy policies with a web dashboard for approvals and live stage tracking. |

**[All 5 projects →](catalog/01-run-and-orchestrate.md#tracker-driven-agent-factories)**

### Issue and pull-request browsers that launch agents

*4 projects. Terminal and app browsers for GitHub and Linear that spin up agent worktrees from issues and PRs.*

| Project | Stars | What it does |
|---|--:|---|
| [**mrolafsson/herdr-linear**](https://github.com/mrolafsson/herdr-linear) | 10 | Browses Linear issues and starts agents in issue worktrees from the Herdr app or a Herdr TUI popup. |
| [**mrolafsson/herdr-github**](https://github.com/mrolafsson/herdr-github) | 8 | Reviews and manages GitHub pull requests and starts agents in PR worktrees from the Herdr app or a Herdr TUI popup. |
| [**kukv/octoscope**](https://github.com/kukv/octoscope) | 4 | Adds GitHub issue and pull-request management to Herdr, including review, tracking, and assignment of GitHub work to agent tabs from inside the terminal. |

**[All 4 projects →](catalog/01-run-and-orchestrate.md#issue-and-pull-request-browsers-that-launch-agents)**

### Kanban and shared task boards for agents

*5 projects. Shared task boards and ledgers that track agent claims, progress, and blocked work.*

| Project | Stars | What it does |
|---|--:|---|
| [**philals/mission-control-capcom**](https://github.com/philals/mission-control-capcom) | 1 | Breaks a Jira story into PR-sized tasks and shows tasks, draft PRs and CI stages on a terminal board. An optional Herdr plugin opens the board by key and launches agents in Herdr panes. |
| [**jellespijker/herdr-kanban**](https://github.com/jellespijker/herdr-kanban) | 1 | Coordinates multi-colleague and multi-agent work on a shared GitHub branch through a GitHub Projects v2 Kanban board in both the Herdr desktop app and Herdr TUI. Creates per-ticket worktrees, enforces conflict-free issue claims, warns on overlapping file edits, and supports Claude Code, Codex, OpenCode, Gemini CLI, Copilot CLI, and Antigravity. |
| [**yuanying/herdr-tasks**](https://github.com/yuanying/herdr-tasks) | 1 | Supervises task execution from start to finish across Herdr workspaces and worktrees. |

**[All 5 projects →](catalog/01-run-and-orchestrate.md#kanban-and-shared-task-boards-for-agents)**

### Scheduled agent routines and cron jobs

*8 projects. Schedulers and cron runners that launch recurring agent tasks on a timer or webhook.*

| Project | Stars | What it does |
|---|--:|---|
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules recurring prompts and cron jobs that run agents in fresh Herdr worktrees. It supports task-specific MCP settings, collision protection, persistent run history, and a live monitoring board. |
| [**bon5co/bermuda**](https://github.com/bon5co/bermuda) | 13 | Schedules jobs as interactive agents in dedicated Herdr splits. It supports multi-step workflows, shared append-only discussion logs, and exclusive resource claims that remain valid across temporary sessions. |
| [**mikedclarke/herdr-shepherd**](https://github.com/mikedclarke/herdr-shepherd) | 8 | Runs cron routines, heartbeats, and recurring automation scripts in visible Herdr workspaces so background maintenance remains easy to inspect. |
| [**kimsuhan/herdr-scheduler**](https://github.com/kimsuhan/herdr-scheduler) | 5 | Schedules recurring agent prompts and JS watcher scripts directly inside a Herdr app panel without an external daemon, cron job, or CLI. Displays a past-and-upcoming timeline, per-day run history, and runs agents in the background, a space tab, or a dedicated Git worktree. |

**[All 8 projects →](catalog/01-run-and-orchestrate.md#scheduled-agent-routines-and-cron-jobs)**

### Prompt queues, wake-ups and event triggers

*5 projects. Tools that queue follow-up prompts, keep panes active, and wake agents on pane output or shell rules.*

| Project | Stars | What it does |
|---|--:|---|
| [**cantona/herdr-triggers**](https://github.com/cantona/herdr-triggers) | 3 | Watches Herdr TUI panes and Herdr app terminals for regular expressions you configure and acts on a match: types into the pane, posts a notification, runs a script, or marks the tab. One triggers.toml serves both, with secrets kept in a mode-0600 file. |
| [**Wormav/herdr-queue**](https://github.com/Wormav/herdr-queue) | 1 | Lets you draft, reorder and queue prompts in a dedicated terminal panel beside an agent in Herdr TUI, then send the one you want. |
| [**myxaluch/herdr-agent-watch**](https://github.com/myxaluch/herdr-agent-watch) | 1 | Polls user-defined shell rules from a Herdr app mod and starts Claude Code or Codex agents in isolated Git worktrees when events occur. Ships with GitHub pull-request rules for requested reviews, PR comments, merges, and conflicts, displaying active runs in a bottom strip. |

**[All 5 projects →](catalog/01-run-and-orchestrate.md#prompt-queues-wake-ups-and-event-triggers)**

### Pi subagents and Herdr control extensions

*6 projects. Pi extensions that spawn subagents in Herdr panes and expose pane controls as slash commands or tools.*

| Project | Stars | What it does |
|---|--:|---|
| [**ogulcancelik/pi-extensions**](https://github.com/ogulcancelik/pi-extensions) | 580 | Extends Pi with overlays, parallel agent spawners, session recall, and direct Herdr pane control. |
| [**joelhooks/pi-bellwether**](https://github.com/joelhooks/pi-bellwether) | 93 | Exposes Herdr agent, pane, and session controls as Pi slash commands and LLM tools. It provides reusable start, send, read, focus, and stop operations for higher-level Pi workflows. |
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs asynchronous Pi subagents and approval-based review workflows entirely inside Herdr. |
| [**July24/pier**](https://github.com/July24/pier) | 9 | Adds a todo loop and interactive Pi subagents backed by herdr-core terminals, optionally displayed in the Herdr app. |

**[All 6 projects →](catalog/01-run-and-orchestrate.md#pi-subagents-and-herdr-control-extensions)**

### Pi foremen and crews that coordinate workers

*5 projects. Multi-agent Pi supervisors that launch, coordinate, and monitor worker crews in Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**boadij/pi-herdsman**](https://github.com/boadij/pi-herdsman) | 245 | Delegates work to asynchronous Pi agents in Herdr TUI, with nested delegation and fleet supervision. |
| [**tobi/pi-herdr-workers**](https://github.com/tobi/pi-herdr-workers) | 16 | Opens Pi worker agents in neighboring Herdr TUI panes with `/team`, loop wakeups, and monitor tools. |
| [**MikkelKappelPersson/pi-shepherd**](https://github.com/MikkelKappelPersson/pi-shepherd) | 9 | Launches and coordinates specialized Pi agents in visible Herdr TUI panes, with shared fieldnotes for context. |

**[All 5 projects →](catalog/01-run-and-orchestrate.md#pi-foremen-and-crews-that-coordinate-workers)**

---

## 2. Herdr app layouts and themes

*434 projects in 16 subcategories. Full-window layouts, scenes and color themes for the Herdr desktop app.* Full list: [catalog/02-herdr-app-layouts.md](catalog/02-herdr-app-layouts.md).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 79 | Turns the Herdr app into a pixel-art night engineering office where spaces become building floors, machines become metro lines, and each coding agent sits as a pet at a desk. Includes desk drag-and-drop, idle break animations, and a team status bar. |
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 58 | Adds the Estro layout and a collection of Herdr app mods for Git, files, tabs, settings, Linear, pull requests, staged agent runs and Mac automation. |
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 47 | Turns the Herdr app into a pixel RPG with agent portraits, status bars, and machine buildings. |
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 41 | Collects the Over9k layout and launcher, sidebar, switcher, timeline, to-do, and usage mods for the Herdr app. |
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 40 | Frames the Herdr app terminal in a high-fantasy MMO style with a pixel-art village that reflects agent activity, with Claude Code and OpenCode activity hooks. |
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Shows agents as animated Pokémon in the Herdr app and lets users jump to an agent by clicking its sprite. |
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 29 | Adds the Kanso horizontal-agent layout plus Markdown panel and editor-launcher mods to the Herdr app. |
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 26 | Adds an Omarchy-inspired Herdr app layout with tiled terminals, agent status, quota, Git panels, themes and wallpapers. |
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 25 | Replaces the Herdr app tab bar with a keyboard-driven layout featuring an Alt+F search sheet for pinned places, spaces, worktrees, and agents. Groups sidebar agents by attention state above terminals and nested worktrees, with a compact icon rail. |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 22 | Shows coding agents as animated coworkers above Herdr app terminals and jumps to their sessions when clicked. |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 18 | Collects Board, LCARS, and Slate layouts for organizing agents and workspaces in the Herdr app. |
| [**carstenlucke/herdr-roundup**](https://github.com/carstenlucke/herdr-roundup) | 16 | Adds the Roundup layout for the Herdr app with custom file browsing, preview, themes, and keyboard shortcuts. |
| [**CHO-kr/frieren**](https://github.com/CHO-kr/frieren) | 15 | Adds a Windows Herdr app layout for multiple Claude Code and Codex accounts, session lists, and usage gauges. The interface is in Korean. |
| [**Dan4eck/herdr-prodsovet**](https://github.com/Dan4eck/herdr-prodsovet) | 14 | Adds the PA-Advanced and PA-Light Herdr app layouts for macOS and Windows with a combined project, worktree, and session sidebar, animated mascots, and English or Russian UI. Includes side panels for files, ripgrep search, Git, GitHub, Issues, and session forking. |
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 14 | Applies a dark frosted-glass layout to the Herdr app with translucent rounded cards, space-grouped agents, and restyled pane headers and notifications. Adds an Appearance dialog for switching glass opacity, background images, and stock or glass components. |
| [**CarlosHPlata/herdr-termlink**](https://github.com/CarlosHPlata/herdr-termlink) | 14 | Styles the Herdr app as a retro NASA-punk mission-control console with neon borders, a telemetry header, pixel-sprite agents, and a collapsible machines-to-spaces rail. Includes a keyboard-driven Files and Changes panel that opens files in an editor or read-only viewer tab. |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 13 | Turns Herdr app agents into animated pixel-art Fellowship characters with rare variants and maps spaces to Middle-earth realms. Switches light and dark themes between the Shire and Mordor and adds character-themed notifications, status counts, and alert sounds. |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 13 | Displays Herdr app agents as animated Pokémon with selectable forms, status reactions, and seasonal scenery. |
| [**vib-z/tremor**](https://github.com/vib-z/tremor) | 10 | Gives the Herdr app on macOS a calmer layout with a machine-filtered workspace tree, a live factory map of running agents, and per-machine quota bars. Lets you flip any Claude Code or Codex pane between terminal output and a readable chat view. |
| [**mukiwu/herdr-crew-rpg**](https://github.com/mukiwu/herdr-crew-rpg) | 10 | Displays dispatched agents as pixel-art characters in a Herdr app sidebar and battle scene with status and quota information. |

### Herdr app multi-layout packs

*18 projects. Repositories that collect several complete Herdr app layouts, each installable on its own.*

| Project | Stars | What it does |
|---|--:|---|
| [**herunan/herdr-over9k**](https://github.com/herunan/herdr-over9k) | 41 | Collects the Over9k layout and launcher, sidebar, switcher, timeline, to-do, and usage mods for the Herdr app. |
| [**jkuepker/herdr-layouts**](https://github.com/jkuepker/herdr-layouts) | 18 | Collects Board, LCARS, and Slate layouts for organizing agents and workspaces in the Herdr app. |
| [**lamngockhuong/termote-herdr-layouts**](https://github.com/lamngockhuong/termote-herdr-layouts) | 2 | Adds three Herdr app layouts in the Termote neutral, terminal and native styles. Pane headers can open the pane in Termote, copy its link or show a QR code for a phone. |
| [**xdays/herdr-app**](https://github.com/xdays/herdr-app) | 1 | Collects personal Herdr app layouts and mods, including a buddy-list window where coding agents appear as teammates you message. |
| [**newtonmunene99/herdrobe**](https://github.com/newtonmunene99/herdrobe) | 1 | Collects ready-made layouts for the Herdr app, each in its own folder laid out like the config directory. Includes a VS Code-style outfit with an inbox variant. |
| [**billyhunt/herdr-lisa**](https://github.com/billyhunt/herdr-lisa) | 1 | Gives the Herdr app two neon 90s school-supplies layouts, Day and Dusk, with matching oh-my-pi themes, installed by one script. |

**[All 18 projects →](catalog/02-herdr-app-layouts.md#herdr-app-multi-layout-packs)**

### Herdr app compact sidebar and borderless window layouts

*32 projects. Layouts that rearrange the window chrome into compact, borderless or card-style sidebars, rails and tab strips.*

| Project | Stars | What it does |
|---|--:|---|
| [**jlopezlira/herdr-kanso**](https://github.com/jlopezlira/herdr-kanso) | 29 | Adds the Kanso horizontal-agent layout plus Markdown panel and editor-launcher mods to the Herdr app. |
| [**tahadx/workspace**](https://github.com/tahadx/workspace) | 25 | Replaces the Herdr app tab bar with a keyboard-driven layout featuring an Alt+F search sheet for pinned places, spaces, worktrees, and agents. Groups sidebar agents by attention state above terminals and nested worktrees, with a compact icon rail. |
| [**vib-z/tremor**](https://github.com/vib-z/tremor) | 10 | Gives the Herdr app on macOS a calmer layout with a machine-filtered workspace tree, a live factory map of running agents, and per-machine quota bars. Lets you flip any Claude Code or Codex pane between terminal output and a readable chat view. |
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
| [**munza/herdr-mods**](https://github.com/munza/herdr-mods) | 58 | Adds the Estro layout and a collection of Herdr app mods for Git, files, tabs, settings, Linear, pull requests, staged agent runs and Mac automation. |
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

*17 projects. Whole-window layouts built around a calm graphite, charcoal or near-black look with few colors, square corners and a quiet sidebar.*

| Project | Stars | What it does |
|---|--:|---|
| [**realtonypark/herdr-factory**](https://github.com/realtonypark/herdr-factory) | 9 | Applies a near-black borderless layout to the Herdr app featuring a halftone dusk home screen with a prompt composer, recency-grouped session lists, and hover pane headers. Includes a dark theme and a status-line toggle for the Files and Changes panel. |
| [**othavi0/noctua-layout**](https://github.com/othavi0/noctua-layout) | 5 | Adds a graphite Herdr app layout with colored space cards, agent status indicators and Git information. |
| [**iampedii/afterhours**](https://github.com/iampedii/afterhours) | 4 | Styles the Herdr app with a dark terracotta layout whose tab bar displays a live audio-reactive dot-matrix equalizer and dancing pixel figures. Includes a collapsing icon-rail sidebar, attention-grouped agents, and a file tree panel. |
| [**0OZ/coss-design**](https://github.com/0OZ/coss-design) | 3 | Dresses the Herdr app in a calm neutral dark layout inspired by shadcn dashboard-01, with one rounded card for the work area and a dashboard-style sidebar. |
| [**cybertron288/herdr-nightfall**](https://github.com/cybertron288/herdr-nightfall) | 1 | Gives the Herdr app a graphite whole-window layout with a 300px sidebar of search and two-line space cards, plus a CI dashboard mod. |
| [**yych42/herdr-layout-cli**](https://github.com/yych42/herdr-layout-cli) | 1 | Gives the Herdr app a square, text-first layout in Departure Mono with a single dark colour and no rounding, so the window resembles the terminal UI. |

**[All 17 projects →](catalog/02-herdr-app-layouts.md#herdr-app-dark-and-monochrome-minimal-layouts)**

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

*28 projects. Layouts that draw the sidebar, tabs and panes as rounded floating cards, translucent glass or neon islands.*

| Project | Stars | What it does |
|---|--:|---|
| [**CodeyPacker/herdr-mods**](https://github.com/CodeyPacker/herdr-mods) | 15 | Adds the Islands Herdr app layout and mods for workspace jumping, process control and agent-guided code tours. |
| [**noah4520/herdr-glass**](https://github.com/noah4520/herdr-glass) | 14 | Applies a dark frosted-glass layout to the Herdr app with translucent rounded cards, space-grouped agents, and restyled pane headers and notifications. Adds an Appearance dialog for switching glass opacity, background images, and stock or glass components. |
| [**Hon-Lu/herdr-huntaway**](https://github.com/Hon-Lu/herdr-huntaway) | 5 | Adds the Huntaway frosted-card layout for the Herdr app along with separately installable mods for a file browser, a New space folder picker, and a waiting-agent inbox bell. Supports light and dark themes, terminal address copying, and remote SSH folder browsing. |
| [**Calonca/herdr-orbit-look**](https://github.com/Calonca/herdr-orbit-look) | 3 | Gives the Herdr app a dark glassy look over a generated space picture, with a color and symbol for each space. |
| [**dtellz/dtellz-dark-islands**](https://github.com/dtellz/dtellz-dark-islands) | 2 | Adds a dark Herdr app layout with separate rounded cards for Spaces, Agents, terminals and the status bar, using the dtellz-dark palette. |
| [**NA29/na29s-islands**](https://github.com/NA29/na29s-islands) | 2 | Lays out the Herdr app on macOS with a numbered workspace sidebar, rounded islands for tabs, panes and status, and a vim-style go-to menu. |
| [**Yofukashiya/herdr-islands**](https://github.com/Yofukashiya/herdr-islands) | 2 | Draws every part of the Herdr app window as a rounded card floating over a dark indigo grid. |
| [**dragonguy888/herdr-holiday-layout**](https://github.com/dragonguy888/herdr-holiday-layout) | 2 | Adds a Christmas and New Year Herdr app layout with translucent glass panes over a snowy night backdrop, glowing fairy lights, and a holiday countdown status bar. |

**[All 28 projects →](catalog/02-herdr-app-layouts.md#herdr-app-glass-islands-and-floating-card-layouts)**

### Herdr app layouts that imitate other desktops, apps and devices

*35 projects. Layouts that imitate another desktop, operating system, application or device, such as NeXTSTEP, Windows 7, BeOS, dwm, Lightroom or a drum machine.*

| Project | Stars | What it does |
|---|--:|---|
| [**shafiqimtiaz/herdr-omarchy**](https://github.com/shafiqimtiaz/herdr-omarchy) | 26 | Adds an Omarchy-inspired Herdr app layout with tiled terminals, agent status, quota, Git panels, themes and wallpapers. |
| [**hawkeyedesi/herdr-macintosh**](https://github.com/hawkeyedesi/herdr-macintosh) | 4 | Adds three classic-Macintosh Herdr app layouts, Platinum Color, Classic Black and White, and Midnight Platinum, with a bundled pixel font. |
| [**iampedii/looseleaf**](https://github.com/iampedii/looseleaf) | 3 | Restyles the Herdr app as a hand-drawn paper desk with torn-edge terminal pages, a ruled parchment sidebar, inked buttons, and highlighter tab indicators using SVG assets from Looseleaf. |
| [**attractify-logan/herdr-snowleopard**](https://github.com/attractify-logan/herdr-snowleopard) | 2 | Restyles the Herdr app as Mac OS X 10.6 with a menu bar, Aqua windows, a source list and a Dock, where menus and Dock icons run real Herdr commands. Marked beta. |
| [**evanhickman/herdr-layouts**](https://github.com/evanhickman/herdr-layouts) | 2 | Turns the Herdr app into a Roland TR-808 drum machine on the gruvbox palette, with tabs as colored step keys and agent status on LEDs. |
| [**kppv/herdr-mac-native**](https://github.com/kppv/herdr-mac-native) | 2 | Brings three macOS-inspired layouts (Mac Native, Mac Native Dark, and translucent Mac Native Glass) to the Herdr app with a shared set of five mods. Uses an inset sidebar card, segmented-control tabs, rounded terminal cards, and system blue accents. |
| [**yurseria/herdr-slack**](https://github.com/yurseria/herdr-slack) | 2 | Restyles the Herdr app as a Slack desktop workspace with git repositories as sidebar sections, worktrees as channels, and agent sessions as channel tabs. Renders Claude Code and Codex conversations as threaded chats with a formatting composer, themes, and a Korean UI. |
| [**pawann-2000/herdr-dwm**](https://github.com/pawann-2000/herdr-dwm) | 1 | Turns the Herdr app into a dwm-style desktop with a tag bar, tiled terminals, a file tree and a sessions and agents sidebar. |
| [**cunderw/herdr-nextstep**](https://github.com/cunderw/herdr-nextstep) | 1 | Restyles the Herdr app as a NeXTSTEP 3 desktop with a vertical main menu, tabs as miniwindows and a dock. |

**[All 35 projects →](catalog/02-herdr-app-layouts.md#herdr-app-layouts-that-imitate-other-desktops-apps-and-devices)**

### Herdr app cyberpunk, sci-fi and anime layouts

*48 projects. Layouts with neon, HUD, mecha and space-ship styling where agents appear as units, drones or crew.*

| Project | Stars | What it does |
|---|--:|---|
| [**CarlosHPlata/herdr-termlink**](https://github.com/CarlosHPlata/herdr-termlink) | 14 | Styles the Herdr app as a retro NASA-punk mission-control console with neon borders, a telemetry header, pixel-sprite agents, and a collapsible machines-to-spaces rail. Includes a keyboard-driven Files and Changes panel that opens files in an editor or read-only viewer tab. |
| [**Dylan0203/herdr-layout-eva**](https://github.com/Dylan0203/herdr-layout-eva) | 6 | Gives the Herdr app a late-90s command-center HUD look with cut-corner plates, live agent counts and seven-segment readouts of the host Mac CPU, memory, network and power. |
| [**tiago-peixoto/grand-fleet-herdr**](https://github.com/tiago-peixoto/grand-fleet-herdr) | 4 | Skins the Herdr app as a One Piece fleet where each space sails as an animated pirate ship and coding agents appear as crewmembers whose poses reflect their state. Optionally integrates with Firstmate to mark captain agents. |
| [**TwoD97/neon-borough**](https://github.com/TwoD97/neon-borough) | 3 | Adds a cyberpunk Herdr app layout with agent activity displays and panels for pull requests, file transfers, and secrets. |
| [**Jiqize/herdr-maid-adv**](https://github.com/Jiqize/herdr-maid-adv) | 3 | Turns the Herdr app into a visual-novel workspace where agent characters queue to speak when they finish or need input. |
| [**ball42/scruffyherdr**](https://github.com/ball42/scruffyherdr) | 3 | Dresses the Herdr app in eighteen day-and-night Star Wars scenes with an urgency rail, a Claude grid view, and color-blind-safe status indicators. Captures Claude Code session names, permission prompts, and context usage via hooks to let you answer directly from the rail. |
| [**BenGlasser/herdr-nightdrive**](https://github.com/BenGlasser/herdr-nightdrive) | 2 | Gives the Herdr app a cyberpunk synthwave layout with pulsing agent indicators and a Dash panel showing Claude Code usage as a car instrument cluster. |
| [**jpisgeek/nightwire**](https://github.com/jpisgeek/nightwire) | 2 | Styles the Herdr app with Static Noir terminal colors, translucent panels, and cyan and hot-pink cyberpunk accents. Adds a top fleet strip grouped by machine, space, session, and pane, subagent rows for hc runs, and an optional Git exchange panel. |
| [**migzepeda/herdr-shelter-v2**](https://github.com/migzepeda/herdr-shelter-v2) | 2 | Styles the Herdr app as a green-phosphor operations console with six view tiles, spinning working-agent gears, and Green, Sage, and Amber themes. Ships matching palettes for VS Code, Obsidian, Chrome, and Visual Studio. |
| [**tonbistudio/berserk-1998**](https://github.com/tonbistudio/berserk-1998) | 1 | Turns the Herdr app window into a Berserk 1990s anime war camp where agents become mercenary company members with painted portraits and spaces carry heraldic shields. |

**[All 48 projects →](catalog/02-herdr-app-layouts.md#herdr-app-cyberpunk-sci-fi-and-anime-layouts)**

### Herdr app pixel-art RPG, retro game and franchise layouts

*42 projects. Layouts that dress the window as a role-playing game, retro game or named game franchise, with agents as heroes or party members.*

| Project | Stars | What it does |
|---|--:|---|
| [**franky5440-afk/herdr-traveler**](https://github.com/franky5440-afk/herdr-traveler) | 47 | Turns the Herdr app into a pixel RPG with agent portraits, status bars, and machine buildings. |
| [**kevinpardo/world-of-codecraft**](https://github.com/kevinpardo/world-of-codecraft) | 40 | Frames the Herdr app terminal in a high-fantasy MMO style with a pixel-art village that reflects agent activity, with Claude Code and OpenCode activity hooks. |
| [**joaovitorwoliveira/herdr-middle-earth**](https://github.com/joaovitorwoliveira/herdr-middle-earth) | 13 | Turns Herdr app agents into animated pixel-art Fellowship characters with rare variants and maps spaces to Middle-earth realms. Switches light and dark themes between the Shire and Mordor and adds character-themed notifications, status counts, and alert sounds. |
| [**FunnyQ/herdr-layout-p5**](https://github.com/FunnyQ/herdr-layout-p5) | 7 | Styles the Herdr app after Persona 5 menus with red striped bars, slanted pane tops and agents shown as party cards with HP and SP. |
| [**raymondddenny/herdr-setup**](https://github.com/raymondddenny/herdr-setup) | 7 | Adds the Cozy Pixel Herdr app layout with a pixel-art sidebar grouping spaces and agents by machine as animated chibi characters across switchable Cozy and Christmas packs. Also bundles macOS image and PDF preview panes, a live iOS and Android simulator pane, and a Claude plan-usage meter. |
| [**murtuzaalisurti/herdr-pixel-layout**](https://github.com/murtuzaalisurti/herdr-pixel-layout) | 4 | Restyles the Herdr app as a retro pixel-art window with bitmap headings and square frames. Turns each agent into a card with a tiny scene showing whether it sleeps, works, finished or needs you. |
| [**cubha/herdr-pixel-quest**](https://github.com/cubha/herdr-pixel-quest) | 2 | Adds a pixel-art dungeon inventory layout and theme to the Herdr app with gold-framed panels and status gems. Plays 8-bit sounds when an agent needs you or finishes. |
| [**jzetterman/herdr-pixelherd**](https://github.com/jzetterman/herdr-pixelherd) | 1 | Gives the Herdr app a pixel-art sidebar in a DOS-style font that groups spaces and agents per machine and gives each agent an animal sprite. |
| [**rbkuhn/herdr-inferno**](https://github.com/rbkuhn/herdr-inferno) | 1 | Gives the Herdr app a dark gothic action-RPG look with spaces as realms in a torchlit dungeon sidebar. |
| [**PowershellNinja/herdr-aperture**](https://github.com/PowershellNinja/herdr-aperture) | 1 | Wraps Herdr app terminals in an Aperture Science Enrichment Center look with facility panels and an overseer that comments on agent activity. |

**[All 42 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-rpg-retro-game-and-franchise-layouts)**

### Herdr app pixel-art offices, buildings and coworker scenes

*26 projects. Layouts and mods that show agents as coworkers, residents or staff in a pixel-art office, building or city.*

| Project | Stars | What it does |
|---|--:|---|
| [**bnhan2710/pixel-hq**](https://github.com/bnhan2710/pixel-hq) | 79 | Turns the Herdr app into a pixel-art night engineering office where spaces become building floors, machines become metro lines, and each coding agent sits as a pet at a desk. Includes desk drag-and-drop, idle break animations, and a team status bar. |
| [**DustyPolk/herdr-office**](https://github.com/DustyPolk/herdr-office) | 22 | Shows coding agents as animated coworkers above Herdr app terminals and jumps to their sessions when clicked. |
| [**funny-it-worked-last-time-gsv/herdr-sit-and-watch**](https://github.com/funny-it-worked-last-time-gsv/herdr-sit-and-watch) | 6 | Adds a Herdr app sidebar that depicts agents as robots at their desks. |
| [**Skaanning/officetime**](https://github.com/Skaanning/officetime) | 4 | Fills the Herdr app window with a top-down pixel office where each local agent is a coworker at a desk and each space is a team. |
| [**s3kzk/herdr-rooms**](https://github.com/s3kzk/herdr-rooms) | 3 | Draws spaces as rooms in a pixel-art building where each agent shows as an occupant dressed for its status. Offers sidebar and top-bar variants. |
| [**trongkhoidev/uc-workspace**](https://github.com/trongkhoidev/uc-workspace) | 3 | Adds a Herdr app layout and companion mods that depict each coding agent as a pixel-art construction worker inside a multi-floor building. Assigns workers to repository floors by folder or terminal output, animates walking and status cues, and scales sprites by session token count. |
| [**Jiqize/herdr-kaiju**](https://github.com/Jiqize/herdr-kaiju) | 1 | Draws a pixel-art isometric city in the Herdr app sidebar where each space is a building and each agent is a small monster that reflects its status. |
| [**kamikuo/herdr-moe-office**](https://github.com/kamikuo/herdr-moe-office) | 1 | Draws a strip across the top of the Herdr app where each agent is an animated character at a desk that types, waves for help, cheers or naps by agent state. Includes an install script and README in three languages. |

**[All 26 projects →](catalog/02-herdr-app-layouts.md#herdr-app-pixel-art-offices-buildings-and-coworker-scenes)**

### Herdr app animated pets, creatures and farm scenes

*35 projects. Layouts and mods that turn each agent into an animated pet, Pokemon, blob or farm animal that reacts to its status.*

| Project | Stars | What it does |
|---|--:|---|
| [**mathieucroset/herdr-pokemon-agents**](https://github.com/mathieucroset/herdr-pokemon-agents) | 32 | Shows agents as animated Pokémon in the Herdr app and lets users jump to an agent by clicking its sprite. |
| [**lntvan166/herdr-pokemon**](https://github.com/lntvan166/herdr-pokemon) | 13 | Displays Herdr app agents as animated Pokémon with selectable forms, status reactions, and seasonal scenery. |
| [**mukiwu/herdr-crew-rpg**](https://github.com/mukiwu/herdr-crew-rpg) | 10 | Displays dispatched agents as pixel-art characters in a Herdr app sidebar and battle scene with status and quota information. |
| [**denonmaryland/project-pals**](https://github.com/denonmaryland/project-pals) | 9 | Turns coding agents of any harness into a crew of pals in the Herdr app, with channels as tabs, rooms, tasks, routines and memory. Linux only for now. |
| [**kwansing14/herdr-koi-pond**](https://github.com/kwansing14/herdr-koi-pond) | 5 | Adds a pixel-art koi pond under the agents list in the Herdr app where koi swim, scatter on click, and change lighting with the time of day. |
| [**jparkerweb/herdr-layout--code-garden**](https://github.com/jparkerweb/herdr-layout--code-garden) | 5 | Turns coding agents in the Herdr app into animated pixel-art houseplants that grow over time, bloom when finished, and droop for water when waiting on you. Adds a day-and-night pixel sky with wandering garden scenes and a sprout status bar. |
| [**adamentwistle/herdr-woolhill**](https://github.com/adamentwistle/herdr-woolhill) | 2 | Draws your agents as a flock of sheep on a pixel-art hillside along the bottom of the Herdr app window. Sheep graze, rest or hop with live agent state, and the wool you collect pays for upgrades. |
| [**izerozlu/herdr-critters**](https://github.com/izerozlu/herdr-critters) | 2 | Turns the Herdr app Agents sidebar into cards with a pixel-art critter per agent, in retro, woodblock, Y2K or cyberpunk themes. |
| [**scott-the-programmer/herdr-blobs**](https://github.com/scott-the-programmer/herdr-blobs) | 1 | Shows each agent in the Herdr app as a draggable, zoomable blob above its terminal, sized by context usage and colored by state. |

**[All 35 projects →](catalog/02-herdr-app-layouts.md#herdr-app-animated-pets-creatures-and-farm-scenes)**

### Herdr app airport, sports and ship scene layouts

*13 projects. Layouts that map agents onto real-world scenes such as aircraft on runways, tennis players, a soccer pitch or a medieval galley.*

| Project | Stars | What it does |
|---|--:|---|
| [**adamentwistle/herdr-departures**](https://github.com/adamentwistle/herdr-departures) | 4 | Turns the top of the Herdr app window into an airport split-flap board where each coding agent is a flight and agents that need you show as delayed. |
| [**lcalmsky/herdr-control-tower**](https://github.com/lcalmsky/herdr-control-tower) | 2 | Shows agents in the Herdr app as aircraft on four runways for needs-you, working, done and idle, moving them as status changes. |
| [**AnshulKanwar/herdr-atc**](https://github.com/AnshulKanwar/herdr-atc) | 2 | Turns the Herdr app window into an air traffic control tower where agents are aircraft on a radar. Working agents fly the outer rings, blocked ones hold close in and pulse, and finished ones land at the centre. |
| [**ondrapopik/herdr-galley-layout**](https://github.com/ondrapopik/herdr-galley-layout) | 1 | Draws each agent in the Herdr app as a pixel-art rower on a medieval galley, showing who is working, blocked or done. |
| [**OrenTheRed/herdr-themes**](https://github.com/OrenTheRed/herdr-themes) | 1 | Turns coding agents into football players across five club packs for the Herdr app, each shipping a classic themed window and an animated stadium pitch layout. Depicts working, blocked, done, and idle states with dribbling, VAR bubbles, and goal celebrations, plus an SVG generator for adding custom teams. |

**[All 13 projects →](catalog/02-herdr-app-layouts.md#herdr-app-airport-sports-and-ship-scene-layouts)**

### Herdr app color themes and theme generators

*18 projects. Plain color themes for the Herdr app, plus tools that generate or edit themes from a system palette.*

| Project | Stars | What it does |
|---|--:|---|
| [**Codesmith28/gruvbox-herdr-app**](https://github.com/Codesmith28/gruvbox-herdr-app) | 5 | Adds six Gruvbox themes and a contrast-switching mod to the Herdr app. |
| [**alvaroroco/herdr-omarchy-theme**](https://github.com/alvaroroco/herdr-omarchy-theme) | 2 | Adds an omarchy theme to Herdr app Settings that is rewritten from the active Omarchy palette on every theme change, plus a small status pill. |
| [**dtellz/dtellz-dark**](https://github.com/dtellz/dtellz-dark) | 2 | Adds a near-black Herdr app theme with white text and vivid syntax colors. Includes a copy of the standard layout that uses it. |
| [**pedroparra/herdr-monokai**](https://github.com/pedroparra/herdr-monokai) | 1 | Recolors the Herdr desktop app's main window in the classic Monokai palette, with agent states in Monokai yellow, pink and cyan and an orange ring on the focused pane. Adds Monokai and Monokai Dimmed themes that work in any layout, with no mods or code. |
| [**agentic-tool-labs/herdr-theme-studio**](https://github.com/agentic-tool-labs/herdr-theme-studio) | 1 | Edits the Herdr app's look in one window: pick or import a theme, adjust its colors, choose terminal and panel fonts, and style the agents list, with a live preview before saving. |
| [**suree33/herdr-app**](https://github.com/suree33/herdr-app) | 1 | Adds Catppuccin themes for the Herdr app in Latte, Frappe, Macchiato, and Mocha, with previews. |

**[All 18 projects →](catalog/02-herdr-app-layouts.md#herdr-app-color-themes-and-theme-generators)**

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

*1100 projects in 55 subcategories. Mods that add sidebars, panels, boards and tools to the Herdr desktop app.* Full list: [catalog/03-herdr-app-mods.md](catalog/03-herdr-app-mods.md).

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

**Top 20 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,494 | Adds a Herdr app layout with a skillshare panel for viewing, auditing and syncing skills, agents, MCP servers, plugins and hooks. |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,463 | Adds a SkillsGate toggle and side panel to the Herdr app for browsing, installing, editing, and managing AI coding-agent skills from skills.sh. Works across 20+ agent tools locally and on SSH-connected Herdr machines. |
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,194 | Organizes coding agents in a Herdr app layout with per-space assistants and task cards, running tasks in separate worktrees. |
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,082 | Shows a read-only project map beside Herdr app terminals, using PLAN.md or inferred Git branches and worktrees. |
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 194 | Organizes Herdr app agents in an inbox that groups work by attention state and shows agents across machines. |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 143 | Collects outstanding agent questions, permission asks, tasks, issues, and opportunities into a prioritized Herdr app pane beside your terminal. Works with Claude Code, Codex, and omp and offers recommended quick actions on each item. |
| [**fatwang2/Pulse · herdr**](https://github.com/fatwang2/Pulse/tree/main/herdr) | 127 | Adds a stock and crypto watchlist mod and a matching Herdr app layout with a docked price panel. |
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 83 | Shows local token usage and model activity for Pi, Codex, Claude Code, OpenCode and Antigravity in a Herdr app dashboard. |
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 65 | Collects the herdr-powertools layout and 15 modular Herdr app mods for weekly agent usage forecasts, Spaces grouping, unread agent markers, Git diffs and history, a file editor, project search, quick actions, and Spotify playback. |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 65 | Shows Herdr agents, their work, and items needing attention in an app layout or TUI plugin. |
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 56 | Shows a Git commit graph in the Herdr app and offers branch, merge, rebase, and other repository actions. |
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 44 | Groups Herdr app spaces into colored, collapsible folders using drag-and-drop or project folder rules. |
| [**wobsoriano/herdr-sim**](https://github.com/wobsoriano/herdr-sim) | 43 | Opens an interactive iOS simulator or Android emulator beside code and terminals in the Herdr app. |
| [**AkaraChen/2code**](https://github.com/AkaraChen/2code) | 42 | Adds the 2code workstation layout and light and dark themes to the Herdr app, nesting git worktrees under each project with setup and teardown scripts. Includes a syntax-highlighted file editor, diff review with range comments, terminal templates, and a PR top bar. |
| [**iampedii/herdr-redline**](https://github.com/iampedii/herdr-redline) | 40 | Reviews GitHub pull requests and GitLab merge requests in the Herdr app with worktree checkout, diffs, and inline comments. |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 38 | Collects every question your agents ask in a space, from permission dialogs to plain-text questions, into one side panel of cards in the Herdr app. |
| [**atuinsh/herdr-atuin-threads**](https://github.com/atuinsh/herdr-atuin-threads) | 38 | Lists Atuin-captured coding-agent threads in the Herdr app and resumes a selected session in a new tab. |
| [**SaifHarding/herdr-cloudflare**](https://github.com/SaifHarding/herdr-cloudflare) | 36 | Shows Cloudflare Pages and Workers deployment status in the Herdr app header and reports failed deployments. |
| [**ChmaraX/herdr-chat**](https://github.com/ChmaraX/herdr-chat) | 35 | Adds a native chat interface in Herdr app tabs for Pi, Claude Code and Codex, with streamed messages and tool approval cards. |
| [**digitaltracer/herdr-plugins**](https://github.com/digitaltracer/herdr-plugins) | 30 | Adds the Command Center Herdr app layout and mods featuring a unified Inbox for blocked agents, Slack asks, failed CI, and review requests alongside a status Board view. Connects Linear issues to agents and includes per-task notes, standup drafts, and Claude Code and Codex usage bars. |

### Herdr app multi-mod bundles and personal collections

*100 projects. Repositories that bundle several unrelated Herdr app mods, often with a layout, in one install.*

| Project | Stars | What it does |
|---|--:|---|
| [**stefanoginella/herdr-powertools**](https://github.com/stefanoginella/herdr-powertools) | 65 | Collects the herdr-powertools layout and 15 modular Herdr app mods for weekly agent usage forecasts, Spaces grouping, unread agent markers, Git diffs and history, a file editor, project search, quick actions, and Spotify playback. |
| [**cybertron288/herdr-mods**](https://github.com/cybertron288/herdr-mods) | 23 | Adds Herdr app mods for file browsing, GitHub Actions, JavaScript scripts, session status, Slack and YouTube Music. |
| [**saefty/herdr-corgi**](https://github.com/saefty/herdr-corgi) | 9 | Installs, updates and combines plug-and-play Herdr app mods, including a go-to box for agents, spaces, repos and pull requests, with prompts before touching keys.json. |
| [**allen-hsu/herdr-ranch**](https://github.com/allen-hsu/herdr-ranch) | 9 | Bundles the focus layout and 20 Herdr app mods on macOS for folder-grouped spaces, a Cmd+K command bar, a Kanban board, an agent team timeline, and a multi-tab inspector. Also adds pull-request and Git-graph panels, Claude Code and Codex account switching, session restore, and usage meters. |
| [**s3rgiosan/argus**](https://github.com/s3rgiosan/argus) | 9 | Adds ten Herdr app mods and the Argus layout for monitoring agents, Claude plan usage, tsk tasks, and GitHub or GitLab issues and pull requests. Includes multi-agent job templates, space groups, a stay-awake toggle, and a right-side panel toolbar. |
| [**kirinchen/herdr-essentials**](https://github.com/kirinchen/herdr-essentials) | 7 | Bundles a VS Code-style Herdr app layout (k-main) and standalone mods for file and screenshot attachment, UI element picking, multi-agent roundtable chats, and floating desktop windows. Includes custom settings pages for keybindings, profiles, and mod management, plus a sticky-note and character alert mod. |
| [**PostHog/herdr**](https://github.com/PostHog/herdr) | 5 | Collects Herdr app layouts and mods from PostHog, including a sidebar panel for your pull requests, the merge queue and reviews, with an installer that keeps them updated. |
| [**enchang1017/herdr-mod**](https://github.com/enchang1017/herdr-mod) | 4 | Bundles ten Herdr app mods and a unified sidebar layout covering agent attention alerts, GitLab merge requests and diffs, session history, team templates, Jira, Kubernetes logs, Orbit environments, and IDE launching. |
| [**g00rek/herdr-powrpack**](https://github.com/g00rek/herdr-powrpack) | 3 | Adds Browsr, which gives each Herdr app space its own browser tab group, and Spacr, which organizes projects in folders with worktrees, all from one Powr control panel. |
| [**nakamotosai/herdr-agent-panels**](https://github.com/nakamotosai/herdr-agent-panels) | 2 | Collects four Herdr app mods that run on Windows, macOS and Linux: an omp token and cost usage panel, a log of each agent terminal's output, a scheduler for recurring agent tasks, and buttons that switch between the panels. |
| [**Kai-Finds/OhMyHerdr**](https://github.com/Kai-Finds/OhMyHerdr) | 2 | Bundles the agents-first Crew layout and 25 Herdr app mods under one installer for Claude Code and Codex workflows. Adds attention-grouped agent lists, cost and quota tracking, a Git and CI dashboard, fuzzy file search, session recaps, and a theme gallery. |
| [**aasmpro/herdr-blackx**](https://github.com/aasmpro/herdr-blackx) | 1 | Bundles 21 mods into one Herdr app workspace for editing Markdown and CSV previews, viewing images and PDFs, copying files between machines, and tracking agent usage in the status bar. |
| [**adhikasp/herdr-app-mods**](https://github.com/adhikasp/herdr-app-mods) | 1 | Adds five mods to the Herdr app, including a command bar that fuzzy-searches spaces, tabs, agents and commands, agent groups, tab names from agent titles and an idle-agent reaper. Installs with one script and removes with a flag. |
| [**adembilge/herdr-adam**](https://github.com/adembilge/herdr-adam) | 1 | Bundles 22 Windows-focused Herdr app mods, six themes, and the ADAM layout into a unified workspace with one central settings window. Adds a custom sidebar, tabs, Claude Code and Cursor status bar, Git and GitHub panels, file browser, notes, Pomodoro, system monitor, Spotify, and Lichess. |
| [**khw1031/herdr-share**](https://github.com/khw1031/herdr-share) | 1 | Collects two Herdr app gallery packages: main-filter adds a per-machine filter over the Spaces and Agents lists, and job-scheduler adds a sidebar row and tab for scheduling recurring agent runs via Herdr timers or crontab across machines. |

**[All 100 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-mod-bundles-and-personal-collections)**

### Herdr app status-column boards such as Needs you, Working and Done

*16 projects. Layouts and mods that show every agent as a card in status columns such as Needs you, Working and Done, often across several machines.*

| Project | Stars | What it does |
|---|--:|---|
| [**zztalker/herdr-agent-deck**](https://github.com/zztalker/herdr-agent-deck) | 7 | Adds a Herdr app layout with agent cards, space summaries, and an overview board for agents and terminals across machines. |
| [**martinkozle/herdr-corral**](https://github.com/martinkozle/herdr-corral) | 4 | Adds a Kanban board layout where each task card holds the agents you started for it, with their Herdr status, prompt-cache countdown and PR and Jira links. Ships as a layout plus separately usable mods. |
| [**TJbarros/herdboard**](https://github.com/TJbarros/herdboard) | 1 | Adds a kanban board of coding agents to the Herdr app, showing which one needs you and what it is asking. |
| [**JohnWom/herdr-kanban**](https://github.com/JohnWom/herdr-kanban) | 1 | Arranges Herdr app agents and non-agent terminals as cards across Needs you, Working, Waiting, Done, Idle, and Terminals columns with optional machine or space lanes. Adds tab-first card labels, subagent tree navigation, and bundled link previews. |
| [**lukevers/herdr-veroboard**](https://github.com/lukevers/herdr-veroboard) | 1 | Adds the Veroboard Kanban layout to the Herdr app with Blocked, Waiting, Working, and Done lanes, parent-child patch cables, and a launch guard for child tabs. Queues pending agent decisions into one top-bar dialog and connects to Claude Code and Codex hooks. |
| [**PickleHik3/herdr-nightglass**](https://github.com/PickleHik3/herdr-nightglass) | 1 | Adds Nightglass desktop and mobile dark-glass Tokyo Night layouts for the Herdr app, including a Board view that groups agents into Needs you, Working, Done, and Idle columns with quoted questions. Includes a Termux X11 phone inbox layout for one-tap approvals, per-machine color markers, optional usage rings, and a layout-cycle mod. |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-status-column-boards-such-as-needs-you-working-and-done)**

### Herdr app multi-agent orchestration and supervisor panels

*46 projects. Layouts and panels where a lead agent or a supervisor dispatches tasks to workers, with role templates, task cards and parallel runs.*

| Project | Stars | What it does |
|---|--:|---|
| [**eliasstravik/shepherdr**](https://github.com/eliasstravik/shepherdr) | 1,194 | Organizes coding agents in a Herdr app layout with per-space assistants and task cards, running tasks in separate worktrees. |
| [**simoncrypta/bercail**](https://github.com/simoncrypta/bercail) | 22 | Adds the Bercail layout to the Herdr app for supervising agents across Git worktrees, with a desk pane for each space. |
| [**adamentwistle/orchi-build**](https://github.com/adamentwistle/orchi-build) | 11 | Adds an Orchi layout for managing Claude Code agents, tickets, agent status, and orchestration in the Herdr app. |
| [**Lakris2407/herdr-mods**](https://github.com/Lakris2407/herdr-mods) | 9 | Adds the Fleet Herdr app layout and mods for agent lists, quotas, build runners, delivery stats and controls. |
| [**jonathan-fielding/herdr-project-coordinator**](https://github.com/jonathan-fielding/herdr-project-coordinator) | 8 | Adds a Projects sidebar to the Herdr app where a Claude Code coordinator delegates tasks to isolated workers and tracks their progress. |
| [**CiprianSpiridon/herdr-mission-control**](https://github.com/CiprianSpiridon/herdr-mission-control) | 8 | Adds Mission Control and Classic Herdr app layouts with mods for agent monitoring, Jira, GitHub, GitLab, sessions, tabs and worktree launches. |
| [**catundercar/dudu**](https://github.com/catundercar/dudu) | 8 | Adds the dudu Herdr app layout and supervisor mods where a manager agent per project dispatches workers in separate Git worktrees, verifies their changes, and tracks progress in a persistent ledger. Surfaces blocked tasks, review requests, and project boards inside the Herdr app. |
| [**meengi07/herdr-bots**](https://github.com/meengi07/herdr-bots) | 7 | Adds the bots Herdr app layout and six mods for running long-lived Claude Code and Codex bots with floating chat windows, multi-bot rooms, and scheduled launchd runs. Tracks per-bot SOUL.md and MEMORY.md files, @mention handoffs, and macOS Notification Center alerts. |
| [**dmazlum/herdr-arena**](https://github.com/dmazlum/herdr-arena) | 6 | Runs a task across multiple agents in separate Git worktrees in the Herdr app and compares or combines their results. |
| [**adamentwistle/herdr-territory**](https://github.com/adamentwistle/herdr-territory) | 4 | Maps Claude Code agent activity across repository files in a Herdr app layout and warns about file collisions. |

**[All 46 projects →](catalog/03-herdr-app-mods.md#herdr-app-multi-agent-orchestration-and-supervisor-panels)**

### Herdr app Spaces sidebars with worktrees, branches and agent status

*32 projects. Spaces sidebar replacements that nest worktrees under repositories and show branch, agent state, pull-request and CI status on each space.*

| Project | Stars | What it does |
|---|--:|---|
| [**AkaraChen/2code**](https://github.com/AkaraChen/2code) | 42 | Adds the 2code workstation layout and light and dark themes to the Herdr app, nesting git worktrees under each project with setup and teardown scripts. Includes a syntax-highlighted file editor, diff review with range comments, terminal templates, and a PR top bar. |
| [**VladTemp27/herdr-orca**](https://github.com/VladTemp27/herdr-orca) | 22 | Adds a Herdr app layout with nested worktrees and agents, GitHub issues and pull requests, usage limits and file panels. |
| [**maxjkfc/herdr-max**](https://github.com/maxjkfc/herdr-max) | 3 | Turns the Herdr app into a developer cockpit with one layout and modular mods that merge Spaces and git worktrees into a single tree with agent and GitHub issue badges. Adds a Ctrl+A prefix like the Herdr TUI, multi-account Claude, Codex and Gemini quota meters, and git graph and remote views. |
| [**felixsjoberg/herdr-mods**](https://github.com/felixsjoberg/herdr-mods) | 3 | Adds the Vantage dark card layout and standalone agent-prs and repo-spaces mods to the Herdr app, grouping spaces under collapsible repository headers. Displays Claude Code and Antigravity task titles alongside live GitHub pull-request and CI status badges. |
| [**himanhsugusain/herdr-github-spaces**](https://github.com/himanhsugusain/herdr-github-spaces) | 2 | Shows spaces as colored bars with PR totals and lists every agent with PR number, CI counts and review decisions, plus a bottom bar with branch, agent counts and watcher health. |
| [**Licoy/herdr-mttnb**](https://github.com/Licoy/herdr-mttnb) | 2 | Builds a coding desk into the Herdr app window with a sidebar of spaces showing git state, folding groups and icons, plus agents and changes panels. |
| [**A-BigTree/tree-agent-tools**](https://github.com/A-BigTree/tree-agent-tools) | 1 | Replaces the Herdr app sidebar with a Multi-Repo Sidebar mod and layout that groups spaces by requirement, repository, git branch, and agent or subagent hierarchy with Powerlevel10k-style git status counts. Includes a toggleable Agents view sorted by priority. |
| [**carlosray/herdr-task-spaces-refined**](https://github.com/carlosray/herdr-task-spaces-refined) | 1 | Adds a Herdr app layout whose sidebar groups agents by host, repository, task, and assigned Git worktree alongside logical managers and GitHub or GitLab review queues. Includes file and changes inspection, session recovery, and automations. |

**[All 32 projects →](catalog/03-herdr-app-mods.md#herdr-app-spaces-sidebars-with-worktrees-branches-and-agent-status)**

### Herdr app one-list sidebars merging Spaces, tabs and agents

*27 projects. Layouts and mods that merge the separate Spaces, Agents and tab lists into one nested sidebar tree.*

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

**[All 27 projects →](catalog/03-herdr-app-mods.md#herdr-app-one-list-sidebars-merging-spaces-tabs-and-agents)**

### Herdr app sidebars grouped by machine and host

*12 projects. Layouts and sidebars that group spaces and agents under the computer or WSL host they run on.*

| Project | Stars | What it does |
|---|--:|---|
| [**emoss08/herdr-wsl**](https://github.com/emoss08/herdr-wsl) | 8 | Connects a Windows Herdr app layout to a WSL 2 machine so spaces, terminals and repository panels use Linux paths. |
| [**VedangP57/herdr-tui-layout**](https://github.com/VedangP57/herdr-tui-layout) | 3 | Recreates Herdr TUI navigation in the Herdr app with machine-grouped spaces, agent status, tabs, and prefix keys. |
| [**jenthous/herdr-machine-rail**](https://github.com/jenthous/herdr-machine-rail) | 3 | Adds a Slack-style rail of computers to the Herdr app sidebar for picking a machine and then one of its herdr-core sessions. Includes a mod showing machine stats. |
| [**azaeldrm/herdr-harness**](https://github.com/azaeldrm/herdr-harness) | 2 | Organizes the Herdr app window by machine, with live CPU, RAM and per-GPU load rings in the sidebar and the agents running on each machine. |
| [**jwu/herdr-sidebar-mods**](https://github.com/jwu/herdr-sidebar-mods) | 2 | Replaces the Herdr app Spaces and Agents sidebar panels with versions that show per-machine CPU and memory, a git tail on each space and agent state icons. |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-sidebars-grouped-by-machine-and-host)**

### Herdr app automatic tab and space namers

*15 projects. Mods that rename tabs or spaces on their own from the agent's session title, terminal title, branch or task.*

| Project | Stars | What it does |
|---|--:|---|
| [**SaifHarding/herdr-space-names**](https://github.com/SaifHarding/herdr-space-names) | 2 | Renames each Herdr app space after what its agent is working on, using the agent terminal title, and only changes a name after the title has stayed stable. |
| [**longwave/herdr-auto-tabs**](https://github.com/longwave/herdr-auto-tabs) | 2 | Names Herdr app tabs automatically from the Claude Code conversation title or the running program, widens tabs, and leaves tabs you renamed alone. |
| [**jenthous/herdr-app-auto-tab-titles**](https://github.com/jenthous/herdr-app-auto-tab-titles) | 1 | Names unnamed Herdr app tabs after what their agent is doing, read live from the terminal title. Tabs you name yourself keep your name. |
| [**vampik33/herdr-agent-tab-names**](https://github.com/vampik33/herdr-agent-tab-names) | 0 | Names each tab in the Herdr app after the title of the agent running in it, with spinner glyphs and program names stripped. |
| [**mustafaTokmak/herdr-auto-titles · community/auto-titles**](https://github.com/mustafaTokmak/herdr-auto-titles/tree/main/community/auto-titles) | 0 | Shows live task titles reported by terminals across Herdr app tabs, pane headers, agent rows and the tab picker, keeping manual names pinned. Ships a Rust installer, CLI, JSON API and MCP tools. |
| [**aolmosj/herdr-claude-tabs**](https://github.com/aolmosj/herdr-claude-tabs) | 0 | Names Herdr app tabs after the title Claude Code gives each conversation, with wide tab labels, and leaves tabs you renamed yourself alone. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-automatic-tab-and-space-namers)**

### Herdr app space folders, groups and tab groups

*32 projects. Mods and layouts that organize spaces into named, colored, foldable folders, workspaces and project groups, with drag and drop or rules.*

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/herdr-space-folders**](https://github.com/jankeesvw/herdr-space-folders) | 44 | Groups Herdr app spaces into colored, collapsible folders using drag-and-drop or project folder rules. |
| [**madtocc/herdr-workspaces**](https://github.com/madtocc/herdr-workspaces) | 11 | Adds a workspace level above spaces in the Herdr app, where a workspace is a folder of repos with its own agent instructions. Shows only that workspace's spaces and agents after you pick it in a switcher. |
| [**choam2426/herdr-paddock**](https://github.com/choam2426/herdr-paddock) | 6 | Groups Herdr app spaces by project and shows agents, their status, sessions, and subagents in a sidebar. |
| [**cmg8431/herdr-crest**](https://github.com/cmg8431/herdr-crest) | 4 | Replaces the Spaces sidebar with one that shows each project icon, groups spaces in folders, and marks busy agents and git state. |
| [**pixeline/herdr-projects-mod**](https://github.com/pixeline/herdr-projects-mod) | 2 | Groups Herdr app spaces by project across machines, with agent status, branch, and ahead/behind under one header. Adds buttons to open a URL or terminal, run a confirmed command, or start and stop a dev server. |
| [**suppa-duppa-labs/herdr-space-groups**](https://github.com/suppa-duppa-labs/herdr-space-groups) | 2 | Adds foldable, named groups to the Herdr app Spaces sidebar, with drag and drop between groups. Groups are kept per machine and survive restarts. |
| [**masahosono/herdr-chrome-tab-groups**](https://github.com/masahosono/herdr-chrome-tab-groups) | 2 | Organizes Herdr app spaces into colored, collapsible Chrome-style groups in the sidebar, with a nested tab tree and side-by-side split-pane pills under each space. |
| [**cuqe/Hmux**](https://github.com/cuqe/Hmux) | 1 | Lays out the Herdr app with a glass sidebar of agents, sub-agents and user-made session groups, a title bar and a footer showing folder, branch and SSH machines. Includes light and dark themes that crossfade with the system appearance. |

**[All 32 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-folders-groups-and-tab-groups)**

### Herdr app space icons, avatars and sidebar branding

*15 projects. Mods that replace the first-letter space tiles with icons, favicons, avatars, emoji or a custom logo.*

| Project | Stars | What it does |
|---|--:|---|
| [**pilmokim/herdr-pixel-spaces**](https://github.com/pilmokim/herdr-pixel-spaces) | 3 | Adds pixel-art space and agent icons and an agent attention indicator to a Herdr app layout. |
| [**sockiplastsmurfen/herdr-space-icons**](https://github.com/sockiplastsmurfen/herdr-space-icons) | 3 | Replaces letter tiles in the Herdr app Spaces sidebar with each project's favicon, app icon, or logo, fetched locally or from remote hc machines. Includes a right-click icon picker, background tile options, and automatic letter fallback. |
| [**jmcarry/pixel-sessions**](https://github.com/jmcarry/pixel-sessions) | 2 | Styles the Herdr app with pixel-art space avatars, 39 Clawd mascot variants for Claude agents, and clickable short terminal IDs. Also bundles Tailscale and SSH machine setup, a Files and Preview workflow, and local or remote session history. |
| [**juliorr/herdr-space-avatars**](https://github.com/juliorr/herdr-space-avatars) | 1 | Lets you set a custom image per space in the Herdr app's Spaces sidebar through a right-click Set icon menu. Falls back to a per-repo image in the config folder, then the letter tile. |
| [**balcsida/herdr-profile-pictures**](https://github.com/balcsida/herdr-profile-pictures) | 1 | Shows the repo owner's avatar in the Herdr app Spaces sidebar instead of the letter tile. Works with GitHub, GitHub Enterprise, GitLab, Forgejo, and Gitea. |
| [**rgonek/Kolczyk**](https://github.com/rgonek/Kolczyk) | 1 | Gives Herdr app spaces custom icons and colors in the sidebar and compact rail, picked from project favicons, bundled icon libraries, emoji, initials or an image through a right-click picker. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-space-icons-avatars-and-sidebar-branding)**

### Herdr app pane headers, terminal IDs and agent labels

*13 projects. Mods that add titles, terminal IDs, model names and info cards to pane headers, tab bars and agent rows.*

| Project | Stars | What it does |
|---|--:|---|
| [**dendenlarin/herdr-terminal-ids**](https://github.com/dendenlarin/herdr-terminal-ids) | 8 | Shows workspace and terminal IDs in the Herdr app agent sidebar and pane headers, and copies an ID when you click it. Lets you point an agent at the right terminal. |
| [**choam2426/herdr-session-titles**](https://github.com/choam2426/herdr-session-titles) | 4 | Shows agent conversation titles in the Herdr app agents list and pane headers. |
| [**juliorr/herdr-cursor-status**](https://github.com/juliorr/herdr-cursor-status) | 3 | Shows terminals running Cursor Agent CLI in the Herdr app Agents panel with Cursor's name and icon and live status, using Cursor hooks. |
| [**justincrich/herdr-ids**](https://github.com/justincrich/herdr-ids) | 2 | Adds a right-click menu in the Herdr app to copy a block of IDs for a space, tab, pane, agent or file that another session can use to find and read it. |
| [**cszhe/herdr-terminal-id-header**](https://github.com/cszhe/herdr-terminal-id-header) | 1 | Shows each terminal's address, such as t16, in the Herdr app pane header, matching $HCTERMINALID in that terminal. Lets you tell terminals apart when scripting with hc. |

**[All 13 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-headers-terminal-ids-and-agent-labels)**

### Herdr app closing, pinning and archiving spaces and tabs

*18 projects. Mods that confirm before closing, reopen closed tabs, pin or archive spaces and add click shortcuts to close tabs.*

| Project | Stars | What it does |
|---|--:|---|
| [**werlang/herdr-space-actions**](https://github.com/werlang/herdr-space-actions) | 3 | Adds right-click actions to Herdr app spaces: pin a space so it persists with no terminals open, open its folder in VS Code (local or SSH), and reveal it in the file manager. |
| [**Hariketsu/herdr-confirm-close**](https://github.com/Hariketsu/herdr-confirm-close) | 3 | Adds a confirm dialog in the Herdr app before cmd-w closes a pane, cmd-shift-w closes a tab or cmd-q quits. |
| [**mustafaTokmak/herdr-reopen-tab**](https://github.com/mustafaTokmak/herdr-reopen-tab) | 2 | Adds Cmd+Shift+T to the Herdr app to reopen the last closed tab in its old place with its name and pane folders. Claude Code and Codex resume their last conversation, and tabs on other machines return to that machine. |
| [**dmazlum/herdr-doubletap**](https://github.com/dmazlum/herdr-doubletap) | 1 | Opens a new terminal in a new tab when you double-click the empty space beside the Herdr app tabs. |
| [**ayayaQ/herdr-quick-close**](https://github.com/ayayaQ/herdr-quick-close) | 1 | Lets you middle-click Herdr app tabs and agent rows to close them, and adds an x button beside each agent. Keeps the existing tab selection, reordering, and menus. |
| [**werlang/herdr-tab-actions**](https://github.com/werlang/herdr-tab-actions) | 0 | Adds right-click actions to the Herdr app: Pin tab and Copy reference on tabs and Copy reference on terminal panes. Also includes new-pane and pane-plus mods. |

**[All 18 projects →](catalog/03-herdr-app-mods.md#herdr-app-closing-pinning-and-archiving-spaces-and-tabs)**

### Herdr app interface tweaks and translations

*12 projects. Small mods that adjust scrolling, hide or rename interface parts, switch tab panels or translate the app into Chinese.*

| Project | Stars | What it does |
|---|--:|---|
| [**funny-it-worked-last-time-gsv/herdr-screenshot-mode**](https://github.com/funny-it-worked-last-time-gsv/herdr-screenshot-mode) | 1 | Hides or renames chosen spaces, machines, and tabs in the Herdr app for screenshots and screen sharing. Also reworks the Spaces and Agents sidebar and adds a demo session. |
| [**mdrmono/herdr-ui-scroll-tweaks**](https://github.com/mdrmono/herdr-ui-scroll-tweaks) | 1 | Adds smooth wheel scrolling and scrollbar thumbs that follow their content to the stock Herdr app panels. Ships as a layout plus companion mods and leaves your theme and terminals unchanged. |
| [**akhilnalliboina/herdr-sidebar-show-hide**](https://github.com/akhilnalliboina/herdr-sidebar-show-hide) | 0 | Adds eye toggles to the Herdr app Spaces and Agents lists that let you hide the spaces and agents you do not want to see. |
| [**ceilf6/herdr-spaces-rename**](https://github.com/ceilf6/herdr-spaces-rename) | 0 | Adds double-click rename to the Herdr app Spaces sidebar, opening the same rename prompt the tab bar uses for tabs. |
| [**AlanWanco/herdr-app-mod-tabs-panel**](https://github.com/AlanWanco/herdr-app-mod-tabs-panel) | 0 | Replaces the Herdr app tabs mod with a copy that keeps the side panel in its current state when you switch spaces, instead of remembering it per space. |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-interface-tweaks-and-translations)**

### Herdr app inboxes of agents waiting on you

*40 projects. Inboxes, unread marks and answer boxes inside the Herdr app that list the agents waiting on you and the questions they ask, so you can answer in one place.*

| Project | Stars | What it does |
|---|--:|---|
| [**JinJieBeWater/herdr-t3**](https://github.com/JinJieBeWater/herdr-t3) | 194 | Organizes Herdr app agents in an inbox that groups work by attention state and shows agents across machines. |
| [**petekp/inbox**](https://github.com/petekp/inbox) | 143 | Collects outstanding agent questions, permission asks, tasks, issues, and opportunities into a prioritized Herdr app pane beside your terminal. Works with Claude Code, Codex, and omp and offers recommended quick actions on each item. |
| [**quaresc/cockpit**](https://github.com/quaresc/cockpit) | 65 | Shows Herdr agents, their work, and items needing attention in an app layout or TUI plugin. |
| [**sachin-philip/herdr-agent-ask**](https://github.com/sachin-philip/herdr-agent-ask) | 38 | Collects every question your agents ask in a space, from permission dialogs to plain-text questions, into one side panel of cards in the Herdr app. |
| [**digitaltracer/herdr-plugins**](https://github.com/digitaltracer/herdr-plugins) | 30 | Adds the Command Center Herdr app layout and mods featuring a unified Inbox for blocked agents, Slack asks, failed CI, and review requests alongside a status Board view. Connects Linear issues to agents and includes per-task notes, standup drafts, and Claude Code and Codex usage bars. |
| [**mrolafsson/herdr-recap**](https://github.com/mrolafsson/herdr-recap) | 16 | Lists agent recaps and blocked questions across machines in the Herdr app and Herdr TUI, with replies from the list. |
| [**ergunozyurt/herdr-super-agent**](https://github.com/ergunozyurt/herdr-super-agent) | 13 | Organizes a lead agent’s human decision requests into threaded inbox items in the Herdr app. |
| [**JinJieBeWater/herdr-t3-inbox**](https://github.com/JinJieBeWater/herdr-t3-inbox) | 11 | Adds an attention inbox to the Herdr app sidebar where users can settle finished agents and see them return when work resumes. |
| [**sgomez/herdr-triage**](https://github.com/sgomez/herdr-triage) | 9 | Adds a Herdr app layout with an attention inbox, agent replies, worktrees, Git history, pull requests and issues. |

**[All 40 projects →](catalog/03-herdr-app-mods.md#herdr-app-inboxes-of-agents-waiting-on-you)**

### Herdr app desktop and phone alerts for finished agents

*9 projects. Mods that send desktop, Telegram or sound notifications when an agent finishes or needs input, with quiet hours.*

| Project | Stars | What it does |
|---|--:|---|
| [**benjaminsicard/herdr-mods**](https://github.com/benjaminsicard/herdr-mods) | 7 | Adds Herdr app mods for desktop notifications and automatic tab and space names. |
| [**adamentwistle/herdr-pageme**](https://github.com/adamentwistle/herdr-pageme) | 2 | Sends a Telegram message with the question and buttons when an agent is blocked, so you can answer from your phone. Stores the bot token in the OS credential store and documents what leaves your machine. |
| [**AlekseyBeketov/herdr-app-notifier**](https://github.com/AlekseyBeketov/herdr-app-notifier) | 1 | Sends native macOS Notification Center alerts when a background Herdr app agent finishes a turn or needs input. Uses a small local Swift helper with no third-party notifier. |
| [**0omin/herdr-agent-toast**](https://github.com/0omin/herdr-agent-toast) | 1 | Adds eight interchangeable in-app notification toast styles to the Herdr app, color-coded by agent and labeled Needs you, Done, or Error. Includes minimal, history, do-not-disturb, retro dialog, HUD, RPG quest, and pixel-creature variants with keyboard jump shortcuts. |
| [**Pacoaldev/gentle-telegram**](https://github.com/Pacoaldev/gentle-telegram) | 1 | Forwards blocked Gentle Shell option questions from the Herdr app to Telegram with one inline button per choice and delivers your tap back to the session inbox. Relays text messages sent from Telegram as new prompts through the Gentle Shell feed or hc send. |

**[All 9 projects →](catalog/03-herdr-app-mods.md#herdr-app-desktop-and-phone-alerts-for-finished-agents)**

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

*24 projects. Mods for pane focus, cycling, equalizing, moving panes between tabs and following the mouse or the screen shape.*

| Project | Stars | What it does |
|---|--:|---|
| [**Tuuxic/herdr-whistle**](https://github.com/Tuuxic/herdr-whistle) | 14 | Adds a vim-inspired modal keyboard mode to the Herdr app that switches between typing and navigation with Ctrl+Space. Moves focus across panes, spaces, tabs, agents, and files with single keys and key sequences while displaying active mode and key hints in a status strip. |
| [**jankeesvw/herdr-focus-to-hover**](https://github.com/jankeesvw/herdr-focus-to-hover) | 7 | Focuses the Herdr app pane under the mouse pointer so users can type without clicking. |
| [**monorkin/herdr-app-hoverfocus**](https://github.com/monorkin/herdr-app-hoverfocus) | 3 | Focuses the Herdr app panel under your cursor without a click. |
| [**TaterDoge/herdr-mods**](https://github.com/TaterDoge/herdr-mods) | 1 | Moves between Herdr app panes and Neovim windows with ctrl+h/j/k/l and resizes them with alt+h/j/k/l, handing the keys to Neovim until its window reaches the edge. Includes a settings dialog for rebinding the keys. |
| [**sebcbi1/herdr-app-edge-nav**](https://github.com/sebcbi1/herdr-app-edge-nav) | 1 | Lets directional keys move focus past the edge of the panes into adjacent tabs and spaces in the Herdr app, and between Neovim windows first when inside Neovim. |
| [**islee23520/herdr-move-to**](https://github.com/islee23520/herdr-move-to) | 1 | Moves the focused Herdr app pane or its whole tab to another space, a new space or another tab while the programs keep running. Opens with alt-m. |
| [**sahksas/herdr-pane-equalize**](https://github.com/sahksas/herdr-pane-equalize) | 1 | Replaces the Herdr app pane header so double-clicking between two side-by-side panes gives every pane in the row equal width. |

**[All 24 projects →](catalog/03-herdr-app-mods.md#herdr-app-pane-focus-movement-and-resize-keys)**

### Herdr app dialogs that open a repository or branch as a new space

*15 projects. Dialogs that find a repository or branch and open it as a new space, choosing the folder, agent, model or machine.*

| Project | Stars | What it does |
|---|--:|---|
| [**thomasschafer/kiosk**](https://github.com/thomasschafer/kiosk) | 4 | Finds Git repositories and branches in the Herdr app and opens them as spaces or worktrees. |
| [**Izzy2024/More-Agent-Mod**](https://github.com/Izzy2024/More-Agent-Mod) | 3 | Adds coding agents Herdr does not ship, such as Oh My Pi, Command Code, Kilo Code and Qwen Code, to the + menu from a catalog or a custom command. Installs with npx. |
| [**cgill27/project-presets**](https://github.com/cgill27/project-presets) | 1 | Adds a fuzzy project picker to the Herdr app for local git checkouts. Each project sets whether to open the checkout or a fresh worktree, the branch name template, and which agent starts. |
| [**amster93/herdr-agent-menu**](https://github.com/amster93/herdr-agent-menu) | 1 | Replaces the tab bar's plus menu in the Herdr app with an agent list you control. Pins favorites to the top, hides agents you never start and shows only installed agents. |
| [**calebcauthon/herdr-quicktree**](https://github.com/calebcauthon/herdr-quicktree) | 0 | Adds buttons to the Herdr app Spaces sidebar, one per folder you set up, that open a new space on a fresh git worktree with your chosen agent and a terminal split. |
| [**viko16/herdr-git-repos**](https://github.com/viko16/herdr-git-repos) | 0 | Opens a Cmd+Shift+O search overlay listing local Git projects with path and open state in the Herdr app. Switches to the matching space or creates one. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-that-open-a-repository-or-branch-as-a-new-space)**

### Herdr app docks, floating terminals and command launchers

*19 projects. Floating windows, icon rails, shelves and popups that launch saved commands or tools from the Herdr app window.*

| Project | Stars | What it does |
|---|--:|---|
| [**thuanlm215/herdr-float-space**](https://github.com/thuanlm215/herdr-float-space) | 8 | Adds a floating scratch window with terminal tabs and shared notes to the Herdr app. |
| [**doanhthong/herdr-atd-launcher**](https://github.com/doanhthong/herdr-atd-launcher) | 8 | Adds an Arc-style command palette mod for the Herdr app to launch coding agents, saved project commands, global scripts, and Herdr actions from one keyboard-driven popup. Jumps to running agents or opens saved project folders in new tabs or split panes. |
| [**dendenlarin/herdr-quick-terminal**](https://github.com/dendenlarin/herdr-quick-terminal) | 4 | Opens a persistent herdr-core shell in a centered overlay over the Herdr app with a single shortcut. Supports either one shared shell across every space or separate persistent shells per project folder. |
| [**ernestjsf/herdr-pins**](https://github.com/ernestjsf/herdr-pins) | 1 | Adds a pinned terminal pane to the Herdr app that follows the active space, so lazygit can sit in the same place for every repo. A pin ties a terminal to one space, one machine, or everywhere. |
| [**riyhs/herdr-tool-rail**](https://github.com/riyhs/herdr-tool-rail) | 1 | Adds a 40px icon rail to the right edge of the Herdr app window, like IntelliJ tool windows. Click an icon to open its panel in the side dock; each space keeps its own arrangement. |
| [**JinJieBeWater/herdr-t3-actions**](https://github.com/JinJieBeWater/herdr-t3-actions) | 1 | Adds T3 Code-style actions to the Herdr app top bar: run your last command with one click, pick from a list, and edit or add actions. |
| [**lforato/herdr-workspaces**](https://github.com/lforato/herdr-workspaces) | 1 | Saves Herdr app terminal layouts with tabs, split panes, and per-pane startup commands as projects and grouped profiles. Lets you create, edit, and launch saved workspaces from a keyboard-driven popup. |

**[All 19 projects →](catalog/03-herdr-app-mods.md#herdr-app-docks-floating-terminals-and-command-launchers)**

### Herdr app agent restart, resume and session restore

*25 projects. Mods that bring agents back after a restart, resume the same session in a pane, suspend idle agents or import Herdr TUI sessions.*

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

**[All 25 projects →](catalog/03-herdr-app-mods.md#herdr-app-agent-restart-resume-and-session-restore)**

### Herdr app past-session search and history browsers

*16 projects. Popups and panels that search and resume earlier Claude Code, Codex, OpenCode and Pi sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**atuinsh/herdr-atuin-threads**](https://github.com/atuinsh/herdr-atuin-threads) | 38 | Lists Atuin-captured coding-agent threads in the Herdr app and resumes a selected session in a new tab. |
| [**inlet/herdr-sessions**](https://github.com/inlet/herdr-sessions) | 16 | Adds a Sessions side panel to the Herdr app listing closed Claude Code, Codex, Grok, OpenCode, and Pi sessions with summaries, branch details, costs, and pull requests. Lets you resume any session in a new tab or copy its ID, command, and transcript path. |
| [**avgvi/herdr-hopback**](https://github.com/avgvi/herdr-hopback) | 8 | Adds Herdr app shortcuts and a popup powered by hopback to search, pin, rename, and resume past sessions from Claude Code, Codex, OpenCode, Pi, and other agents. Also lets you jump to already-open sessions, reopen the latest folder session, and fork conversations across agents. |
| [**chetan/herdr-opencode-panel**](https://github.com/chetan/herdr-opencode-panel) | 2 | Adds a right-hand panel listing the OpenCode sessions of the selected terminal project, so you can resume one in a new tab or start fresh. |
| [**dltmdrbtjd/herdr-session-spotlight**](https://github.com/dltmdrbtjd/herdr-session-spotlight) | 1 | Adds a Cmd+K Spotlight search dialog to the Herdr app that indexes local Claude Code and Codex sessions in SQLite FTS5 with search operators and filter chips. Focuses running sessions in their exact terminal pane or resumes ended ones in their original directory. |
| [**lucasmen9527/herdr-session-search**](https://github.com/lucasmen9527/herdr-session-search) | 1 | Adds a `Cmd+Shift+H` full-text search dialog to the Herdr app backed by an incremental SQLite FTS5 trigram index across Claude Code, Codex, OMP, Pi, Gemini CLI, and OpenCode histories. Jumps to matching live terminals or resumes past sessions in a new tab. |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-past-session-search-and-history-browsers)**

### Herdr app plan-usage gauges in the status bar

*27 projects. Status-bar and top-bar gauges that show Claude, Codex and other subscription usage, reset times and pace.*

| Project | Stars | What it does |
|---|--:|---|
| [**nozikov/herdr-usage-limits**](https://github.com/nozikov/herdr-usage-limits) | 16 | Shows Claude Code and Codex subscription limits and session context in the Herdr app status bar. |
| [**dev-gvs/herdr-claude-usage**](https://github.com/dev-gvs/herdr-claude-usage) | 3 | Shows Claude plan usage and reset times in the Herdr app status bar. |
| [**werlang/herdr-usage-status**](https://github.com/werlang/herdr-usage-status) | 3 | Adds one usage gauge to the Herdr app bottom status bar that opens a panel with every available subscription limit. Covers Claude, Antigravity, and other providers, and hides those without data. |
| [**goul4rt/herdr-costusage**](https://github.com/goul4rt/herdr-costusage) | 3 | Adds the costusage layout and standalone usage-meter status-bar mod to track multi-account quotas and API-equivalent token costs across Claude Code, Codex, Antigravity, and local gateways. Opens a detail popover with a 35-day activity heatmap, per-model breakdowns, and live macOS CPU, memory, and port telemetry. |
| [**shentry/herdr-line**](https://github.com/shentry/herdr-line) | 2 | Adds a bottom status bar and live configurator to the Herdr app that passively tracks model, context usage, prompt-cache countdowns, git status, and subscription quotas across Claude Code, Codex, Antigravity, Devin, Pi, and Oh My Pi. Ships with six layout presets, four segment styles, and seven color palettes. |
| [**jotafurtado/herdr-quota**](https://github.com/jotafurtado/herdr-quota) | 1 | Shows AI provider quota usage in a compact Herdr app status strip with a popup of Usage and Display tabs, using quota-axi for the data. Reports separate session and weekly windows per provider. |
| [**Abrahamism/herdr-opencode-go-usage**](https://github.com/Abrahamism/herdr-opencode-go-usage) | 1 | Adds a thin bar to the bottom of the Herdr app showing how much of each agent plan is spent, including OpenCode Go rolling and weekly windows, with a detail dialog. |
| [**illegalstudio/herdr-lazyagent**](https://github.com/illegalstudio/herdr-lazyagent) | 1 | Shows the highest used quota across providers as a Herdr app status-bar block and opens a centered usage panel on click. |

**[All 27 projects →](catalog/03-herdr-app-mods.md#herdr-app-plan-usage-gauges-in-the-status-bar)**

### Herdr app per-provider quota panels and Claude account switchers

*36 projects. Side panels, popups and sidebar blocks that list quota windows per provider or account and switch Claude accounts.*

| Project | Stars | What it does |
|---|--:|---|
| [**adamentwistle/limit-runway · herdr**](https://github.com/adamentwistle/limit-runway/tree/main/herdr) | 3 | Adds a Herdr app panel for monitoring Claude Code and Codex plan limits and pausing or resuming agents through the Runway CLI. |
| [**dorokuma/herdr-magpie**](https://github.com/dorokuma/herdr-magpie) | 3 | Adds the Magpie layout and routing mods to the Herdr app to visualize live LLM gateway topology, multi-account provider quotas, prompt-cache hit rates, and per-request latency. Includes switchable flow themes, account masking, and an offline demo mode. |
| [**0xRowdy/herdr-cliproxy**](https://github.com/0xRowdy/herdr-cliproxy) | 2 | Adds two floating windows for a CLIProxyAPI server: one with health, throughput and live provider quota, and a lighter one with account status and everyday account actions. |
| [**Delemangi/sandglass**](https://github.com/Delemangi/sandglass) | 2 | Adds a right-side Herdr app panel that tracks remaining plan usage across Claude Code, Codex, GitHub Copilot, Cursor, OpenCode Go, and Antigravity. Reads existing local CLI credentials to query each provider's usage endpoint. |
| [**iyk2h/herdr-remaining**](https://github.com/iyk2h/herdr-remaining) | 2 | Displays Claude Code and Codex subscription limits and reset countdowns in a native Herdr app sidebar block using existing CLI logins. Offers bar and ring display styles, account pausing and ordering, and diagnostic export on macOS and Linux. |
| [**maskshell/herdr-provider-menu**](https://github.com/maskshell/herdr-provider-menu) | 2 | Launches Claude Code and Codex in Herdr app terminals with per-terminal provider identities read from cc-switch without altering global config. Supports copying a session and its workspace to a remote machine to resume under any available provider. |
| [**cunderw/herdr-claude-usage**](https://github.com/cunderw/herdr-claude-usage) | 1 | Shows how much of your Claude 5-hour and weekly limits agents are using in a Herdr app popup, with a forecast of when they run out. |
| [**AlonsoSG0/herdr-opencode-usage**](https://github.com/AlonsoSG0/herdr-opencode-usage) | 1 | Shows your OpenCode Go usage and Zen balance in a narrow floating Herdr app panel, read from credentials OpenCode already stored. |
| [**sjennings/herdr-quota**](https://github.com/sjennings/herdr-quota) | 1 | Shows quota-axi provider quota windows, remaining percentage, and reset time in a native Herdr app pane that refreshes itself. Includes a launcher and an agent skill. |

**[All 36 projects →](catalog/03-herdr-app-mods.md#herdr-app-per-provider-quota-panels-and-claude-account-switchers)**

### Herdr app token, cost and context usage dashboards

*22 projects. Dashboards that count tokens, cost, cache hits, context size and skills used by your agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**GaganSD/coding-agent-toolkit · herdr-insights**](https://github.com/GaganSD/coding-agent-toolkit/tree/main/herdr-insights) | 83 | Shows local token usage and model activity for Pi, Codex, Claude Code, OpenCode and Antigravity in a Herdr app dashboard. |
| [**coldtatooine/brutal-metrics**](https://github.com/coldtatooine/brutal-metrics) | 11 | Adds a brutalist Herdr app layout and metrics panel showing token counts, cache hit rates, Codex plan usage, and segmented context-window bars for Claude Code and Codex agents. Includes one-click compact and clear controls, pixel-art avatars, a live hc send message flowchart, and a Files panel. |
| [**namastex888/worthit**](https://github.com/namastex888/worthit) | 3 | Prices local Claude Code, Codex, and Antigravity logs at API rates in a CLI and Herdr app dialog to show what each subscription plan's weekly limit is worth. Reports tokens out, cost per merged pull request, unused allowance, and open-versus-closed model usage without an account. |
| [**adamentwistle/herdr-wrapped**](https://github.com/adamentwistle/herdr-wrapped) | 2 | Opens an overlay in the Herdr app with a shareable card of your Claude Code stats. Shows tokens, cost, busiest day and peak parallel agents, read from local transcripts. |
| [**e-kotov/herdr-cache-hit**](https://github.com/e-kotov/herdr-cache-hit) | 1 | Shows prompt-cache metrics and expiration alerts in Herdr TUI, with an experimental display-only Herdr app mod. |
| [**jgrecoarroyo/herdr-claude-session**](https://github.com/jgrecoarroyo/herdr-claude-session) | 1 | Adds sidebar sections and a page for the Claude Code conversation in the focused terminal, showing 5-hour and weekly usage, context, model, cost and every query sent. Reads local files only. |
| [**AgkTF/herdr-agent-context**](https://github.com/AgkTF/herdr-agent-context) | 0 | Shows each agent session's context size as a token count on its row in the Herdr app agents list, including nested hc crewmates. Turns the number into a red badge near the end of the context window. |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-token-cost-and-context-usage-dashboards)**

### Herdr app machine vitals and resource monitors

*15 projects. Panels and status bars showing CPU, memory, GPU, disk and network load of one or several machines.*

| Project | Stars | What it does |
|---|--:|---|
| [**mrolafsson/herdr-vitals**](https://github.com/mrolafsson/herdr-vitals) | 8 | Shows machine CPU, memory, disk and network activity in a Herdr app window or Herdr TUI popup, with resource alerts. |
| [**riyhs/herdr-bottom-bar-stats**](https://github.com/riyhs/herdr-bottom-bar-stats) | 2 | Adds a bottom status bar showing the active machine name with CPU, memory, disk and ping, following the active space so remote spaces show their own numbers. |
| [**ananjaemin/herdr-health-watch**](https://github.com/ananjaemin/herdr-health-watch) | 2 | Adds a local-first Herdr app panel that monitors CPU, memory pressure, swap growth, disk storage, and optional processes using the external Vitals collector. Includes configurable health alerts, scoped exclusions, bounded event history, and four UI languages. |
| [**FoxCreate/herdr-vitals-windows**](https://github.com/FoxCreate/herdr-vitals-windows) | 1 | Shows live Windows PC vitals in the Herdr app: CPU per core, memory, swap, load, NVIDIA GPU, network, and disks, with a one-word health check. Ports the Vitals mod, which reads only Linux and macOS. |
| [**bryan-duarte/herdwatch**](https://github.com/bryan-duarte/herdwatch) | 1 | Adds a btop-style console and status pill to the Herdr app for monitoring remote SSH hosts over plain SSH without a server daemon. Displays per-core CPU, memory, disk, running agents, listening ports, Git worktrees, and Docker usage with actions to kill processes, forward ports, or clean up worktrees. |
| [**jeffarese/herdr-stats-mod**](https://github.com/jeffarese/herdr-stats-mod) | 1 | Displays live CPU, memory, GPU, network, disk, and temperature metrics in the Herdr app alongside which agent or terminal is consuming them. Adapts its layout to fit sidebars, the status bar, the tab bar, or an edge drawer. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-machine-vitals-and-resource-monitors)**

### Herdr app live diagrams of agents and their helpers

*14 projects. Panels and sidebar blocks that show agents, subagents and helpers as a nested tree or live diagram.*

| Project | Stars | What it does |
|---|--:|---|
| [**MarcozVD/herdr-agent-flow**](https://github.com/MarcozVD/herdr-agent-flow) | 11 | Maps agents, subagents and their messages in the current Herdr app space as a live diagram or timeline. |
| [**LeaveMyYard/herdr-panorama**](https://github.com/LeaveMyYard/herdr-panorama) | 3 | Shows Claude Code agent sessions and their subagents in a Herdr TUI swarm view, with native Herdr app sidebar and graph mods. |
| [**adamentwistle/herdr-herd**](https://github.com/adamentwistle/herdr-herd) | 2 | Adds a side panel mapping everything a Claude Code session started, with a row per agent describing what it is doing. |
| [**fedorovvvv/herdr-omp-progress**](https://github.com/fedorovvvv/herdr-omp-progress) | 2 | Shows how many subagents each omp agent has working and its progress in the Herdr app Agents panel, grouped by space. Includes omp extensions that report the data. |
| [**sanshansss/herdr-routing-layout**](https://github.com/sanshansss/herdr-routing-layout) | 2 | Adds a Herdr app layout and Routing panel that animates live Magpie agent-to-model routing alongside per-session context window breakdowns. Keeps the Skillshare panel available while toggling the Routing view beside Files and Changes. |
| [**jenthous/herdr-app-agent-map**](https://github.com/jenthous/herdr-app-agent-map) | 1 | Opens one Herdr app window with a board per computer and a tree of hc session, space, tab, agent, and sub-agents, with jump-to-agent. Shows which agents are waiting for you. |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-live-diagrams-of-agents-and-their-helpers)**

### Herdr app chat views for agent terminals

*13 projects. Mods that render a coding agent's terminal session as a chat with message bubbles, tool cards and a reply box.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-chat**](https://github.com/ChmaraX/herdr-chat) | 35 | Adds a native chat interface in Herdr app tabs for Pi, Claude Code and Codex, with streamed messages and tool approval cards. |
| [**AIPIXZ/herdr-chat-plus**](https://github.com/AIPIXZ/herdr-chat-plus) | 6 | Adds a Chat and TUI Herdr app layout for Claude Code, Codex, and Antigravity sessions with rich Markdown rendering, file and diff previews, and queued follow-up messages. Also includes multi-route SSH machine switching, image zoom previews, and Catppuccin light and dark themes. |
| [**tackcrypto1031/tackbear-herdr-mod**](https://github.com/tackcrypto1031/tackbear-herdr-mod) | 4 | Adds a Herdr app layout with a chat-style input box, file and image attachments, and model and reasoning controls. |
| [**adamentwistle/herdr-claude-chat**](https://github.com/adamentwistle/herdr-claude-chat) | 3 | Swaps a live Claude Code session between its terminal and a chat view with one key. |
| [**ryanrozich/herdr-agent-threads**](https://github.com/ryanrozich/herdr-agent-threads) | 2 | Opens a Herdr app pane beside an agent terminal that shows the session as a chat, with each prompt in a bubble and the reply beneath it. |

**[All 13 projects →](catalog/03-herdr-app-mods.md#herdr-app-chat-views-for-agent-terminals)**

### Herdr app prompt history, turn summaries and agent timelines

*12 projects. Panels that list the prompts you sent, summarize finished turns, replay agent runs or show a plan or tool-call log.*

| Project | Stars | What it does |
|---|--:|---|
| [**sodiumsun/agenttrail · herdr/agenttrail**](https://github.com/sodiumsun/agenttrail/tree/main/herdr/agenttrail) | 1,082 | Shows a read-only project map beside Herdr app terminals, using PLAN.md or inferred Git branches and worktrees. |
| [**dendenlarin/herdr-agent-plans**](https://github.com/dendenlarin/herdr-agent-plans) | 11 | Shows your coding agent's plan beside it in the Herdr app, taken from Claude Code plan mode and Codex Plan Mode. One panel per space. |
| [**adamentwistle/herdr-timelapse**](https://github.com/adamentwistle/herdr-timelapse) | 2 | Adds an overlay to the Herdr app that replays a past Claude Code agent run in 30 seconds to 2 minutes. Shows agents, tool calls and a draggable timeline. |
| [**doominkim/herdr-prompt-jump**](https://github.com/doominkim/herdr-prompt-jump) | 1 | Lists the prompts typed into the focused Claude Code, Codex or omp session in a Herdr app side panel, oldest first. Clicking one jumps the terminal to that point. |
| [**doanhthong/herdr-atd-convo-readmode**](https://github.com/doanhthong/herdr-atd-convo-readmode) | 1 | Opens a Read Mode tab or docked sidebar in the Herdr app that renders agent conversations and copied terminal text as formatted Markdown documents with a prompt table of contents and collapsed tool-call summaries. |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-prompt-history-turn-summaries-and-agent-timelines)**

### Herdr app Git sidebar for staging, stashing and branch switching

*28 projects. Side panels and lazygit launchers for staging, committing, stashing and switching branches in the focused repository.*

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

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-git-sidebar-for-staging-stashing-and-branch-switching)**

### Herdr app branch-graph overlays with merge and rebase actions

*8 projects. Panels and overlays that draw the branch and commit graph and offer merge, rebase and other history actions.*

| Project | Stars | What it does |
|---|--:|---|
| [**rabeeh-ta/herdr-git-graph**](https://github.com/rabeeh-ta/herdr-git-graph) | 56 | Shows a Git commit graph in the Herdr app and offers branch, merge, rebase, and other repository actions. |
| [**TomiXRM/git-grapher**](https://github.com/TomiXRM/git-grapher) | 4 | Adds a git client to the Herdr app with a commit graph, diffs, branches, worktrees, stashes, and common git operations in a tab or pane. |
| [**kaishin/herdr-git-mod**](https://github.com/kaishin/herdr-git-mod) | 0 | Adds a Git panel for the focused terminal's checkout with a commit graph, open pull requests and branch switching. Asks for confirmation before pull, push, branch switch and PR checkout. |
| [**dhoaibao/herdr-mods · git-panel**](https://github.com/dhoaibao/herdr-mods/tree/main/git-panel) | 0 | Opens a repository overlay in the Herdr app with a colored commit graph, everyday git buttons, and views of branches, tags, stashes and the reflog, with cherry-pick, revert, stash and branch actions. |

**[All 8 projects →](catalog/03-herdr-app-mods.md#herdr-app-branch-graph-overlays-with-merge-and-rebase-actions)**

### Herdr app code-review panes with inline comments and threads

*28 projects. Panes that show an agent's diffs with inline comments, walkthroughs and review threads, then send the feedback back to the agent.*

| Project | Stars | What it does |
|---|--:|---|
| [**iampedii/herdr-redline**](https://github.com/iampedii/herdr-redline) | 40 | Reviews GitHub pull requests and GitLab merge requests in the Herdr app with worktree checkout, diffs, and inline comments. |
| [**vytasgavelis/herdr-reviewer**](https://github.com/vytasgavelis/herdr-reviewer) | 17 | Adds syntax-colored diffs and inline review comments to the Herdr app Changes panel and sends comments to an agent. |
| [**jakub-tucek/herdr-annotator**](https://github.com/jakub-tucek/herdr-annotator) | 11 | Adds code review to the Herdr app with branch and working-tree diffs, inline comments and GitHub pull-request threads for local or SSH worktrees. |
| [**dmazlum/herdr-walkthrough**](https://github.com/dmazlum/herdr-walkthrough) | 10 | Uses Claude Code to turn a repository diff into an ordered, explained walkthrough in the Herdr app. |
| [**jobace78/herdr-hunk-pane**](https://github.com/jobace78/herdr-hunk-pane) | 4 | Opens a hunk pane in the current Herdr app tab showing the uncommitted changes of the git repositories you add to it. Notes written there reach your agents, which answer in the note's thread. |
| [**Mantiq-com/herdr-commit-review**](https://github.com/Mantiq-com/herdr-commit-review) | 3 | Reviews a branch, chosen commits or uncommitted changes like a pull request, with per-file checkboxes and line comments. A small command lets agents read, answer and resolve comments or leave their own. |
| [**rgonek/Juhas**](https://github.com/rgonek/Juhas) | 3 | Reviews your agent's commits, a branch's combined diff or uncommitted work in unified or split view in the Herdr app. Collects line, range and file comments into one review and sends it to your agent. |
| [**yycholla/herdr-easel-mod**](https://github.com/yycholla/herdr-easel-mod) | 2 | Adds a native GPUI review pane beside a coding agent terminal with artifact versions, source, annotations and agent chat. Includes a Rust helper and MCP server. |

**[All 28 projects →](catalog/03-herdr-app-mods.md#herdr-app-code-review-panes-with-inline-comments-and-threads)**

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

*32 projects. Panels, badges and dialogs that list your pull requests and merge requests with CI, checks and review state.*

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

**[All 32 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-and-gitlab-pull-request-panels)**

### Herdr app worktree setup and per-worktree helpers

*15 projects. Mods that create worktrees with agents, copy ignored files into them, run setup scripts and open a space per worktree.*

| Project | Stars | What it does |
|---|--:|---|
| [**BowgartField/herdr-layout-worktree-bootstrap**](https://github.com/BowgartField/herdr-layout-worktree-bootstrap) | 2 | Copies local files into a new worktree and runs its setup script, and runs teardown on removal, with native progress in the Herdr app. Uses only JavaScript mods and a POSIX sh worker. |
| [**saefty/herdr-corgi-worktrees**](https://github.com/saefty/herdr-corgi-worktrees) | 1 | Tracks local Git checkouts and agent worktrees with unpushed commits or recent changes in a Herdr app panel, with one-click links to open them in an editor or space. Also draws a colored branch-lane commit history tree locally without fetching or modifying repositories. |
| [**SentioLabs/herdr-wt**](https://github.com/SentioLabs/herdr-wt) | 1 | Opens, creates, and removes Git worktrees with worktrunk from a single Herdr app dialog across local and remote machines. |
| [**radiosilence/grove**](https://github.com/radiosilence/grove) | 0 | Opens a git worktree dialog with Worktrees, Pull requests, Issues and Folders tabs behind one search box. Opens the selection as a space, creating the worktree first when needed. |
| [**geooff/herdr-one-agent-one-worktree**](https://github.com/geooff/herdr-one-agent-one-worktree) | 0 | Opens one Herdr app dialog that starts a new space with an agent in its own git worktree, following the one agent, one worktree, one PR pattern. Names the space after the issue and later the PR. |
| [**madwire/herdr-worktreeinclude**](https://github.com/madwire/herdr-worktreeinclude) | 0 | Copies the gitignored files listed in a .worktreeinclude file, such as .env, into every new git worktree of a repo. Works with Herdr's New worktree, Claude Code and plain git worktree add. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-worktree-setup-and-per-worktree-helpers)**

### Herdr app file explorers and Files panel upgrades

*26 projects. Replacements and add-ons for the Files panel, with trees, git status, tabs, transfers, wrapping and context menus.*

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

**[All 26 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-explorers-and-files-panel-upgrades)**

### Herdr app Markdown readers and file previewers

*30 projects. Panes and panels that render Markdown, HTML, PDF and image files next to the terminal.*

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

**[All 30 projects →](catalog/03-herdr-app-mods.md#herdr-app-markdown-readers-and-file-previewers)**

### Herdr app file and content search dialogs

*6 projects. Fuzzy and ripgrep dialogs that search files by name or content from the focused terminal's folder.*

| Project | Stars | What it does |
|---|--:|---|
| [**napalmpapalam/herdr-find-in-files**](https://github.com/napalmpapalam/herdr-find-in-files) | 2 | Searches the focused terminal repo with ripgrep in a JetBrains-style dialog, showing hits as you type with a preview of the selected lines. |
| [**Mantiq-com/herdr-telescope**](https://github.com/Mantiq-com/herdr-telescope) | 2 | Opens a telescope.nvim-style dialog in the Herdr app that searches files by name or content with fuzzy, exact or regex matching. Previews the match and opens it in your editor at that line. |
| [**arjunmahishi/herdr-file-picker**](https://github.com/arjunmahishi/herdr-file-picker) | 1 | Opens fzf in a centered dialog on Cmd+O over the focused terminal's directory, and runs mapped fzf keys on the picked file in a split or popup. |
| [**andre0xFF/herdr-mods**](https://github.com/andre0xFF/herdr-mods) | 0 | Adds Zed-style project search and replace to the Herdr app, with matches grouped by file, a live preview, regex and glob options, inline replace and undo. Enter opens a match in a viewer pane beside your shell. |

**[All 6 projects →](catalog/03-herdr-app-mods.md#herdr-app-file-and-content-search-dialogs)**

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

*12 projects. Mods that show a Chromium browser, a terminal browser or another macOS window inside a Herdr app pane.*

| Project | Stars | What it does |
|---|--:|---|
| [**Abrahamism/herdr-browser**](https://github.com/Abrahamism/herdr-browser) | 7 | Controls a dedicated Chromium browser through CDP and adds a Herdr app panel for listing and switching its tabs. |
| [**DeevsDeevs/deevs-herdr-kit**](https://github.com/DeevsDeevs/deevs-herdr-kit) | 7 | Adds Herdr app mods for viewing and controlling agent-browser sessions and browsing images from agent conversations. |
| [**vedovato/terminal-browser-qa-walk**](https://github.com/vedovato/terminal-browser-qa-walk) | 2 | Opens a terminal-browser window beside your terminals from a popup where you type a URL and choose where it opens. |
| [**Stormxftw/herdr-webtab**](https://github.com/Stormxftw/herdr-webtab) | 2 | Embeds a live Chromium browser tab natively inside the Herdr app that you and Claude Code, Codex, or Pi can share over CDP and MCP. Includes a browser tab strip, console error strip, observe-only toggle, and shell command guard. |
| [**jeffarese/chrome-pane**](https://github.com/jeffarese/chrome-pane) | 1 | Embeds your live, signed-in macOS Chrome session inside a Herdr pane via remote debugging so both you and coding agents can inspect and drive authenticated pages. Ships with a Herdr app mod, tab controls, and an agent skill. |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-embedded-browsers-and-window-viewers)**

### Herdr app diagram, drawing and generated-UI panes

*13 projects. Panes that draw Mermaid flowcharts, codebase maps, Excalidraw sketches, annotated screenshots and agent-written UI.*

| Project | Stars | What it does |
|---|--:|---|
| [**chappse6/herdr-blueprint-app**](https://github.com/chappse6/herdr-blueprint-app) | 26 | Displays agent-written Mermaid flowcharts beside Herdr app sessions and sends clicked diagram changes back to the agent. |
| [**lukachi/openGPUI**](https://github.com/lukachi/openGPUI) | 3 | Draws native UI an agent writes in OpenUI Lang, such as forms, tables, charts and diagrams, in a Herdr app pane. Sends button clicks and form values back to the agent. |
| [**MarcozVD/herdr-pizarra**](https://github.com/MarcozVD/herdr-pizarra) | 1 | Adds a shared whiteboard beside your terminal as a Herdr app mod, Herdr TUI plugin, and Claude Code plugin with pen, shapes, arrows, notes, and screens. Sends PNG snapshots, scene JSON, and human edit diffs directly to coding agents. |
| [**petertornstrand/herdr-app-diagrams**](https://github.com/petertornstrand/herdr-app-diagrams) | 1 | Draws Mermaid flowcharts requested from an agent, such as session plans, processes, or data models, in a Herdr app side panel or pane with pan, zoom, and macOS PNG export. Lets you annotate boxes in edit mode to send diagram or code updates back to the agent and retains unpinned diagrams for 30 days. |
| [**zengjie/herdr-floorplan**](https://github.com/zengjie/herdr-floorplan) | 1 | Explores Floorplan codebase architecture maps in a native Herdr app tab so you can trace dependencies, inspect call paths, and generate maps or ask questions with Codex. |

**[All 13 projects →](catalog/03-herdr-app-mods.md#herdr-app-diagram-drawing-and-generated-ui-panes)**

### Herdr app copy, quote, selection and dictation helpers

*22 projects. Mods that copy, quote or pick text from terminal output, synchronize typing across panes or dictate speech into an agent.*

| Project | Stars | What it does |
|---|--:|---|
| [**korolr/herdr-prompt-editor**](https://github.com/korolr/herdr-prompt-editor) | 3 | Replaces the external prompt editor for Ctrl+G in Claude Code, Codex, and Pi with a docked multi-line text editor inside the Herdr app pane. Preserves unsent drafts, supports undo and redo, and submits prompts on Enter. |
| [**jspoynor/herdr-copy-on-select**](https://github.com/jspoynor/herdr-copy-on-select) | 2 | Copies text to the clipboard as soon as you release the mouse after selecting in any Herdr app terminal. |
| [**zamonia500/herdr-copy-mode**](https://github.com/zamonia500/herdr-copy-mode) | 2 | Opens a terminal's screen and scrollback read-only in nvim in a new tab, giving the Herdr app a tmux or WezTerm-style keyboard copy mode. Yanks go to the system clipboard. |
| [**ohneda/herdr-sync-panes**](https://github.com/ohneda/herdr-sync-panes) | 1 | Types into every terminal of one Herdr app tab at once, like tmux synchronize-panes. A tab bar pill shows the sync state and stops it with a click. |
| [**saefty/herdr-corgi-dictate**](https://github.com/saefty/herdr-corgi-dictate) | 1 | Adds local, private dictation to the Herdr app: press a key, speak, and the transcribed text lands in the focused terminal, ready to edit before sending. |
| [**RoverWillemars/Herdr-Voice-Agent**](https://github.com/RoverWillemars/Herdr-Voice-Agent) | 0 | Reads agents' replies aloud in a floating banner in the Herdr app, summarizing long ones with Claude Haiku, and lets you speak a prompt to the focused agent. Uses Piper voices chosen per agent. |
| [**Theyisuskill/herdr-voice**](https://github.com/Theyisuskill/herdr-voice) | 0 | Adds a dictation control to the Herdr app layout status row that records, transcribes and delivers speech into the focused terminal, with a cancel control and a five-minute cap. |

**[All 22 projects →](catalog/03-herdr-app-mods.md#herdr-app-copy-quote-selection-and-dictation-helpers)**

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

*21 projects. Panels that list issues and tickets from GitHub, Jira, Plane, OneDev and Kaneo and start an agent on one.*

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/herdr-issues**](https://github.com/jankeesvw/herdr-issues) | 18 | Adds a GitHub issues panel to the Herdr app for reading, commenting on, assigning, and closing issues. |
| [**greenflagged/herdr-forge**](https://github.com/greenflagged/herdr-forge) | 13 | Opens GitHub or GitLab project panels in the Herdr app and hands issues or merge requests to agents. |
| [**demirelio/herdr-fizzy**](https://github.com/demirelio/herdr-fizzy) | 2 | Embeds Fizzy boards, cards, and notifications in the Herdr app side panel through the fizzy CLI. Supports editing and moving cards across lanes and inserting or launching card references into coding agents. |
| [**sockiplastsmurfen/herdr-codebasehq**](https://github.com/sockiplastsmurfen/herdr-codebasehq) | 2 | Adds a Codebase HQ tickets panel and Kanban board to the Herdr app, matched automatically to the focused repository's git remote. Lets you search, filter, read, reply to, and create tickets or start coding agents on them. |
| [**hilmimuktitama/herdr-app-jira-peek**](https://github.com/hilmimuktitama/herdr-app-jira-peek) | 1 | Adds a Herdr app panel that watches the focused terminal for Jira issue keys and shows the matching issue beside it. Connects to Jira with the access you grant and ships docs, security policy and changelog. |
| [**mbaljeetsingh/herdr-tasks**](https://github.com/mbaljeetsingh/herdr-tasks) | 0 | Adds a Tasks panel beside Files and Changes in the Herdr app that lists your GitHub project board cards for the current repo. Starts a worktree and agent for a card and shows Claude and Codex plan usage in the status bar. |
| [**tuix-app/tuix · packages/herdr**](https://github.com/tuix-app/tuix/tree/main/packages/herdr) | 0 | Adds a Tuix button to the Herdr app tab bar that opens a panel of your Tuix issues for the current space's project. Starts coding agents to fix them and needs a Tuix account to sign in. |

**[All 21 projects →](catalog/03-herdr-app-mods.md#herdr-app-github-jira-and-self-hosted-issue-panels)**

### Herdr app spec, plan-file and ticket-file panels

*14 projects. Panels that read repository specs, plans and file-based tickets such as OpenSpec, Concord, kata and Wayfinder.*

| Project | Stars | What it does |
|---|--:|---|
| [**yacoubb/herdr-app-mods**](https://github.com/yacoubb/herdr-app-mods) | 6 | Adds a Herdr app Wayfinder panel that graphs Markdown decision tickets and starts tickets in Claude Code tabs. |
| [**AshMcConnell/herdr-openspec**](https://github.com/AshMcConnell/herdr-openspec) | 5 | Shows OpenSpec changes and task lists in a Herdr app panel and lets users update tasks or archive changes. |
| [**CorrectRoadH/Concord · concord**](https://github.com/CorrectRoadH/Concord/tree/master/concord) | 0 | Adds a Herdr app panel for reading a project's Concord specs next to a coding agent, with the spec document list, Markdown body, linked tests and implementing code. |
| [**gadenbuie/herdr-mod-kata**](https://github.com/gadenbuie/herdr-mod-kata) | 0 | Shows the space's kata issues as a read-only tree in a Herdr app panel, with status, branch and text filters and a detail view. Adds a Kata button beside Files and Changes when the tab-host mod is installed. |
| [**josedugu/sdd-focused**](https://github.com/josedugu/sdd-focused) | 0 | Adds a Specs panel to the Herdr app for spec-driven development that lists the active project's Markdown spec files by status such as Pending and Paused. |
| [**lgranie/herdr-pocock-layout**](https://github.com/lgranie/herdr-pocock-layout) | 0 | Shows a repo's .scratch issue tracker as a status board in a right-hand panel of the Herdr app. Adds a grill-input mod and idea-oriented tab and space lists. |

**[All 14 projects →](catalog/03-herdr-app-mods.md#herdr-app-spec-plan-file-and-ticket-file-panels)**

### Herdr app project task boards and to-do lists

*33 projects. Project task boards, per-agent to-do lists, beads panels and local task managers that track work and hand tasks to agents.*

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
| [**lingfromSh/herdr-layouts**](https://github.com/lingfromSh/herdr-layouts) | 0 | Adds a tsk task-progress column and a skillshare sync column beside the terminal in the Herdr app, with Start and Done buttons that run an agent on a task. |

**[All 33 projects →](catalog/03-herdr-app-mods.md#herdr-app-project-task-boards-and-to-do-lists)**

### Herdr app deployment, CI and monitoring panels

*8 projects. Panels for Vercel, Cloudflare, Supabase, n8n, PostHog and Sentry that show deployments, failed pipelines and live events.*

| Project | Stars | What it does |
|---|--:|---|
| [**SaifHarding/herdr-cloudflare**](https://github.com/SaifHarding/herdr-cloudflare) | 36 | Shows Cloudflare Pages and Workers deployment status in the Herdr app header and reports failed deployments. |
| [**SaifHarding/herdr-flowdeck**](https://github.com/SaifHarding/herdr-flowdeck) | 4 | Monitors n8n workflows from Herdr by drawing each workflow as a live graph with runs overlaid, grouping failures by cause and toasting on failure. Read-only, keeps keys in the system keychain, and includes a demo instance. |
| [**Applelo/herdr-pipelines**](https://github.com/Applelo/herdr-pipelines) | 0 | Adds a Pipelines button to the Herdr app status bar that turns red with a count when a pipeline fails. Opens a popup of GitLab, Bitbucket and GitHub pipelines per repo and deploy environment. |
| [**shoobah/herdr-sentry**](https://github.com/shoobah/herdr-sentry) | 0 | Opens a Herdr app popup of your Sentry issues with the latest exception, stack and tags of each. Resolves, archives or takes an issue and starts an agent on it. |

**[All 8 projects →](catalog/03-herdr-app-mods.md#herdr-app-deployment-ci-and-monitoring-panels)**

### Herdr app container, database and cloud browsers

*16 projects. Read-only panels for Docker containers, Postgres, AWS, Coder workspaces, daemons and local dev environments.*

| Project | Stars | What it does |
|---|--:|---|
| [**iankressin/herdr-postgres-notebook**](https://github.com/iankressin/herdr-postgres-notebook) | 3 | Adds a PostgreSQL notebook browser mod to the Herdr app for organizing SQL queries in folders and viewing results as tables, column summaries, or 15 chart types. Connects to your local Claude Code or Codex CLI to write, fix, and edit queries in plain English. |
| [**iml885203/orbit · integrations/herdr-app**](https://github.com/iml885203/orbit/tree/main/integrations/herdr-app) | 2 | Controls local Orbit environments from the Herdr app, with services, logs, traces and SQL panels. Requires the Orbit CLI. |
| [**tedeling/herdr-postgres**](https://github.com/tedeling/herdr-postgres) | 2 | Adds a read-only Postgres browser tab to the Herdr app with databases, schemas, tables, the first 50 rows, and row search. A sidebar list opens the browser for a chosen database. |
| [**aviv-baruch/herdr-containers**](https://github.com/aviv-baruch/herdr-containers) | 1 | Adds a Containers panel to the Herdr app sidebar listing Docker containers on this machine, including dev containers. |
| [**gaspb/furet**](https://github.com/gaspb/furet) | 1 | Provides a lightweight Postgres and ClickHouse database explorer for Herdr app, standalone GPUI, and terminal CLI use. Auto-discovers Docker databases, opens remote connections read-only by default, manages tunnels, and exposes furet query to coding agents. |
| [**matthisk/herdr-sbx**](https://github.com/matthisk/herdr-sbx) | 1 | Adds two Herdr app mods for Docker Sandboxes (`sbx`): a Sandboxes sidebar panel with CPU, memory, and disk usage plus start, stop, and shell actions, and sandbox badges on the Agents panel. |

**[All 16 projects →](catalog/03-herdr-app-mods.md#herdr-app-container-database-and-cloud-browsers)**

### Herdr app task runners, simulators and device launchers

*7 projects. Panels that run build tasks, launch configurations, Android or iOS simulators and device flows.*

| Project | Stars | What it does |
|---|--:|---|
| [**wobsoriano/herdr-sim**](https://github.com/wobsoriano/herdr-sim) | 43 | Opens an interactive iOS simulator or Android emulator beside code and terminals in the Herdr app. |
| [**ernestjsf/herdr-devices**](https://github.com/ernestjsf/herdr-devices) | 8 | Adds a Herdr app side panel for iOS and Android devices and simulators, with device actions and Maestro flow runs. |
| [**zayser99/herdr-mods · launch**](https://github.com/zayser99/herdr-mods/tree/main/launch) | 2 | Adds a sidebar panel to the Herdr app that turns .vscode/launch.json configurations and tasks into play buttons. Each one runs in its own tab with restart and stop controls; the UI text is Spanish. |
| [**dev-gvs/herdr-android-run**](https://github.com/dev-gvs/herdr-android-run) | 0 | Runs the Android Studio style build, install and launch flow from Shift+F10 in an Android project, on a connected phone or emulator. Offers Wi-Fi pairing when no device is connected. |

**[All 7 projects →](catalog/03-herdr-app-mods.md#herdr-app-task-runners-simulators-and-device-launchers)**

### Herdr app dialogs for connecting spaces to other machines

*15 projects. Host pickers, SFTP browsers, Wake-on-LAN, WSL and Tailcat dialogs for connecting Herdr app spaces to other machines.*

| Project | Stars | What it does |
|---|--:|---|
| [**thebends2k/herdr-ssh-hosts**](https://github.com/thebends2k/herdr-ssh-hosts) | 5 | Adds a searchable SSH host picker and two-pane SFTP browser to the Herdr app sidebar. |
| [**bugrax/herdr-roam**](https://github.com/bugrax/herdr-roam) | 2 | Migrates a live Herdr app space and its Claude Code or Antigravity CLI sessions to another connected machine. Pauses agents cleanly between turns, rewrites session paths, recreates tabs and folders, and rolls back automatically on failure. |
| [**plopoyop/herdr-wake-on-lan**](https://github.com/plopoyop/herdr-wake-on-lan) | 1 | Lists the remote machines from hc machine ls in the Herdr app and sends a Wake-on-LAN magic packet to ones that stop answering. Offers the same wake action in a toast. |
| [**MayouiY/herdr-ssh-sidebar**](https://github.com/MayouiY/herdr-ssh-sidebar) | 1 | Lists all open `ssh`, `autossh`, and custom-wrapper sessions across machines in a Herdr app sidebar panel, sorted by recent use. Includes a read-only `herdr-ssh` CLI so coding agents can find and read open SSH terminal output. |
| [**mrolafsson/herdr-teleport**](https://github.com/mrolafsson/herdr-teleport) | 0 | Moves a coding agent to another machine from the Herdr app in one key, carrying its conversation, branch and uncommitted work. The agent continues there with its context intact. |
| [**brmkit/shepherd**](https://github.com/brmkit/shepherd) | 0 | Adds a Shepherd side-panel tab to the Herdr app that turns a Proxmox VM template into a connected Herdr machine. |

**[All 15 projects →](catalog/03-herdr-app-mods.md#herdr-app-dialogs-for-connecting-spaces-to-other-machines)**

### Herdr app panels for design, API and developer tools

*24 projects. Panels for single developer tools such as an API client, Figma viewer, LaTeX builder, dependency tree and skill sync.*

| Project | Stars | What it does |
|---|--:|---|
| [**runkids/skillshare · herdr/skillshare**](https://github.com/runkids/skillshare/tree/main/herdr/skillshare) | 3,494 | Adds a Herdr app layout with a skillshare panel for viewing, auditing and syncing skills, agents, MCP servers, plugins and hooks. |
| [**skillsgate/skillsgate**](https://github.com/skillsgate/skillsgate) | 1,463 | Adds a SkillsGate toggle and side panel to the Herdr app for browsing, installing, editing, and managing AI coding-agent skills from skills.sh. Works across 20+ agent tools locally and on SSH-connected Herdr machines. |
| [**runkids/figlens · herdr**](https://github.com/runkids/figlens/tree/main/herdr) | 30 | Adds a figlens layout and panel for viewing local Figma designs and handing screens to agents in the Herdr app. |
| [**greenflagged/herdr-greenflagged**](https://github.com/greenflagged/herdr-greenflagged) | 10 | Displays project dependency trees in the Herdr app and optionally marks npm dependencies with Greenflagged review verdicts. |
| [**yourconscience/tackroom**](https://github.com/yourconscience/tackroom) | 9 | Adds a Herdr app side panel for tackroom, which syncs skills, rules, MCP servers, hooks, and agent roles across 16 coding-agent harnesses with commit pinning, security audits, and a 72-hour cooldown. Shows sync state, pinned sources, and scheduled jobs with controls to sync or toggle harnesses and crons. |
| [**Squantomas/herdr-macos-automation**](https://github.com/Squantomas/herdr-macos-automation) | 2 | Adds an Automations section to the Herdr app sidebar for viewing, running, pausing, and editing scheduled macOS launchd jobs. Uses Claude Code to summarize existing jobs or generate new scripts and launchd plists. |
| [**lucasprag/herdr-automate-everything · app**](https://github.com/lucasprag/herdr-automate-everything/tree/main/app) | 1 | Adds a side panel listing scheduled automations that run a shell script or a coding agent on a cron schedule. Lets you run, pause, edit or delete each one and browse run history. |

**[All 24 projects →](catalog/03-herdr-app-mods.md#herdr-app-panels-for-design-api-and-developer-tools)**

### Herdr app listening-port viewers

*8 projects. Sidebar chips and panels that list the TCP ports your spaces and the machine are listening on, with the owning process, and open or free them.*

| Project | Stars | What it does |
|---|--:|---|
| [**sherlockliu/herdr-berth**](https://github.com/sherlockliu/herdr-berth) | 2 | Lists every listening TCP port on the machine in the Herdr app with the process, project and Docker container that holds it. |
| [**teknologist/herdr-space-ports**](https://github.com/teknologist/herdr-space-ports) | 1 | Shows the listening TCP ports under each space in the Herdr app sidebar. Click a port to open it or forward it over SSH from another machine. |
| [**unickhow/herdr-port-manager**](https://github.com/unickhow/herdr-port-manager) | 1 | Adds a right-side Herdr app panel that lists every listening port on the machine and the process holding it. Lets you stop one process or several at once. |
| [**djf1982/herdr-port-chips**](https://github.com/djf1982/herdr-port-chips) | 0 | Shows each space's and agent's live ports as clickable links in the Herdr app sidebar, for testing several worktrees at once. |

**[All 8 projects →](catalog/03-herdr-app-mods.md#herdr-app-listening-port-viewers)**

### Herdr app now-playing bars and media players

*8 projects. Players and now-playing bars for Spotify, Apple Music, YouTube and local files inside the Herdr app window.*

| Project | Stars | What it does |
|---|--:|---|
| [**craigday/retrowave-herdr**](https://github.com/craigday/retrowave-herdr) | 1 | Displays the RetroWave macOS LED audio spectrum analyzer live inside a Herdr app layout block or floating window. |
| [**alfonsoHR98/herdr-apple-music**](https://github.com/alfonsoHR98/herdr-apple-music) | 0 | Shows the macOS Music now-playing bar with playback buttons at the foot of the Herdr app sidebar. Searches the local library or the Apple Music catalog. |
| [**dogebonker/herdr-player**](https://github.com/dogebonker/herdr-player) | 0 | Opens a floating music player in the Herdr app that plays YouTube links, Spotify links and local files. It wears classic Winamp .wsz skins from a built-in store. |
| [**slashpot/herdr-mods**](https://github.com/slashpot/herdr-mods) | 0 | Adds a music remote to the bottom of the Herdr app sidebar showing what Apple Music, Spotify, Podcasts or a browser tab is playing, with playback buttons. Runs on macOS and Windows 11. |

**[All 8 projects →](catalog/03-herdr-app-mods.md#herdr-app-now-playing-bars-and-media-players)**

### Herdr app games, timers and break-time extras

*12 projects. Small in-window games, lessons, timers and feeds to use while agents work.*

| Project | Stars | What it does |
|---|--:|---|
| [**Ghamza-Jd/herdr-lichess**](https://github.com/Ghamza-Jd/herdr-lichess) | 3 | Adds a Lichess side panel to the Herdr app for puzzles, live games, and playing opponents or the computer. |
| [**adamentwistle/herdr-crawlspace**](https://github.com/adamentwistle/herdr-crawlspace) | 2 | Opens a first-person shooter in a dialog over the Herdr app window to play while agents work, with three levels and a boss. |
| [**adamentwistle/herdr-jumpy-critter**](https://github.com/adamentwistle/herdr-jumpy-critter) | 2 | Opens a one-button flappy-style game in a dialog over the Herdr app window to play while agents work. |
| [**jsainthilaire/herdr-pomodoro**](https://github.com/jsainthilaire/herdr-pomodoro) | 2 | Adds a pomodoro timer chip to the tab bar that, after a break, reports which agents are waiting on you and which finished. |
| [**ryanthedev/herdr-time**](https://github.com/ryanthedev/herdr-time) | 2 | Adds a customizable clock, countdown timers, stopwatches, and one-off or repeating reminders to the Herdr app status bar. Includes animated timer icons, a full reminder list popover, and flashing banners when reminders ring. |

**[All 12 projects →](catalog/03-herdr-app-mods.md#herdr-app-games-timers-and-break-time-extras)**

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

*64 projects in 7 subcategories. Status reporters, MCP servers, chat bridges and alerts that connect agents to herdr-core.* Full list: [catalog/04-status-mcp-and-notifications.md](catalog/04-status-mcp-and-notifications.md).

**Top 12 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**T0mSIlver/localvoxtral**](https://github.com/T0mSIlver/localvoxtral) | 66 | Fully local, real-time dictation for Apple Silicon Macs. It streams speech into the coding-agent session under the cursor, including Claude Code inside a Herdr pane, and uses that session as context for optional text polishing. |
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Monitors and steers Herdr agents by voice from an iPhone app or a Herdr app layout and panel. |
| [**27medkamal/tmux-agent-wizard**](https://github.com/27medkamal/tmux-agent-wizard) | 24 | Brings Herdr agent detection and compatible CLI-driven plugins to tmux. |
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 24 | Reports DeepSeek Harness agent state to herdr-core via OSC 7501 and displays sessions in a Herdr app panel. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Includes the bub-herdr plugin in the Bub contrib monorepo to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**rmngl/herdr-mesh**](https://github.com/rmngl/herdr-mesh) | 15 | Exposes Herdr pane management, agent messaging, and contextual handoffs through an MCP server. |
| [**Mic92/herdr-eternal**](https://github.com/Mic92/herdr-eternal) | 13 | A roaming-friendly transport for `herdr --remote` using QUIC with a WebSocket fallback, exact byte-stream resumption, and OIDC authentication. |
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Adds a stable MCP and OAuth bridge for remote web planners to inspect and control local Herdr workspaces. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks Spanish status announcements on CPU using Kyutai Pocket TTS and Phonon when agents finish or wait for input, with both a Herdr TUI plugin and a Herdr app status-bar mod. Supports remote audio over SSH without reading message contents aloud. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Bridges DeepSeek Harness desktop and web sessions into herdr-core as hc terminals with live status updates. Lets agents start, read, and reply to DSH sessions via hc while syncing approval prompts between both interfaces. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Adds Claude Code MCP tools for managing agents and terminals across Herdr TUI and herdr-core, including remote hosts and session history. |
| [**decocms/chat**](https://github.com/decocms/chat) | 7 | Connects Herdr TUI workspaces to deco.chat collaborative agent rooms through a CLI runner and plugin. Opens a Claude Code or Codex workspace per enabled room and jumps to matching workspaces from room links. |

### MCP and ACP bridges for AI clients

*8 projects. Expose Herdr panes, workspaces, and agent sessions to ChatGPT, Claude Desktop, and other MCP or ACP clients.*

| Project | Stars | What it does |
|---|--:|---|
| [**rmngl/herdr-mesh**](https://github.com/rmngl/herdr-mesh) | 15 | Exposes Herdr pane management, agent messaging, and contextual handoffs through an MCP server. |
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Adds a stable MCP and OAuth bridge for remote web planners to inspect and control local Herdr workspaces. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Adds Claude Code MCP tools for managing agents and terminals across Herdr TUI and herdr-core, including remote hosts and session history. |
| [**HowAreAllWell/gpt-agent-bridge**](https://github.com/HowAreAllWell/gpt-agent-bridge) | 6 | Connects ChatGPT Web to local agents in Herdr TUI to dispatch tasks and review returned results. |

**[All 8 projects →](catalog/04-status-mcp-and-notifications.md#mcp-and-acp-bridges-for-ai-clients)**

### Bridges to other terminals and agent platforms

*11 projects. Connect Herdr workspaces and agents with tmux, Rex, Tern, and external agent platforms.*

| Project | Stars | What it does |
|---|--:|---|
| [**27medkamal/tmux-agent-wizard**](https://github.com/27medkamal/tmux-agent-wizard) | 24 | Brings Herdr agent detection and compatible CLI-driven plugins to tmux. |
| [**decocms/chat**](https://github.com/decocms/chat) | 7 | Connects Herdr TUI workspaces to deco.chat collaborative agent rooms through a CLI runner and plugin. Opens a Claude Code or Codex workspace per enabled room and jumps to matching workspaces from room links. |
| [**DarkoKuzmanovic/tern-herd**](https://github.com/DarkoKuzmanovic/tern-herd) | 2 | Adds a Luau plugin for the Tern terminal to watch and steer herdr-core terminals and coding agents in a parent-child tree. Includes status filters, an activity inbox, read-only watch viewers, and confirmed send or interrupt actions. |
| [**yjsoon/herdrex-bridge**](https://github.com/yjsoon/herdrex-bridge) | 2 | Exposes live herdr-core (hc) terminals as windows inside a Rex session so Herdr agents can be watched and controlled from any Rex client. Includes observe-only mode, single-pass sync, and a systemd user service. |
| [**M1racleShih/herdr-agent-bridge**](https://github.com/M1racleShih/herdr-agent-bridge) | 1 | Bridges personal agents such as Hermes Agent and Grok Bot to Pi and Codex CLI sessions running inside `herdr-core` terminals. Dispatches follow-up rounds in the same session, verifies worktree diffs and test exit codes, and lets users take over the live TUI at any time. |

**[All 11 projects →](catalog/04-status-mcp-and-notifications.md#bridges-to-other-terminals-and-agent-platforms)**

### Agent status reporters and telemetry exporters

*23 projects. Report coding-agent lifecycle states via OSC 7501 or socket APIs and export workspace activity feeds.*

| Project | Stars | What it does |
|---|--:|---|
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 24 | Reports DeepSeek Harness agent state to herdr-core via OSC 7501 and displays sessions in a Herdr app panel. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Includes the bub-herdr plugin in the Bub contrib monorepo to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Bridges DeepSeek Harness desktop and web sessions into herdr-core as hc terminals with live status updates. Lets agents start, read, and reply to DSH sessions via hc while syncing approval prompts between both interfaces. |
| [**Gilamonster-Foundation/newt-agent · newt-tui/src/herdr**](https://github.com/Gilamonster-Foundation/newt-agent/tree/main/newt-tui/src/herdr) | 6 | Reports Newt coding-agent lifecycle states to the Herdr TUI from a pane using its socket API. |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 4 | Bridges a running DeepSeek Harness (dsh) web session to herdr-core and other OSC 7501 supervisors with live lifecycle records. Allows operators to steer turns, inspect status, and approve or reject permission requests from the terminal. |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo Dev CLI sessions and reports them as live agents in Herdr. |
| [**gillesdandrea/bob-herdr**](https://github.com/gillesdandrea/bob-herdr) | 2 | Reports IBM Bob idle, working, blocked, and done states to herdr-core and the Herdr app through OSC 7501 hooks and a command shim. Adds IBM Bob to the Start an agent menu and supports session resume after restarts. |

**[All 23 projects →](catalog/04-status-mcp-and-notifications.md#agent-status-reporters-and-telemetry-exporters)**

### Chat bots and messaging bridges for Slack, Discord and Telegram

*7 projects. Send agent alerts and run two-way prompt or approval threads in Slack, Discord, Telegram, Zulip, and Raft.*

| Project | Stars | What it does |
|---|--:|---|
| [**nhype/telegram-harness**](https://github.com/nhype/telegram-harness) | 4 | Runs Claude Code tasks from Telegram using Hermes Agent to manage Herdr TUI panes and status events. |
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Sends Telegram alerts when agents finish or need input and routes replies back to Herdr TUI or herdr-core agents. |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Sends Telegram, Discord, or Slack alerts when Herdr TUI agents become idle, blocked, or done, with per-status filters. |
| [**paper3300/herdr-slackbot**](https://github.com/paper3300/herdr-slackbot) | 0 | Sends Slack DMs when Claude Code or Codex agents in the Herdr app or Herdr TUI finish, with buttons to answer permission prompts. Lets you send prompts to agents from Slack. |

**[All 7 projects →](catalog/04-status-mcp-and-notifications.md#chat-bots-and-messaging-bridges-for-slack-discord-and-telegram)**

### Desktop, phone and webhook notifications

*4 projects. Deliver agent completion and blocked alerts to desktop trays, iPhone push, browsers, and webhooks.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jaltez/agent-notify**](https://github.com/jaltez/agent-notify) | 0 | Monitors local and WSL Herdr sessions in a tray and sends popups, sounds, commands, or webhooks for agent events. |
| [**keinstn/drover-notify**](https://github.com/keinstn/drover-notify) | 0 | Sends a push alert to the Drover iOS app when a Herdr agent becomes blocked. It uses built-in Node.js features only and stores encrypted pairing information locally. |
| [**weskor/nudge**](https://github.com/weskor/nudge) | 0 | Sends a webhook event when agents finish or get blocked and delivers the reply into the agent's pane. Rate-limits, skips the focused pane, and redacts secrets. |

**[All 4 projects →](catalog/04-status-mcp-and-notifications.md#desktop-phone-and-webhook-notifications)**

### Voice control, dictation and audio alerts

*6 projects. Steer agents by voice, dictate into panes, and play spoken summaries or sound effects on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**T0mSIlver/localvoxtral**](https://github.com/T0mSIlver/localvoxtral) | 66 | Fully local, real-time dictation for Apple Silicon Macs. It streams speech into the coding-agent session under the cursor, including Claude Code inside a Herdr pane, and uses that session as context for optional text polishing. |
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Monitors and steers Herdr agents by voice from an iPhone app or a Herdr app layout and panel. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks Spanish status announcements on CPU using Kyutai Pocket TTS and Phonon when agents finish or wait for input, with both a Herdr TUI plugin and a Herdr app status-bar mod. Supports remote audio over SSH without reading message contents aloud. |
| [**kvm404/Auren · src/auren/hands/herdr.py**](https://github.com/kvm404/Auren/blob/main/src/auren/hands/herdr.py) | 7 | Starts Herdr coding agents through the Auren voice assistant on Omarchy. |

**[All 6 projects →](catalog/04-status-mcp-and-notifications.md#voice-control-dictation-and-audio-alerts)**

### Remote access and SSH helpers

*5 projects. Share Herdr sessions across machines over SSH, Tailscale, and QUIC and forward remote links locally.*

| Project | Stars | What it does |
|---|--:|---|
| [**Mic92/herdr-eternal**](https://github.com/Mic92/herdr-eternal) | 13 | A roaming-friendly transport for `herdr --remote` using QUIC with a WebSocket fallback, exact byte-stream resumption, and OIDC authentication. |
| [**hackerchai/herdr-relay**](https://github.com/hackerchai/herdr-relay) | 6 | Shares Herdr TUI sessions with another computer using encrypted pairing over a LAN, tailnet, or relay. |
| [**skyisthelimit4me/herdr-remote-setup**](https://github.com/skyisthelimit4me/herdr-remote-setup) | 2 | Shares a Linux or macOS Herdr workspace with a Windows or macOS client over Tailscale and OpenSSH using a six-digit PIN pairing flow. Supports optional one-time guest join codes, an add-only tailnet ACL helper, and a client connection watchdog. |

**[All 5 projects →](catalog/04-status-mcp-and-notifications.md#remote-access-and-ssh-helpers)**

---

## 5. Worktrees, sessions, editors and terminal

*103 projects in 17 subcategories. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.* Full list: [catalog/05-worktrees-sessions-and-editors.md](catalog/05-worktrees-sessions-and-editors.md).

**Top 15 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Reviews code diffs, files, and plans in a terminal UI with inline line annotations that pipe back to coding agents. Ships Claude Code, Codex, OpenCode, and Pi plugins that launch revdiff as a Herdr TUI tab or split or a Herdr app overlay. |
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 395 | Opens a persistent Neovim sidebar in Herdr with file search and annotations that can be sent to agents. |
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 307 | Updates Herdr tab titles automatically based on active workspace tasks to keep development contexts organized. |
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Shows agent activity in the Herdr TUI sidebar, grouping workspaces and worktrees and highlighting waiting or stale sessions. |
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors branches, worktrees, diffs, stashes, and commits across multiple Git repositories from a terminal dashboard and VS Code extension. Detects live Herdr TUI, Herdr app, and herdr-core agent sessions and opens or focuses their panes and tabs. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Ports vim-tmux-navigator behavior to Herdr. Direction keys move within Vim or Neovim until an edge is reached, then shift focus to the adjacent Herdr pane based on the pane's foreground process. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Shows agent review and approval prompts in the terminal and reports attention status to the Herdr app through OSC 7501. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Uses a lightweight LLM to derive short workspace and tab names from pane activity, replacing generic numbers or directory labels with current task summaries. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Shows which Herdr agents need attention and lets users jump to panes or start agents. |
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Finds visible file paths and web links on the terminal screen, lets the user select one with fuzzy search, and opens it in a separate split without disturbing the main pane. |
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Shows context meters and provider rate limits for agents running in Herdr. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Reviews Git status and diffs, edits files in Neovim, stages or discards hunks, and commits from a Herdr panel. |
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | A sesh-style Herdr workspace picker with zoxide integration for creating workspaces from frequently used directories. |
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr workspaces into Rex with their tabs, splits, folders, and agent conversations. |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 49 | Opens browser previews beside coding agents in Herdr and shares console errors, network requests, screenshots, and selected page content. |

### Neovim, Vim and terminal-editor setups

*9 projects. Plugins, pane navigators and terminal setups that connect Vim or Neovim with Herdr panes and agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 395 | Opens a persistent Neovim sidebar in Herdr with file search and annotations that can be sent to agents. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Ports vim-tmux-navigator behavior to Herdr. Direction keys move within Vim or Neovim until an edge is reached, then shift focus to the adjacent Herdr pane based on the pane's foreground process. |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 34 | Runs a background Neovim daemon whose splits, focusable floats, and tab pages open as real terminal panes across Herdr TUI, the Herdr app, Rex, tmux, and Zellij. Shares buffers, registers, undo history, and language servers across attached terminals. |
| [**nettlesh/dotfiles**](https://github.com/nettlesh/dotfiles) | 19 | Personal Alacritty, Fish, Herdr, and Neovim dotfiles with workspace navigation and agent-dispatch configuration. |
| [**nwiizo/signalbox.nvim**](https://github.com/nwiizo/signalbox.nvim) | 6 | Controls persistent Herdr coding agents from Neovim with an attention-focused interface. |

**[All 9 projects →](catalog/05-worktrees-sessions-and-editors.md#neovim-vim-and-terminal-editor-setups)**

### VS Code, Emacs, Obsidian and prompt-editor bridges

*5 projects. Extensions and external editor apps that control Herdr spaces, agents and prompts from outside the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 4 | Adds a three-pane Herdr workbench inside Emacs with a spaces and agents sidebar, an embedded Herdr terminal, and a toggleable Overview, Changes, and Files drawer. Supports directional window navigation, fuzzy jumping to attention-needing agents, and ghostel, vterm, or eat backends. |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Edits prompts in a Linux desktop app and sends them to terminal agents running in Herdr, tmux, or Orca. |
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 2 | Opens Herdr TUI or herdr-core agents as live terminal tabs in Obsidian and renders Claude Code sessions in a native view. |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#vs-code-emacs-obsidian-and-prompt-editor-bridges)**

### Workspace pickers and session managers

*9 projects. Searchable pickers, host menus and cross-multiplexer managers for jumping between Herdr workspaces and sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | A sesh-style Herdr workspace picker with zoxide integration for creating workspaces from frequently used directories. |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 24 | Displays sessions and coding agents across tmux, Zellij, and Herdr in a zero-dependency Python sidebar and fullscreen dashboard. Supports live previews, one-key jumping, and creating, renaming, or killing sessions. |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 17 | Searches live workspace metadata, pane output, and optional archived conversations across the Herdr TUI and app, then jumps to or resumes a match. |
| [**0xyg3n/Daedalus**](https://github.com/0xyg3n/Daedalus) | 6 | Manages existing Herdr TUI sessions alongside native terminals and tmux in a Rust workspace manager. |
| [**wraithyy/herdr-waypoint**](https://github.com/wraithyy/herdr-waypoint) | 2 | Saves frequently used project directories as named waypoints in a small text file and opens them as new Herdr workspaces through fzf. |

**[All 9 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-pickers-and-session-managers)**

### Declarative workspace and project launchers

*4 projects. Config-driven launchers that open predefined tabs, panes, project scripts and dev servers in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**ck3mp3r/laio-cli**](https://github.com/ck3mp3r/laio-cli) | 42 | Manages flexbox-inspired multi-window and multi-pane terminal layouts from YAML configurations with Tera templates and lifecycle hooks. Supports tmux natively alongside experimental Herdr, Rex, and Zellij backends. |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Discovers VS Code tasks and project commands such as npm and Cargo scripts and launches them in Herdr TUI tabs or panes. |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Launches tmuxinator-style project configurations into tmux sessions, Herdr TUI workspaces, or Herdr desktop spaces. |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#declarative-workspace-and-project-launchers)**

### Workspace restore, agent resume and session forks

*12 projects. Tools that save and restore Herdr layouts, hibernate or auto-resume idle agents, and fork conversations into new panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr workspaces into Rex with their tabs, splits, folders, and agent conversations. |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 11 | Saves the programs, working directories, layouts and agent conversations in your panes, then relaunches them after a Herdr restart from retained snapshots or reusable named workspaces. Runs as a Herdr TUI plugin and as a Herdr app mod with a dialog for saving and relaunching. |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free memory and resumes them in the same Herdr TUI pane. |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Saves Herdr workspace layouts and commands for later restoration through an fzf picker. |
| [**hmu332233/herdr-agent-restart**](https://github.com/hmu332233/herdr-agent-restart) | 3 | Restarts an idle Claude Code, Codex, Grok, or AGY agent in the same Herdr pane and resumes its session. |

**[All 12 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-restore-agent-resume-and-session-forks)**

### Herdr TUI plugin collections

*5 projects. Multi-plugin repositories that bundle Herdr TUI utilities for agent management, Git views and notifications.*

| Project | Stars | What it does |
|---|--:|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Collects Herdr TUI plugins for agent inboxes, command palettes, Git views, project running and zen mode. |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Bundles bash plugins for guiding many agents: an agent inbox, issue dispatch, fleet board, landing review, second opinion, stuck detector, and worktree cleanup. Includes Herdr app mods and a hub popup with live counts. |
| [**programmarchy/herdr-config**](https://github.com/programmarchy/herdr-config) | 0 | Collects two standalone Herdr TUI plugins, Ambient Sound for macOS Claude Code and Codex audio cues and Email Bridge for routing AgentMail messages into panes. Also includes shareable Herdr app program icons for Claude and Codex. |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#herdr-tui-plugin-collections)**

### Git worktree and multi-repo workspace tools

*7 projects. Helpers that spin up Git worktrees or multi-repo universes as ready-to-run Herdr workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**dkarter/hwt**](https://github.com/dkarter/hwt) | 3 | Creates configured Git worktrees and Herdr TUI workspaces, with dependency setup, isolated ports, and pull-request checkout support. |
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Installs a global git post-checkout hook and companion Herdr app panel to copy ignored files like .env and run per-repository setup commands on every new worktree. |
| [**bfreed/herdr-corral**](https://github.com/bfreed/herdr-corral) | 1 | Creates Git worktrees with environment files, dependencies, and Herdr TUI tabs for agents and development servers. |
| [**cirdes/herdr-reviewq**](https://github.com/cirdes/herdr-reviewq) | 1 | Creates a git worktree and Herdr workspace for each GitHub pull request that requests your review, runs the repo setup commands and removes the worktree after the PR leaves your queue. Adds a Herdr TUI panel with pending reviews, worktree state and CI; panel text is in Portuguese. |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#git-worktree-and-multi-repo-workspace-tools)**

### Live diff reviewers and turn checkpoints

*5 projects. In-pane diff viewers and checkpoint tools for reviewing and annotating agent edits turn by turn.*

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Reviews code diffs, files, and plans in a terminal UI with inline line annotations that pipe back to coding agents. Ships Claude Code, Codex, OpenCode, and Pi plugins that launch revdiff as a Herdr TUI tab or split or a Herdr app overlay. |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Shows changes from each agent turn for incremental diff review in Herdr TUI. |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Creates Hunk review checkpoints at Herdr agent turn boundaries so users can review changes since the previous turn. |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#live-diff-reviewers-and-turn-checkpoints)**

### Git status, pull request and issue panels

*6 projects. Source-control dashboards, PR badges and repository issue boards embedded in Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors branches, worktrees, diffs, stashes, and commits across multiple Git repositories from a terminal dashboard and VS Code extension. Detects live Herdr TUI, Herdr app, and herdr-core agent sessions and opens or focuses their panes and tabs. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Reviews Git status and diffs, edits files in Neovim, stages or discards hunks, and commits from a Herdr panel. |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists the open pull requests and issues of the current repo in a Herdr side pane, with review state, checks, and labels. Works with GitHub, GitLab, and self-hosted instances. |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks each Claude Code or Codex pane in Herdr with the pull requests its session touched as open, merged or closed icons. Adds a Changes panel and a workspace, worktree and session tree. |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#git-status-pull-request-and-issue-panels)**

### File managers, path hints and reply capture

*4 projects. Terminal file managers, path and URL extractors, and tools for capturing agent replies.*

| Project | Stars | What it does |
|---|--:|---|
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Finds visible file paths and web links on the terminal screen, lets the user select one with fuzzy search, and opens it in a separate split without disturbing the main pane. |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 8 | Extracts file paths and URLs from recent pane output and Claude Code transcripts, then presents them in a fuzzy finder for quick opening. |
| [**dmazlum/herdr-fleece**](https://github.com/dmazlum/herdr-fleece) | 2 | Frames the last answer of a Claude Code or Codex agent as rendered Markdown, then copies, saves or sends it. A dock pane lists edited files and the code, commands, paths and links from recent turns, and one key copies or opens each. |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#file-managers-path-hints-and-reply-capture)**

### Markdown, diagram and browser previews

*4 projects. Split-pane viewers that render Markdown, Mermaid and architecture diagrams, or live web pages beside agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 49 | Opens browser previews beside coding agents in Herdr and shares console errors, network requests, screenshots, and selected page content. |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Shows live Mermaid diagram previews for Claude Code and Codex output inside Herdr. |
| [**azihsoyn/herdfold**](https://github.com/azihsoyn/herdfold) | 1 | Reads Markdown, EPUB, diffs and other long text as facing pages split across two Herdr panes, with a shelf of books, bookmarks, notes, search and an ask-the-agent key. Shows one page at a time outside Herdr. |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#markdown-diagram-and-browser-previews)**

### Pane navigation, tiled overviews and keybinding helpers

*5 projects. Utilities for moving across panes, tiling live agent grids and learning Herdr shortcuts.*

| Project | Stars | What it does |
|---|--:|---|
| [**cskwork/herdr-cheatsheet**](https://github.com/cskwork/herdr-cheatsheet) | 4 | Summarizes Herdr TUI keybindings and CLI commands in a printable cheatsheet with an agent setup prompt. |
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Coaches Herdr app keyboard shortcuts by toasting the missed hotkey whenever you navigate spaces, tabs, or panes with the mouse. Tracks key-versus-mouse counts, ranks shortcuts to learn, and lets you bind unused actions from one panel. |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | An early navigation plugin designed to move with Ctrl+h/j/k/l across Herdr panes and wrap at workspace boundaries. |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#pane-navigation-tiled-overviews-and-keybinding-helpers)**

### Sidebar agent grouping and attention overlays

*7 projects. Sidebar trees, overlays and fleet views that group agents by project and surface blocked or waiting sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Shows agent activity in the Herdr TUI sidebar, grouping workspaces and worktrees and highlighting waiting or stale sessions. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Shows which Herdr agents need attention and lets users jump to panes or start agents. |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Adds a live sidebar progress for slow shell commands, not just coding agents. |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Shows Claude Code and Codex session graphs and a fleet view for Herdr TUI agents. |

**[All 7 projects →](catalog/05-worktrees-sessions-and-editors.md#sidebar-agent-grouping-and-attention-overlays)**

### Workspace marks, themes and approval prompts

*6 projects. Plugins that tag workspaces with notes or colors, theme Herdr TUI, and surface sandbox or command approval prompts.*

| Project | Stars | What it does |
|---|--:|---|
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Shows agent review and approval prompts in the terminal and reports attention status to the Herdr app through OSC 7501. |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Adds Flexoki light and dark themes to Herdr TUI, including an automatic appearance option. |
| [**geshido/icomark**](https://github.com/geshido/icomark) | 1 | Marks Herdr TUI tabs with workflow status and optional comments through keybindings or scripts. |
| [**EdJ/wsp**](https://github.com/EdJ/wsp) | 0 | Tracks projects, tasks, notes, and tags alongside live Herdr workspaces and publishes the combined context to the sidebar. |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#workspace-marks-themes-and-approval-prompts)**

### Automatic tab and workspace namers

*5 projects. Tools that rename Herdr tabs and workspaces from AI summaries or active agent session titles.*

| Project | Stars | What it does |
|---|--:|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 307 | Updates Herdr tab titles automatically based on active workspace tasks to keep development contexts organized. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Uses a lightweight LLM to derive short workspace and tab names from pane activity, replacing generic numbers or directory labels with current task summaries. |
| [**zee-sh/herdr-auto-rename**](https://github.com/zee-sh/herdr-auto-rename) | 0 | Names Herdr tabs and pane borders after each agent's session name, live, including Claude Code's /rename. Includes Herdr app mods. |

**[All 5 projects →](catalog/05-worktrees-sessions-and-editors.md#automatic-tab-and-workspace-namers)**

### Subscription quota and context monitors

*6 projects. Sidebar meters, tab-bar gauges and telemetry panes tracking provider rate limits, token costs and context usage.*

| Project | Stars | What it does |
|---|--:|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Shows context meters and provider rate limits for agents running in Herdr. |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 1 | Adds one sidebar row per Claude Code, Codex, or Antigravity CLI agent with its context-window use, from a single dependency-free Python file. Sidebar configuration can turn readings above 50% red. |
| [**EMRahman/herdr-usage-monitor**](https://github.com/EMRahman/herdr-usage-monitor) | 0 | Shows percent of subscription allowance remaining in the Herdr tab bar, with a modal for limits and reset countdowns. Covers Claude Code, Codex, Cursor, Grok, Copilot, and more. |
| [**CarlosPlasencia/agent-limits**](https://github.com/CarlosPlasencia/agent-limits) | 0 | Tracks Claude Code and Codex 5-hour and 7-day subscription limits and reset countdowns across a CLI, Herdr TUI plugin, Herdr app window mod, and macOS menu bar app. Sends macOS notifications when windows cross thresholds or reset. |

**[All 6 projects →](catalog/05-worktrees-sessions-and-editors.md#subscription-quota-and-context-monitors)**

### System resource and custom status displays

*4 projects. Status bars and mini dashboards showing machine or per-workspace CPU, memory and disk usage.*

| Project | Stars | What it does |
|---|--:|---|
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 34 | Shows Linux CPU and memory use per Herdr workspace relative to total capacity. |
| [**satoshi-hashimoto52/herdr-custom**](https://github.com/satoshi-hashimoto52/herdr-custom) | 0 | Extends Herdr with custom UI elements, status indicators, and resource usage displays. |
| [**matheuseabra/mbtop**](https://github.com/matheuseabra/mbtop) | 0 | Provides a tiny, minimal system monitor built to rendered as small herdr/tmux dashboard panes. |

**[All 4 projects →](catalog/05-worktrees-sessions-and-editors.md#system-resource-and-custom-status-displays)**

---

## 6. Apps, clients and installation

*167 projects in 21 subcategories. Desktop, mobile and web clients, companion apps and installers for herdr-core.* Full list: [catalog/06-apps-and-installation.md](catalog/06-apps-and-installation.md).

**Top 19 in this domain**:

| Project | Stars | What it does |
|---|--:|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,403 | Opens Herdr TUI and herdr-core terminal sessions in a native desktop client. |
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,347 | Packages the Herdr app, herdr-core, and Herdr TUI as daily-updated Nix flake derivations alongside other AI coding agent tools. Supports running or installing each binary on macOS and Linux via Nix. |
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,729 | Shows terminal agents in a phone web app and lets users answer them remotely. |
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 957 | Supervises Herdr agents from an iOS console with SSH terminals, QR pairing, and push notifications. |
| [**missuo/herdrm**](https://github.com/missuo/herdrm) | 797 | Adds a native macOS console for Herdr to drive coding agents and monitor live terminals across devices. |
| [**nwverse/persona**](https://github.com/nwverse/persona) | 468 | Monitors and drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI sessions across Herdr TUI and Herdr app hosts from iPhone, iPad, Android, Mac, Apple Watch, Vision Pro, and web clients. Supports live progress tracking, prompt approvals, and cross-device handoffs. |
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 395 | Combines Herdr agents from multiple machines in an installable phone web app. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 160 | Connects mobile devices to Herdr as an agent-native SSH client designed specifically for multiplexer workflows. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 138 | Builds malleable native desktop apps in Rust, GPUI, and Luau that you or coding agents can reshape live without restarting. Uses herdr-core as its preferred persistent terminal backend and offers one-click herdr-core installation inside the app. |
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Opens local and SSH-hosted Herdr TUI, tmux, and Zellij sessions in a native macOS terminal with worktree creation. |
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Connects local and SSH Herdr TUI hosts to a web control plane for viewing agents, terminals, files, and changes on desktop or mobile. |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 75 | Streams Herdr TUI or herdr-core sessions to a self-hosted browser and mobile PWA, with a TUI plugin for opening and sharing panes. |
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 74 | Shows agent conversations in a native macOS app or Herdr app layout and lets users answer prompts. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 64 | Connects desktop, browser and phone clients to herdr-core terminals across an encrypted machine mesh. |
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Runs herdr servers in the Omarchy bar, with every agent inside them, and a click that lands you on the one you picked. |
| [**JoseValencia125/agents-pixel-dungeon**](https://github.com/JoseValencia125/agents-pixel-dungeon) | 51 | Displays Herdr agents as interactive pixel-art dungeon characters on desktop and lets users answer prompts. |
| [**alecuba16/herdr-webui**](https://github.com/alecuba16/herdr-webui) | 44 | Browses Herdr-compatible workspaces, terminals, worktrees, and Git operations in a web UI. |
| [**mifunedev/agro**](https://github.com/mifunedev/agro) | 43 | Runs Herdr inside a Docker workspace for coding agents on a laptop or remote VM, installed with `agro tool install herdr`. Parallel agents use separate git worktrees, work continues after the terminal disconnects, and you choose the harness: Claude Code, Codex, Pi, OpenCode, or T3 Code. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Dispatches coding agents from a native macOS and Linux Kanban board and runs them in persistent herdr-core terminals. Supports per-card Git worktrees, YAML workflows, and inline diff review. |

### Native macOS terminal clients

*9 projects. Native macOS apps that open Herdr and herdr-core terminal sessions with attention tracking and host switching.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**missuo/herdrm**](https://github.com/missuo/herdrm) | 797 | Adds a native macOS console for Herdr to drive coding agents and monitor live terminals across devices. |
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Opens local and SSH-hosted Herdr TUI, tmux, and Zellij sessions in a native macOS terminal with worktree creation. |
| [**buldezir/Herdglass**](https://github.com/buldezir/Herdglass) | 22 | Connects to remote Herdr servers from a native macOS interface with a GPU-accelerated terminal and session status drawer. |
| [**ventz/moo-mac-terminal**](https://github.com/ventz/moo-mac-terminal) | 16 | Tracks Herdr agents in a native macOS terminal and shows notifications when they need attention. |
| [**rarce/wooloo**](https://github.com/rarce/wooloo) | 14 | Connects a native macOS client to Herdr sessions with terminals, file browsing, editing, and Git tools. |

**[All 9 projects →](catalog/06-apps-and-installation.md#native-macos-terminal-clients)**

### Desktop agent-team and chat apps

*6 projects. Desktop clients that show Herdr agent conversations, queues and team task boards.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 74 | Shows agent conversations in a native macOS app or Herdr app layout and lets users answer prompts. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Dispatches coding agents from a native macOS and Linux Kanban board and runs them in persistent herdr-core terminals. Supports per-card Git worktrees, YAML workflows, and inline diff review. |
| [**paulmillr/dispatch**](https://github.com/paulmillr/dispatch) | 30 | Maps Herdr sessions to native macOS tabs and spaces and offers a chat view for agents. |
| [**theam/shepherdr**](https://github.com/theam/shepherdr) | 13 | Shows a prioritized queue of coding agents across Herdr machines in a native macOS client. |

**[All 6 projects →](catalog/06-apps-and-installation.md#desktop-agent-team-and-chat-apps)**

### Windows, Linux and cross-platform desktop clients

*16 projects. Native Windows, Linux and cross-platform desktop workbenches for Herdr TUI and herdr-core.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,403 | Opens Herdr TUI and herdr-core terminal sessions in a native desktop client. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 138 | Builds malleable native desktop apps in Rust, GPUI, and Luau that you or coding agents can reshape live without restarting. Uses herdr-core as its preferred persistent terminal backend and offers one-click herdr-core installation inside the app. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 64 | Connects desktop, browser and phone clients to herdr-core terminals across an encrypted machine mesh. |
| [**getshepherd/shepherd**](https://github.com/getshepherd/shepherd) | 16 | Runs a native macOS and Linux interface for Herdr TUI workspaces and agent status, with experimental herdr-core support. |
| [**lukeed/rodeo**](https://github.com/lukeed/rodeo) | 14 | Provides a Rust terminal UI client for herdr-core on Linux and macOS using Herdr TUI keybindings and styling. Shares spaces, tabs, and split panes live with the Herdr app while supporting remote machines, worktrees, popups, copy mode, and Kitty graphics. |
| [**NakiriYuuzu/Yuzora**](https://github.com/NakiriYuuzu/Yuzora) | 8 | Runs persistent Herdr TUI sessions alongside an editor, Git tools and remote connections in a macOS or Windows desktop workspace. |

**[All 16 projects →](catalog/06-apps-and-installation.md#windows-linux-and-cross-platform-desktop-clients)**

### iPhone and iPad clients

*13 projects. Native iOS and iPadOS apps that connect to Herdr agents over SSH, Mosh or USB.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 957 | Supervises Herdr agents from an iOS console with SSH terminals, QR pairing, and push notifications. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 160 | Connects mobile devices to Herdr as an agent-native SSH client designed specifically for multiplexer workflows. |
| [**AkinoKaede/Termind**](https://github.com/AkinoKaede/Termind) | 19 | Reconnects to Herdr sessions from a remote workspace app for Mac, iPhone, and iPad. |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Connects an iPhone or iPad to herdr-core over SSH to inspect agent status, answer prompts and use terminals. |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 9 | Connects an iPhone or iPad to Herdr TUI or herdr-core over SSH to browse agents and send terminal input. |

**[All 13 projects →](catalog/06-apps-and-installation.md#iphone-and-ipad-clients)**

### Android clients

*10 projects. Native Android apps that monitor Herdr workspaces and answer agent prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**tuan3w/herdr-mobile**](https://github.com/tuan3w/herdr-mobile) | 41 | Monitors and answers Herdr agents across machines from an Android client connected over SSH. |
| [**Ozymandes/TENDRIL**](https://github.com/Ozymandes/TENDRIL) | 37 | Controls persistent Herdr sessions from an Android device with Tailscale, Mosh, and agent notifications. |
| [**nimrc/bellterm**](https://github.com/nimrc/bellterm) | 9 | Connects Android devices over SSH to Herdr daemons using libghostty-vt, supporting jump hosts, SSH config import, and Keystore-encrypted keys and passwords. Displays workspaces, tabs, split panes, and agent states while forwarding needs-input and done alerts as Android notifications. |
| [**finik/shepherd**](https://github.com/finik/shepherd) | 6 | Connects an Android phone to Herdr TUI or herdr-core over SSH to read agent conversations and answer prompts. |
| [**tajchert/flocket**](https://github.com/tajchert/flocket) | 3 | Lets an Android app check, answer and steer the coding agents running in Herdr on your machines through herdr-core. Supports several hosts and federated machines; iOS is planned. |

**[All 10 projects →](catalog/06-apps-and-installation.md#android-clients)**

### Cross-platform mobile clients and relays

*5 projects. Mobile clients and host relays supporting both iOS and Android alongside desktop or web views.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**nwverse/persona**](https://github.com/nwverse/persona) | 468 | Monitors and drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI sessions across Herdr TUI and Herdr app hosts from iPhone, iPad, Android, Mac, Apple Watch, Vision Pro, and web clients. Supports live progress tracking, prompt approvals, and cross-device handoffs. |
| [**weekitmo/herdr-pocket**](https://github.com/weekitmo/herdr-pocket) | 25 | Monitors Herdr agents and opens their terminals from a Flutter client over SSH on mobile and desktop. |
| [**osuki-dev/muqun-app**](https://github.com/osuki-dev/muqun-app) | 12 | Connects iPhone, iPad, and Android users to Herdr TUI terminals through Muqun Gateway. |

**[All 5 projects →](catalog/06-apps-and-installation.md#cross-platform-mobile-clients-and-relays)**

### macOS menu bar agent trackers

*6 projects. Lightweight macOS menu bar apps that surface Herdr agent states and jump to blocked panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Monitors Herdr TUI and herdr-core agents from the macOS menu bar and opens their sessions. |
| [**pierre-charles/herdr-menu**](https://github.com/pierre-charles/herdr-menu) | 5 | Adds a macOS menu bar for viewing Herdr TUI agents and running pane, tab, and workspace actions. |
| [**muleyuck/turnray**](https://github.com/muleyuck/turnray) | 1 | Shows the status of agents running under Herdr in the macOS menu bar, plus Claude Code and Codex sessions through a plugin. Tells you which are waiting for you. |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Adds a macOS menu bar app that shows which Herdr agents are blocked, working, or finished, and opens an agent in Herdr with a click. |

**[All 6 projects →](catalog/06-apps-and-installation.md#macos-menu-bar-agent-trackers)**

### macOS notch panels and floating widgets

*5 projects. MacBook notch and floating desktop overlays for watching and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked Claude Code, OpenCode, Codex CLI, Pi, and Convoy sessions in a native macOS notch drop or pill. Focuses the exact Herdr pane via Herdr's CLI with one click alongside Ghostty, iTerm2, tmux, and Orca. |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Shows agent activity and lets users answer prompts from a macOS notch or menu-bar panel. |
| [**AsgardMuninn/asgardmuninn.ainoch**](https://github.com/AsgardMuninn/asgardmuninn.ainoch) | 0 | Shows blocked Herdr agent questions in a macOS notch panel and sends selected answers back to the pane. |

**[All 5 projects →](catalog/06-apps-and-installation.md#macos-notch-panels-and-floating-widgets)**

### Linux bar, tray and desktop widgets

*6 projects. Status-bar, system-tray and desktop widgets for Omarchy, KDE Plasma and DankMaterialShell.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Runs herdr servers in the Omarchy bar, with every agent inside them, and a click that lands you on the one you picked. |
| [**gigq/OmarchyRemote**](https://github.com/gigq/OmarchyRemote) | 11 | Accesses Herdr agents and an Omarchy desktop from mobile devices, desktop apps, or a browser over a private network. |
| [**fatihaydost/herdrboard**](https://github.com/fatihaydost/herdrboard) | 2 | Puts Herdr in the KDE Plasma 6 system tray with every server and agent, a badge when one needs you, and one-click open, focus or kill. |
| [**jeremylongshore/omarchy-crew-chief-entry**](https://github.com/jeremylongshore/omarchy-crew-chief-entry) | 0 | Shows Herdr TUI agent states in the Omarchy bar and highlights sessions waiting for attention. |

**[All 6 projects →](catalog/06-apps-and-installation.md#linux-bar-tray-and-desktop-widgets)**

### Web workbenches and agent boards

*9 projects. Self-hosted browser workbenches and status boards for managing Herdr sessions across hosts.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Connects local and SSH Herdr TUI hosts to a web control plane for viewing agents, terminals, files, and changes on desktop or mobile. |
| [**alecuba16/herdr-webui**](https://github.com/alecuba16/herdr-webui) | 44 | Browses Herdr-compatible workspaces, terminals, worktrees, and Git operations in a web UI. |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 41 | Shows agents across Herdr TUI sessions on a local browser board and jumps to panes needing attention. |
| [**riba2534/herdrx**](https://github.com/riba2534/herdrx) | 40 | Opens a self-hosted Herdr web workbench for desktop and mobile with multi-host terminals. |
| [**erwins-enkel/shepherd**](https://github.com/erwins-enkel/shepherd) | 25 | Hosts a browser control panel for parallel Claude Code and Codex sessions in isolated worktree panes. |

**[All 9 projects →](catalog/06-apps-and-installation.md#web-workbenches-and-agent-boards)**

### Phone web dashboards and chat apps

*15 projects. Mobile-first web dashboards and chat PWAs for watching Herdr agents and answering prompts.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,729 | Shows terminal agents in a phone web app and lets users answer them remotely. |
| [**luiscleto/shepherdr**](https://github.com/luiscleto/shepherdr) | 26 | Adds a phone-friendly web interface for Herdr: monitor agents, receive notifications, open real terminals, and send files. |
| [**transparent-pegasus/herdr-remote**](https://github.com/transparent-pegasus/herdr-remote) | 9 | Lets users inspect Herdr TUI panes and send prompts from a phone browser through a self-hosted server. |
| [**lntvan166/paddock**](https://github.com/lntvan166/paddock) | 8 | Groups Herdr agents by state in a phone-sized dashboard and lets users answer prompts. |
| [**arcnessai/arcdr**](https://github.com/arcnessai/arcdr) | 5 | Shows Herdr agents on a phone or browser over Tailscale and lets users answer prompts. |
| [**AnnasCookies/bordr**](https://github.com/AnnasCookies/bordr) | 5 | Opens a mobile web workspace over Tailscale for reading and controlling Herdr agents and panes. |

**[All 15 projects →](catalog/06-apps-and-installation.md#phone-web-dashboards-and-chat-apps)**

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

### Hardware key grids, pads and controllers

*6 projects. Macro keypads, mouse wheels, MIDI pads and game controllers mapped to Herdr actions.*

| Project | Stars | What it does |
|---|--:|---|
| [**niklasberglund/herdr-logi-plugin**](https://github.com/niklasberglund/herdr-logi-plugin) | 6 | Shows Herdr TUI workspace and agent status on a Logitech MX Keypad and focuses a selected pane on keypress. |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Remaps Logitech MX Master 4 and other mouse buttons on macOS and opens a radial Herdr agent wheel around the pointer with haptic alerts. Jumps to agents and answers questions or permission prompts directly from the wheel. |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 5 | Drives the Herdr app with a DualShock 4 controller and on-device Whisper speech-to-text, pairing a macOS menu-bar HUD with an arcade sidebar panel and layout. Maps D-pad, triggers, rumble, and lightbar feedback to pane navigation, approvals, and agent status. |
| [**pnomolos/herdr-kontrol**](https://github.com/pnomolos/herdr-kontrol) | 1 | Shows Herdr TUI agent status and focuses panes using a Maschine MK3 or Plus controller on macOS. |

**[All 6 projects →](catalog/06-apps-and-installation.md#hardware-key-grids-pads-and-controllers)**

### Wearable, desk and secondary displays

*6 projects. Smartwatches, smart glasses, desk microcontrollers and secondary touchscreens for Herdr alerts.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**spencerbull/xeneon-edge-agents**](https://github.com/spencerbull/xeneon-edge-agents) | 15 | An Omarchy and Herdr agent command center designed for the Corsair XENEON EDGE display, with conservative handling when state cannot be confirmed. |
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | An ESP32-S3 desk display that shows Herdr session states and sounds a bell when an agent is waiting for a decision or approval. |
| [**hrdle/hrdle**](https://github.com/hrdle/hrdle) | 5 | Controls Herdr TUI coding agents through a phone browser or Even Realities G2 glasses. |
| [**dkarter/foreman**](https://github.com/dkarter/foreman) | 2 | Shows live Herdr TUI agents on a Raspberry Pi touchscreen and focuses their panes by tap. |

**[All 6 projects →](catalog/06-apps-and-installation.md#wearable-desk-and-secondary-displays)**

### Desktop pets and game-world agent viewers

*7 projects. Animated desktop pets, pixel-art offices and game worlds driven by live Herdr agent states.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**JoseValencia125/agents-pixel-dungeon**](https://github.com/JoseValencia125/agents-pixel-dungeon) | 51 | Displays Herdr agents as interactive pixel-art dungeon characters on desktop and lets users answer prompts. |
| [**BlackAngel242/MyTeam**](https://github.com/BlackAngel242/MyTeam) | 29 | Shows Herdr agents in a local pixel-art office where users can send instructions and read replies. |
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Shows live Herdr agents as animated characters in a desktop village. |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Shows macOS desktop pets for Herdr TUI agents that move to your pointer when an agent is blocked. |

**[All 7 projects →](catalog/06-apps-and-installation.md#desktop-pets-and-game-world-agent-viewers)**

### Local sandboxes and microVMs for agents

*5 projects. Local containers, Windows Sandboxes and microVMs that isolate Herdr agent workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**gnepud/herdr-sbx-box**](https://github.com/gnepud/herdr-sbx-box) | 4 | Provides a modular Docker Sandbox (sbx) multi-agent workspace managed by Herdr. |
| [**errantpacket/RhubarbTart · tools/rhubarb/herdr.py**](https://github.com/errantpacket/RhubarbTart/blob/main/tools/rhubarb/herdr.py) | 3 | Starts scoped security-research agents in Herdr TUI against assigned Tart VM clones with command approval controls. |
| [**hdosys/herdr-sandbox**](https://github.com/hdosys/herdr-sandbox) | 3 | Runs coding agents in disposable Windows Sandbox workstations isolated from the host. |

**[All 5 projects →](catalog/06-apps-and-installation.md#local-sandboxes-and-microvms-for-agents)**

### Cloud sandboxes, containers and remote servers

*10 projects. Cloud sandboxes, container images and server provisioners for always-on remote Herdr agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**mifunedev/agro**](https://github.com/mifunedev/agro) | 43 | Runs Herdr inside a Docker workspace for coding agents on a laptop or remote VM, installed with `agro tool install herdr`. Parallel agents use separate git worktrees, work continues after the terminal disconnects, and you choose the harness: Claude Code, Codex, Pi, OpenCode, or T3 Code. |
| [**Amore-Labs-Inc/femme**](https://github.com/Amore-Labs-Inc/femme) | 3 | Sets up a server that keeps Claude Code, Codex and Pi running under Herdr after you close the laptop. Includes a Herdr plugin that forks a local agent and its folder onto the server. |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Runs Claude Code or Codex from a Herdr worktree on a Prized sandbox or box, and pauses the sandbox when the pane closes. Needs the prized CLI and a Prized login. |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provides a TypeScript SDK and CLI for cloud sandbox providers with a --with herdr add-on that registers sandboxes as remote Herdr machines over Tailscale SSH. Emits OSC 7501 status inside herdr-core terminals and cleans up registered machines on teardown. |
| [**aronjanosch/roost**](https://github.com/aronjanosch/roost) | 2 | Runs a Docker container that hosts Herdr and your coding agents on an always-on machine you reach over SSH. Ships a setup skill that walks an agent through git identity and tool login. |

**[All 10 projects →](catalog/06-apps-and-installation.md#cloud-sandboxes-containers-and-remote-servers)**

### Keep-awake and sleep control helpers

*8 projects. Sleep-prevention toggles and watchers that keep your machine awake while Herdr agents work.*

| Project | Stars | What it does |
|---|--:|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 2 | Keeps macOS awake via caffeinate while Herdr TUI or Herdr app agents are working, on a schedule, or always on. Provides a mode-picker panel, Herdr actions, an optional tab-bar badge, and a CLI. |
| [**simfor99/herdr-night-watch**](https://github.com/simfor99/herdr-night-watch) | 1 | Monitors Herdr agents from a Windows tray app and can sleep or shut down the machine after work finishes. |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Adds a toggle button to the Herdr app tab bar that prevents display and idle sleep using caffeinate on macOS and gnome-session-inhibit or systemd-inhibit on Linux. Releases its own sleep lock automatically when Herdr quits or when clicked again. |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Keeps a Mac awake from a Herdr app toolbar chip and menu with On, Agent, and Timer modes, optional display-on support, and power-adapter triggers. Includes a guarded closed-lid mode with battery, thermal, and root fail-safe cutoffs, plus English and Korean localization. |

**[All 8 projects →](catalog/06-apps-and-installation.md#keep-awake-and-sleep-control-helpers)**

### Prompt helpers, auto-approvers and credential dialogs

*5 projects. Helpers that manage agent prompts, auto-approve permissions, sync instruction files and store secrets.*

| Project | Stars | What it does |
|---|--:|---|
| [**EMRahman/herdr-prompts**](https://github.com/EMRahman/herdr-prompts) | 1 | Saves recurring prompts in a Herdr app sidebar mod and pastes them into the active pane on click for review. Supports drag-and-drop reordering, full-text hover tooltips, and direct submission through hc send. |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 1 | Keeps Claude Code, Codex, Antigravity/Gemini, and Grok aligned on one shared herdr.md instruction file and activity log. Includes a Herdr app editor panel with file-locked saving and automatic sync to each CLI's global config. |
| [**moonquddus/cruise-ctrl**](https://github.com/moonquddus/cruise-ctrl) | 0 | Answers Claude Code permission prompts with Yes so long tasks keep going, as a wrapper script plus a Herdr plugin and app mod. Passes your keyboard through so you can still intervene. |

**[All 5 projects →](catalog/06-apps-and-installation.md#prompt-helpers-auto-approvers-and-credential-dialogs)**

### Pane utilities, simulators and service monitors

*5 projects. Standalone tools for launching editors, simulators, cluster job tables and service dashboards in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays internet radio in a terminal and visualizes Herdr TUI agents in an interactive Agent Planets view. |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm and PBS clusters over SSH and shows a live job table in a pane, plus a per-machine scheduler token in the Herdr sidebar. |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds the iOS Simulator in a Herdr pane beside your coding agent. Gives the agent commands to launch apps and read logs, crashes and events. |

**[All 5 projects →](catalog/06-apps-and-installation.md#pane-utilities-simulators-and-service-monitors)**

### Package managers, environment setups and plugin directories

*9 projects. Nix flakes, Homebrew taps, environment installers, plugin directories and session reloaders for Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,347 | Packages the Herdr app, herdr-core, and Herdr TUI as daily-updated Nix flake derivations alongside other AI coding agent tools. Supports running or installing each binary on macOS and Linux via Nix. |
| [**Yassimba/loom**](https://github.com/Yassimba/loom) | 13 | A curated collection of agent skills, Pi packages, and Herdr plugins with a single command-line setup tool. |
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | A directory of Herdr plugins organized by the task a user wants to accomplish. |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Installs Nix packages for the Herdr app, herdr-core, and Herdr TUI, with Home Manager and NixOS modules for the TUI. |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Configures an integrated Herdr, ghq, and Claude Code workspace environment mapping one branch to each agent worktree. |

**[All 9 projects →](catalog/06-apps-and-installation.md#package-managers-environment-setups-and-plugin-directories)**

---

## Resources

- **[Herdr Guide](https://herdr.dev/guide/)**: Prompts and first steps for shaping the Herdr app by asking your agent.
- **[Herdr app agent guide](https://github.com/herdrdev/herdr-app/blob/master/defaults/AGENTS.md)**: The `~/.config/herdr-app/AGENTS.md` file that tells an agent every command, file, and setting it can change.
- **[Gallery](https://herdr.dev/gallery/)**: Community layouts and mods for the Herdr app, each installable with one line pasted to your agent.
- **[herdr-core](https://herdr.dev/core/)**: The terminal runtime under the app; agents read its manual with `hc --skill` and its API with `hc schema`.
- **[Herdr TUI documentation](https://herdr.dev/tui/docs/)**: The manual for the original terminal app, covering installation, workspaces, keybindings, and configuration.
- **[Herdr TUI Socket API](https://herdr.dev/tui/docs/socket-api/)**: Protocol documentation for controlling Herdr TUI over its local Unix socket.
- **[Herdr TUI plugin marketplace](https://herdr.dev/tui/plugins/)**: The official directory of Herdr TUI plugins, built from GitHub repositories tagged `herdr-plugin`.
- **[Herdr TUI agent skill](https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md)**: Instructions that teach an agent how to drive Herdr TUI.

- **[Field guides](docs/)**: Fact-checked guides in this repo for building on Herdr: [Herdr app](docs/herdr-app.md), [herdr-core](docs/herdr-core.md), and Herdr TUI [socket API](docs/socket-api.md), [configuration](docs/configuration.md), [integrations](docs/integrations.md), and [agent workflows](docs/agent-workflows.md).

## Reference

- **Agent guides:** Point an agent at `~/.config/herdr-app/AGENTS.md` (Herdr app), `hc --skill` (herdr-core), or `SKILL.md` (Herdr TUI) before asking it to change anything.
- **Agent status:** herdr-core reads working, done, and blocked states from programs that emit OSC 7501, the Program Status Protocol: `printf '\e]7501;state=blocked:app=my-agent\e\\'`.
- **Socket client:** Herdr TUI listens on `$XDG_CONFIG_HOME/herdr/herdr.sock` (default `~/.config/herdr/herdr.sock`) for newline-delimited JSON commands that manage tabs, panes, and agents.
- **Git worktrees:** Pair Herdr tabs with isolated git worktrees (`git worktree add`) to run concurrent agents safely.

<!-- herdr-v1:start -->

---

## Herdr v1 (TUI) plugins

*2760 projects in 325 subcategories for Herdr TUI (`herdr` 0.9.x). They do not work with herdr-core (`hc`) or the Herdr app, and the list is frozen.*

<details>
<summary>Show the Herdr v1 (TUI) catalog</summary>

**[1. Run and orchestrate agents (490)](catalog/v1/01-run-and-orchestrate.md)**

- [Skills that teach agents to operate Herdr (6)](catalog/v1/01-run-and-orchestrate.md#skills-that-teach-agents-to-operate-herdr)
- [Orchestration skills for lead agents (21)](catalog/v1/01-run-and-orchestrate.md#orchestration-skills-for-lead-agents)
- [Lead-agent coordinators with worker tabs (22)](catalog/v1/01-run-and-orchestrate.md#lead-agent-coordinators-with-worker-tabs)
- [Fleet control planes and CLI harnesses (32)](catalog/v1/01-run-and-orchestrate.md#fleet-control-planes-and-cli-harnesses)
- [Role-based agent teams with planners and reviewers (20)](catalog/v1/01-run-and-orchestrate.md#role-based-agent-teams-with-planners-and-reviewers)
- [Agent team definitions and role profiles (7)](catalog/v1/01-run-and-orchestrate.md#agent-team-definitions-and-role-profiles)
- [Swarm orchestrators for parallel agent waves (6)](catalog/v1/01-run-and-orchestrate.md#swarm-orchestrators-for-parallel-agent-waves)
- [Live panes for native Claude Code, Codex and OpenCode subagents (8)](catalog/v1/01-run-and-orchestrate.md#live-panes-for-native-claude-code-codex-and-opencode-subagents)
- [Task delegation to other coding agents (20)](catalog/v1/01-run-and-orchestrate.md#task-delegation-to-other-coding-agents)
- [Task routers that pick the agent and model (7)](catalog/v1/01-run-and-orchestrate.md#task-routers-that-pick-the-agent-and-model)
- [Popup pickers that launch a coding agent in a new tab (15)](catalog/v1/01-run-and-orchestrate.md#popup-pickers-that-launch-a-coding-agent-in-a-new-tab)
- [Scripts that spawn grids of agents in worktrees (7)](catalog/v1/01-run-and-orchestrate.md#scripts-that-spawn-grids-of-agents-in-worktrees)
- [Sending agent tasks to other machines and clusters (3)](catalog/v1/01-run-and-orchestrate.md#sending-agent-tasks-to-other-machines-and-clusters)
- [Handoffs of work and context between agent panes (5)](catalog/v1/01-run-and-orchestrate.md#handoffs-of-work-and-context-between-agent-panes)
- [Terminal dashboards and mission-control tabs for agent fleets (20)](catalog/v1/01-run-and-orchestrate.md#terminal-dashboards-and-mission-control-tabs-for-agent-fleets)
- [Side panels with worktree, PR and diff cards per agent (5)](catalog/v1/01-run-and-orchestrate.md#side-panels-with-worktree-pr-and-diff-cards-per-agent)
- [Durable mailboxes and message queues for agents (12)](catalog/v1/01-run-and-orchestrate.md#durable-mailboxes-and-message-queues-for-agents)
- [Peer messaging, mentions and relays between agent panes (11)](catalog/v1/01-run-and-orchestrate.md#peer-messaging-mentions-and-relays-between-agent-panes)
- [Shared chat rooms and group channels for agent teams (8)](catalog/v1/01-run-and-orchestrate.md#shared-chat-rooms-and-group-channels-for-agent-teams)
- [Agent networks and meshes across machines and people (6)](catalog/v1/01-run-and-orchestrate.md#agent-networks-and-meshes-across-machines-and-people)
- [Human-decision queues for blocked agents (5)](catalog/v1/01-run-and-orchestrate.md#human-decision-queues-for-blocked-agents)
- [Second-opinion reviewers in a split pane (9)](catalog/v1/01-run-and-orchestrate.md#second-opinion-reviewers-in-a-split-pane)
- [Writer and reviewer agent pairs (6)](catalog/v1/01-run-and-orchestrate.md#writer-and-reviewer-agent-pairs)
- [Consensus and judge panels of several agents (4)](catalog/v1/01-run-and-orchestrate.md#consensus-and-judge-panels-of-several-agents)
- [Pull-request review dispatchers (4)](catalog/v1/01-run-and-orchestrate.md#pull-request-review-dispatchers)
- [Agent races and side-by-side comparisons (5)](catalog/v1/01-run-and-orchestrate.md#agent-races-and-side-by-side-comparisons)
- [Workflow engines and scripted agent pipelines (12)](catalog/v1/01-run-and-orchestrate.md#workflow-engines-and-scripted-agent-pipelines)
- [Spec-driven and SDLC process frameworks (6)](catalog/v1/01-run-and-orchestrate.md#spec-driven-and-sdlc-process-frameworks)
- [Autonomous coding loops that end in pull requests (8)](catalog/v1/01-run-and-orchestrate.md#autonomous-coding-loops-that-end-in-pull-requests)
- [Tracker-driven agent factories (11)](catalog/v1/01-run-and-orchestrate.md#tracker-driven-agent-factories)
- [Herdr TUI plugins that turn Linear issues into agent runs (6)](catalog/v1/01-run-and-orchestrate.md#herdr-tui-plugins-that-turn-linear-issues-into-agent-runs)
- [Herdr TUI Jira boards and ticket launchers (9)](catalog/v1/01-run-and-orchestrate.md#herdr-tui-jira-boards-and-ticket-launchers)
- [Herdr TUI GitHub issue and pull-request browsers that start agents (5)](catalog/v1/01-run-and-orchestrate.md#herdr-tui-github-issue-and-pull-request-browsers-that-start-agents)
- [GitLab, ClickUp, Shortcut, Notion and other tracker clients (10)](catalog/v1/01-run-and-orchestrate.md#gitlab-clickup-shortcut-notion-and-other-tracker-clients)
- [Kanban boards that dispatch agents (9)](catalog/v1/01-run-and-orchestrate.md#kanban-boards-that-dispatch-agents)
- [Shared task boards for people and agents (9)](catalog/v1/01-run-and-orchestrate.md#shared-task-boards-for-people-and-agents)
- [Task claims and ledgers that agents share (8)](catalog/v1/01-run-and-orchestrate.md#task-claims-and-ledgers-that-agents-share)
- [Beads task tracker integrations (4)](catalog/v1/01-run-and-orchestrate.md#beads-task-tracker-integrations)
- [Scheduled agent routines and cron jobs (10)](catalog/v1/01-run-and-orchestrate.md#scheduled-agent-routines-and-cron-jobs)
- [Prompt queues and delayed prompt delivery (9)](catalog/v1/01-run-and-orchestrate.md#prompt-queues-and-delayed-prompt-delivery)
- [Event triggers and agent wake-ups (5)](catalog/v1/01-run-and-orchestrate.md#event-triggers-and-agent-wake-ups)
- [Queued task runners with review gates (5)](catalog/v1/01-run-and-orchestrate.md#queued-task-runners-with-review-gates)
- [Usage-limit auto-resume and retry (9)](catalog/v1/01-run-and-orchestrate.md#usage-limit-auto-resume-and-retry)
- [Claude Code and Codex login switchers and auth monitors (9)](catalog/v1/01-run-and-orchestrate.md#claude-code-and-codex-login-switchers-and-auth-monitors)
- [Context compaction and agent memory (4)](catalog/v1/01-run-and-orchestrate.md#context-compaction-and-agent-memory)
- [Pi subagent tools that return results to the parent session (20)](catalog/v1/01-run-and-orchestrate.md#pi-subagent-tools-that-return-results-to-the-parent-session)
- [Pi foremen and crews that coordinate and supervise several workers (18)](catalog/v1/01-run-and-orchestrate.md#pi-foremen-and-crews-that-coordinate-and-supervise-several-workers)
- [Pi planner, coder and reviewer teams (11)](catalog/v1/01-run-and-orchestrate.md#pi-planner-coder-and-reviewer-teams)
- [Pi extensions that control Herdr (6)](catalog/v1/01-run-and-orchestrate.md#pi-extensions-that-control-herdr)
- [Pi sidebars, trees and subagent viewers (4)](catalog/v1/01-run-and-orchestrate.md#pi-sidebars-trees-and-subagent-viewers)
- [Oh My Pi orchestration and viewers (9)](catalog/v1/01-run-and-orchestrate.md#oh-my-pi-orchestration-and-viewers)

**[3. Connect through MCP and the socket API (274)](catalog/v1/03-mcp-and-socket-api.md)**

- [MCP servers for controlling Herdr panes and agents (8)](catalog/v1/03-mcp-and-socket-api.md#mcp-servers-for-controlling-herdr-panes-and-agents)
- [MCP bridges for ChatGPT, Claude Desktop and web assistants (1)](catalog/v1/03-mcp-and-socket-api.md#mcp-bridges-for-chatgpt-claude-desktop-and-web-assistants)
- [MCP and ACP adapters for specific agent hosts (3)](catalog/v1/03-mcp-and-socket-api.md#mcp-and-acp-adapters-for-specific-agent-hosts)
- [Socket API client libraries by language (12)](catalog/v1/03-mcp-and-socket-api.md#socket-api-client-libraries-by-language)
- [Socket API automation toolkits and drivers (6)](catalog/v1/03-mcp-and-socket-api.md#socket-api-automation-toolkits-and-drivers)
- [HTTP and WebSocket bridges that expose Herdr (5)](catalog/v1/03-mcp-and-socket-api.md#http-and-websocket-bridges-that-expose-herdr)
- [Bridges to third-party agent platforms (5)](catalog/v1/03-mcp-and-socket-api.md#bridges-to-third-party-agent-platforms)
- [Agent-state correctors and background-work markers (7)](catalog/v1/03-mcp-and-socket-api.md#agent-state-correctors-and-background-work-markers)
- [OpenCode status reporters and bridges (5)](catalog/v1/03-mcp-and-socket-api.md#opencode-status-reporters-and-bridges)
- [DeepSeek Harness and Reasonix integrations (12)](catalog/v1/03-mcp-and-socket-api.md#deepseek-harness-and-reasonix-integrations)
- [Pi and Oh My Pi status reporters (7)](catalog/v1/03-mcp-and-socket-api.md#pi-and-oh-my-pi-status-reporters)
- [Hermes Agent status reporters and Claude Code bridges (3)](catalog/v1/03-mcp-and-socket-api.md#hermes-agent-status-reporters-and-claude-code-bridges)
- [Hermes Agent workflows, kanban and bot networks (9)](catalog/v1/03-mcp-and-socket-api.md#hermes-agent-workflows-kanban-and-bot-networks)
- [Command Code, Cline and Freebuff status reporters (4)](catalog/v1/03-mcp-and-socket-api.md#command-code-cline-and-freebuff-status-reporters)
- [TraeX, MiMo Code, CodeBuddy, ZCode and MiniMax status reporters (8)](catalog/v1/03-mcp-and-socket-api.md#traex-mimo-code-codebuddy-zcode-and-minimax-status-reporters)
- [Mistral Vibe and Goose status reporters (5)](catalog/v1/03-mcp-and-socket-api.md#mistral-vibe-and-goose-status-reporters)
- [Status reporters for Amp, Auggie, Junie, Kiro, Rovo Dev and Cortex Code (5)](catalog/v1/03-mcp-and-socket-api.md#status-reporters-for-amp-auggie-junie-kiro-rovo-dev-and-cortex-code)
- [Jcode status reporters (4)](catalog/v1/03-mcp-and-socket-api.md#jcode-status-reporters)
- [Status reporters for smaller and open-source agent CLIs (10)](catalog/v1/03-mcp-and-socket-api.md#status-reporters-for-smaller-and-open-source-agent-clis)
- [Telegram bots for agent alerts (5)](catalog/v1/03-mcp-and-socket-api.md#telegram-bots-for-agent-alerts)
- [Telegram bots for remote commands and approvals (5)](catalog/v1/03-mcp-and-socket-api.md#telegram-bots-for-remote-commands-and-approvals)
- [Telegram bridges that map agents to forum topics (6)](catalog/v1/03-mcp-and-socket-api.md#telegram-bridges-that-map-agents-to-forum-topics)
- [Slack notifications and bots (6)](catalog/v1/03-mcp-and-socket-api.md#slack-notifications-and-bots)
- [Discord and workplace-messenger bridges (7)](catalog/v1/03-mcp-and-socket-api.md#discord-and-workplace-messenger-bridges)
- [Two-way chat bridges for several services (7)](catalog/v1/03-mcp-and-socket-api.md#two-way-chat-bridges-for-several-services)
- [Alert routers that fan out to chat, push and webhooks (4)](catalog/v1/03-mcp-and-socket-api.md#alert-routers-that-fan-out-to-chat-push-and-webhooks)
- [macOS notification banners (9)](catalog/v1/03-mcp-and-socket-api.md#macos-notification-banners)
- [Windows and WSL toast notifications (3)](catalog/v1/03-mcp-and-socket-api.md#windows-and-wsl-toast-notifications)
- [Cross-platform and remote-host desktop notifiers (4)](catalog/v1/03-mcp-and-socket-api.md#cross-platform-and-remote-host-desktop-notifiers)
- [Persistent popups, inboxes and screen cues for waiting agents (5)](catalog/v1/03-mcp-and-socket-api.md#persistent-popups-inboxes-and-screen-cues-for-waiting-agents)
- [Agent-done sounds and sound packs (8)](catalog/v1/03-mcp-and-socket-api.md#agent-done-sounds-and-sound-packs)
- [Spoken summaries and text-to-speech alerts (6)](catalog/v1/03-mcp-and-socket-api.md#spoken-summaries-and-text-to-speech-alerts)
- [Phone push alerts through ntfy (6)](catalog/v1/03-mcp-and-socket-api.md#phone-push-alerts-through-ntfy)
- [Phone push through Gotify, Bark and iPhone companion apps (4)](catalog/v1/03-mcp-and-socket-api.md#phone-push-through-gotify-bark-and-iphone-companion-apps)
- [Webhook, email and hosted-push notifiers (8)](catalog/v1/03-mcp-and-socket-api.md#webhook-email-and-hosted-push-notifiers)
- [Telemetry exporters and presence feeds (7)](catalog/v1/03-mcp-and-socket-api.md#telemetry-exporters-and-presence-feeds)
- [Standalone dashboards for agent time, cost and session health (7)](catalog/v1/03-mcp-and-socket-api.md#standalone-dashboards-for-agent-time-cost-and-session-health)
- [Speech-to-text dictation into panes (8)](catalog/v1/03-mcp-and-socket-api.md#speech-to-text-dictation-into-panes)
- [Voice assistants and spoken commands at your desk (4)](catalog/v1/03-mcp-and-socket-api.md#voice-assistants-and-spoken-commands-at-your-desk)
- [Phone calls and phone-based voice control for agents (5)](catalog/v1/03-mcp-and-socket-api.md#phone-calls-and-phone-based-voice-control-for-agents)
- [Remote access over SSH, Tailscale and QUIC (6)](catalog/v1/03-mcp-and-socket-api.md#remote-access-over-ssh-tailscale-and-quic)
- [Remote port forwarding, link opening and file transfer (10)](catalog/v1/03-mcp-and-socket-api.md#remote-port-forwarding-link-opening-and-file-transfer)
- [Browser selections, notes and photos sent to agents (4)](catalog/v1/03-mcp-and-socket-api.md#browser-selections-notes-and-photos-sent-to-agents)
- [Warp terminal integrations (4)](catalog/v1/03-mcp-and-socket-api.md#warp-terminal-integrations)
- [cmux integrations (5)](catalog/v1/03-mcp-and-socket-api.md#cmux-integrations)
- [tmux plugins with Herdr agent detection (2)](catalog/v1/03-mcp-and-socket-api.md#tmux-plugins-with-herdr-agent-detection)

**[4. Editor integrations (100)](catalog/v1/04-editors.md)**

- [Vim and Neovim pane navigation and focus handling (12)](catalog/v1/04-editors.md#vim-and-neovim-pane-navigation-and-focus-handling)
- [Edge-aware navigation across tabs, workspaces and resizing (6)](catalog/v1/04-editors.md#edge-aware-navigation-across-tabs-workspaces-and-resizing)
- [Send Neovim selections, file references and prompts to agents (10)](catalog/v1/04-editors.md#send-neovim-selections-file-references-and-prompts-to-agents)
- [Prompt editors and Yazi, Helix or lazygit senders for agents (3)](catalog/v1/04-editors.md#prompt-editors-and-yazi-helix-or-lazygit-senders-for-agents)
- [Neovim dashboards and agent control panels (6)](catalog/v1/04-editors.md#neovim-dashboards-and-agent-control-panels)
- [Review agent changes and send comments from the editor (8)](catalog/v1/04-editors.md#review-agent-changes-and-send-comments-from-the-editor)
- [Open paths from pane output in a running editor (9)](catalog/v1/04-editors.md#open-paths-from-pane-output-in-a-running-editor)
- [Open a Herdr workspace in JetBrains, VS Code, Cursor and other editors (9)](catalog/v1/04-editors.md#open-a-herdr-workspace-in-jetbrains-vs-code-cursor-and-other-editors)
- [VS Code, Cursor and dev container bridges (7)](catalog/v1/04-editors.md#vs-code-cursor-and-dev-container-bridges)
- [Zed integrations and workspace sync (7)](catalog/v1/04-editors.md#zed-integrations-and-workspace-sync)
- [Obsidian vault integrations (3)](catalog/v1/04-editors.md#obsidian-vault-integrations)
- [Terminal editors hosted in Herdr panes (4)](catalog/v1/04-editors.md#terminal-editors-hosted-in-herdr-panes)
- [Emacs and Kakoune integrations (6)](catalog/v1/04-editors.md#emacs-and-kakoune-integrations)
- [REPLs and task runners from the editor (4)](catalog/v1/04-editors.md#repls-and-task-runners-from-the-editor)
- [Dotfiles, starter kits and editor-plus-Herdr environments (6)](catalog/v1/04-editors.md#dotfiles-starter-kits-and-editor-plus-herdr-environments)

**[5. Switch and restore sessions (309)](catalog/v1/05-sessions.md)**

- [Fuzzy jump pickers for workspaces, tabs and agents (15)](catalog/v1/05-sessions.md#fuzzy-jump-pickers-for-workspaces-tabs-and-agents)
- [Tree and preview navigators for workspaces and panes (9)](catalog/v1/05-sessions.md#tree-and-preview-navigators-for-workspaces-and-panes)
- [Agent pickers ranked by status and recency (16)](catalog/v1/05-sessions.md#agent-pickers-ranked-by-status-and-recency)
- [Jump to the next blocked or finished agent (13)](catalog/v1/05-sessions.md#jump-to-the-next-blocked-or-finished-agent)
- [Last-tab and last-workspace toggles (11)](catalog/v1/05-sessions.md#last-tab-and-last-workspace-toggles)
- [Focus history, back and forward jumps and recent-pane cyclers (14)](catalog/v1/05-sessions.md#focus-history-back-and-forward-jumps-and-recent-pane-cyclers)
- [Claude Code session finders and resume pickers (4)](catalog/v1/05-sessions.md#claude-code-session-finders-and-resume-pickers)
- [Multi-agent conversation search and resume pickers (11)](catalog/v1/05-sessions.md#multi-agent-conversation-search-and-resume-pickers)
- [Project folder finders that open or focus a workspace (13)](catalog/v1/05-sessions.md#project-folder-finders-that-open-or-focus-a-workspace)
- [Zoxide directory workspace pickers (6)](catalog/v1/05-sessions.md#zoxide-directory-workspace-pickers)
- [Git repository and worktree pickers (8)](catalog/v1/05-sessions.md#git-repository-and-worktree-pickers)
- [Saved project lists and bookmarked directories (3)](catalog/v1/05-sessions.md#saved-project-lists-and-bookmarked-directories)
- [Directory pickers for new workspaces and tabs (6)](catalog/v1/05-sessions.md#directory-pickers-for-new-workspaces-and-tabs)
- [Sessionizer-style project launchers with tab templates (5)](catalog/v1/05-sessions.md#sessionizer-style-project-launchers-with-tab-templates)
- [Shell and tab shortcuts that start or reuse panes (4)](catalog/v1/05-sessions.md#shell-and-tab-shortcuts-that-start-or-reuse-panes)
- [SSH host, cloud instance and remote machine pickers (13)](catalog/v1/05-sessions.md#ssh-host-cloud-instance-and-remote-machine-pickers)
- [Named Herdr session managers (5)](catalog/v1/05-sessions.md#named-herdr-session-managers)
- [Session managers shared across Herdr, tmux, sesh and Zellij (4)](catalog/v1/05-sessions.md#session-managers-shared-across-herdr-tmux-sesh-and-zellij)
- [Multi-server sidebars that mirror remote Herdr machines (9)](catalog/v1/05-sessions.md#multi-server-sidebars-that-mirror-remote-herdr-machines)
- [Workspace groups, profiles and focus filters (9)](catalog/v1/05-sessions.md#workspace-groups-profiles-and-focus-filters)
- [Workspace sorters by name, recent use or category (7)](catalog/v1/05-sessions.md#workspace-sorters-by-name-recent-use-or-category)
- [Move panes and tabs between workspaces (14)](catalog/v1/05-sessions.md#move-panes-and-tabs-between-workspaces)
- [Session labels, notes and context locators (6)](catalog/v1/05-sessions.md#session-labels-notes-and-context-locators)
- [Declarative workspace layouts in YAML, TOML and Lua (11)](catalog/v1/05-sessions.md#declarative-workspace-layouts-in-yaml-toml-and-lua)
- [tmuxinator-style project launchers (6)](catalog/v1/05-sessions.md#tmuxinator-style-project-launchers)
- [Saved layout snapshots and screen grids (4)](catalog/v1/05-sessions.md#saved-layout-snapshots-and-screen-grids)
- [Full workspace save and restore after restart (7)](catalog/v1/05-sessions.md#full-workspace-save-and-restore-after-restart)
- [Pane command relaunchers after restart (7)](catalog/v1/05-sessions.md#pane-command-relaunchers-after-restart)
- [Agent auto-resume after a server restart (12)](catalog/v1/05-sessions.md#agent-auto-resume-after-a-server-restart)
- [Idle agent parking and hibernation (13)](catalog/v1/05-sessions.md#idle-agent-parking-and-hibernation)
- [Stale and idle agent cleanup (5)](catalog/v1/05-sessions.md#stale-and-idle-agent-cleanup)
- [Workspace stash, suspend and archive (8)](catalog/v1/05-sessions.md#workspace-stash-suspend-and-archive)
- [Undo close and reopen closed panes (6)](catalog/v1/05-sessions.md#undo-close-and-reopen-closed-panes)
- [Fork Claude Code, Codex and OpenCode conversations into a new pane (10)](catalog/v1/05-sessions.md#fork-claude-code-codex-and-opencode-conversations-into-a-new-pane)
- [Pi side conversations and session forks (7)](catalog/v1/05-sessions.md#pi-side-conversations-and-session-forks)
- [Moving sessions and workspaces to another machine or app (4)](catalog/v1/05-sessions.md#moving-sessions-and-workspaces-to-another-machine-or-app)
- [Crash-proof and always-on sessions (4)](catalog/v1/05-sessions.md#crash-proof-and-always-on-sessions)

**[6. Worktrees and terminal experience (1053)](catalog/v1/06-worktrees-and-terminal.md)**

- [Plugin collections you install one by one (32)](catalog/v1/06-worktrees-and-terminal.md#plugin-collections-you-install-one-by-one)
- [Fuzzy command palettes for Herdr actions and plugins (24)](catalog/v1/06-worktrees-and-terminal.md#fuzzy-command-palettes-for-herdr-actions-and-plugins)
- [Custom command and script launchers (11)](catalog/v1/06-worktrees-and-terminal.md#custom-command-and-script-launchers)
- [One-command worktree and agent session starters (9)](catalog/v1/06-worktrees-and-terminal.md#one-command-worktree-and-agent-session-starters)
- [Worktrees created in one step from a pull request, issue or ticket (13)](catalog/v1/06-worktrees-and-terminal.md#worktrees-created-in-one-step-from-a-pull-request-issue-or-ticket)
- [Worktree manager CLIs and TUIs wired into Herdr (13)](catalog/v1/06-worktrees-and-terminal.md#worktree-manager-clis-and-tuis-wired-into-herdr)
- [Worktrunk integrations (8)](catalog/v1/06-worktrees-and-terminal.md#worktrunk-integrations)
- [Browsers and listers for existing worktrees (9)](catalog/v1/06-worktrees-and-terminal.md#browsers-and-listers-for-existing-worktrees)
- [Worktree setup scripts and lifecycle hooks (19)](catalog/v1/06-worktrees-and-terminal.md#worktree-setup-scripts-and-lifecycle-hooks)
- [Worktreeinclude and ignored-file copiers (23)](catalog/v1/06-worktrees-and-terminal.md#worktreeinclude-and-ignored-file-copiers)
- [Layouts applied to new worktrees (4)](catalog/v1/06-worktrees-and-terminal.md#layouts-applied-to-new-worktrees)
- [Worktree locations and repository layouts (4)](catalog/v1/06-worktrees-and-terminal.md#worktree-locations-and-repository-layouts)
- [Per-worktree ports, containers and databases (6)](catalog/v1/06-worktrees-and-terminal.md#per-worktree-ports-containers-and-databases)
- [Worktree merge, cleanup and safe removal (7)](catalog/v1/06-worktrees-and-terminal.md#worktree-merge-cleanup-and-safe-removal)
- [Multi-repository workspaces and worktrees (7)](catalog/v1/06-worktrees-and-terminal.md#multi-repository-workspaces-and-worktrees)
- [Jujutsu, Mercurial, copy-on-write and copied workspaces (9)](catalog/v1/06-worktrees-and-terminal.md#jujutsu-mercurial-copy-on-write-and-copied-workspaces)
- [Background Git fetch and repository sync (4)](catalog/v1/06-worktrees-and-terminal.md#background-git-fetch-and-repository-sync)
- [Defaults for new tabs and spaces: directory, agent and startup command (5)](catalog/v1/06-worktrees-and-terminal.md#defaults-for-new-tabs-and-spaces-directory-agent-and-startup-command)
- [Live diff viewers for agent changes (18)](catalog/v1/06-worktrees-and-terminal.md#live-diff-viewers-for-agent-changes)
- [Hunk diff launchers (10)](catalog/v1/06-worktrees-and-terminal.md#hunk-diff-launchers)
- [tuicr, revdiff and lumen review launchers (7)](catalog/v1/06-worktrees-and-terminal.md#tuicr-revdiff-and-lumen-review-launchers)
- [Pull request, stacked-diff and plan review sessions (10)](catalog/v1/06-worktrees-and-terminal.md#pull-request-stacked-diff-and-plan-review-sessions)
- [Source-control panels with staging and commits (8)](catalog/v1/06-worktrees-and-terminal.md#source-control-panels-with-staging-and-commits)
- [lazygit, gitui and other Git TUI launchers (8)](catalog/v1/06-worktrees-and-terminal.md#lazygit-gitui-and-other-git-tui-launchers)
- [Git graph and commit history panes (4)](catalog/v1/06-worktrees-and-terminal.md#git-graph-and-commit-history-panes)
- [Git branch and dirty-file counts in the sidebar (10)](catalog/v1/06-worktrees-and-terminal.md#git-branch-and-dirty-file-counts-in-the-sidebar)
- [Pull request and CI status tokens on workspaces (25)](catalog/v1/06-worktrees-and-terminal.md#pull-request-and-ci-status-tokens-on-workspaces)
- [Pull request, issue and spec boards (15)](catalog/v1/06-worktrees-and-terminal.md#pull-request-issue-and-spec-boards)
- [CI check and build run panes (4)](catalog/v1/06-worktrees-and-terminal.md#ci-check-and-build-run-panes)
- [Test and build runners that report back to agents (5)](catalog/v1/06-worktrees-and-terminal.md#test-and-build-runners-that-report-back-to-agents)
- [File-tree sidebars with previews and Git status (14)](catalog/v1/06-worktrees-and-terminal.md#file-tree-sidebars-with-previews-and-git-status)
- [Yazi, nnn and other terminal file managers (9)](catalog/v1/06-worktrees-and-terminal.md#yazi-nnn-and-other-terminal-file-managers)
- [Path hints that preview files agents mention (8)](catalog/v1/06-worktrees-and-terminal.md#path-hints-that-preview-files-agents-mention)
- [Fuzzy file pickers that insert or open paths (5)](catalog/v1/06-worktrees-and-terminal.md#fuzzy-file-pickers-that-insert-or-open-paths)
- [URL pickers and link openers (13)](catalog/v1/06-worktrees-and-terminal.md#url-pickers-and-link-openers)
- [Markdown and document previews beside agents (10)](catalog/v1/06-worktrees-and-terminal.md#markdown-and-document-previews-beside-agents)
- [Image, PDF and gallery previews (6)](catalog/v1/06-worktrees-and-terminal.md#image-pdf-and-gallery-previews)
- [Mermaid, LaTeX and diagram renderers (6)](catalog/v1/06-worktrees-and-terminal.md#mermaid-latex-and-diagram-renderers)
- [Terminal browsers and drivable Chromium panes for Herdr TUI (8)](catalog/v1/06-worktrees-and-terminal.md#terminal-browsers-and-drivable-chromium-panes-for-herdr-tui)
- [Shared canvases, mind maps and workflow graphs (5)](catalog/v1/06-worktrees-and-terminal.md#shared-canvases-mind-maps-and-workflow-graphs)
- [Pane focus that wraps into neighboring tabs and workspaces (7)](catalog/v1/06-worktrees-and-terminal.md#pane-focus-that-wraps-into-neighboring-tabs-and-workspaces)
- [EasyMotion-style jump hints for panes, tabs and agents (9)](catalog/v1/06-worktrees-and-terminal.md#easymotion-style-jump-hints-for-panes-tabs-and-agents)
- [Pane marks and harpoon-style bookmarks (5)](catalog/v1/06-worktrees-and-terminal.md#pane-marks-and-harpoon-style-bookmarks)
- [Numbered tabs and workspaces that match jump shortcuts (12)](catalog/v1/06-worktrees-and-terminal.md#numbered-tabs-and-workspaces-that-match-jump-shortcuts)
- [Pane IDs and indexes for pointing agents at panes (15)](catalog/v1/06-worktrees-and-terminal.md#pane-ids-and-indexes-for-pointing-agents-at-panes)
- [Pane equalizers and auto-resize (9)](catalog/v1/06-worktrees-and-terminal.md#pane-equalizers-and-auto-resize)
- [Focus-driven resizing, zen width and smart splits (9)](catalog/v1/06-worktrees-and-terminal.md#focus-driven-resizing-zen-width-and-smart-splits)
- [tmux-style layout presets and tiling layouts (13)](catalog/v1/06-worktrees-and-terminal.md#tmux-style-layout-presets-and-tiling-layouts)
- [Swap, rotate and rearrange panes in a tab (7)](catalog/v1/06-worktrees-and-terminal.md#swap-rotate-and-rearrange-panes-in-a-tab)
- [Pane grids and visual layout editors (4)](catalog/v1/06-worktrees-and-terminal.md#pane-grids-and-visual-layout-editors)
- [Live tiled overviews of all panes (5)](catalog/v1/06-worktrees-and-terminal.md#live-tiled-overviews-of-all-panes)
- [Broadcast input to several panes (7)](catalog/v1/06-worktrees-and-terminal.md#broadcast-input-to-several-panes)
- [Scratch shells and floating popup terminals (11)](catalog/v1/06-worktrees-and-terminal.md#scratch-shells-and-floating-popup-terminals)
- [Confirm-before-close prompts (6)](catalog/v1/06-worktrees-and-terminal.md#confirm-before-close-prompts)
- [Which-key menus and keybinding cheat sheets (14)](catalog/v1/06-worktrees-and-terminal.md#which-key-menus-and-keybinding-cheat-sheets)
- [Keymap presets that mimic tmux, Chrome and Hyprland (7)](catalog/v1/06-worktrees-and-terminal.md#keymap-presets-that-mimic-tmux-chrome-and-hyprland)
- [Repeatable keys, key modes and extra keybindable actions (5)](catalog/v1/06-worktrees-and-terminal.md#repeatable-keys-key-modes-and-extra-keybindable-actions)
- [Touchpad, scrolling, cursor and input-source helpers (8)](catalog/v1/06-worktrees-and-terminal.md#touchpad-scrolling-cursor-and-input-source-helpers)
- [Keybinding trainers and tutorials (7)](catalog/v1/06-worktrees-and-terminal.md#keybinding-trainers-and-tutorials)
- [All-in-one status bars and footers (5)](catalog/v1/06-worktrees-and-terminal.md#all-in-one-status-bars-and-footers)
- [Agent logos, kind and model badges in the sidebar (11)](catalog/v1/06-worktrees-and-terminal.md#agent-logos-kind-and-model-badges-in-the-sidebar)
- [Animated state icons, counts and spinners on rows (10)](catalog/v1/06-worktrees-and-terminal.md#animated-state-icons-counts-and-spinners-on-rows)
- [Descriptions, notes and status marks on workspace and agent rows (6)](catalog/v1/06-worktrees-and-terminal.md#descriptions-notes-and-status-marks-on-workspace-and-agent-rows)
- [Latest prompt and task summaries on agent rows and pane headers (6)](catalog/v1/06-worktrees-and-terminal.md#latest-prompt-and-task-summaries-on-agent-rows-and-pane-headers)
- [Workspace colors, icons and highlights (7)](catalog/v1/06-worktrees-and-terminal.md#workspace-colors-icons-and-highlights)
- [Unread and needs-action markers (7)](catalog/v1/06-worktrees-and-terminal.md#unread-and-needs-action-markers)
- [Overlays and trackers for blocked agents (5)](catalog/v1/06-worktrees-and-terminal.md#overlays-and-trackers-for-blocked-agents)
- [Elapsed-time and last-activity timers (7)](catalog/v1/06-worktrees-and-terminal.md#elapsed-time-and-last-activity-timers)
- [Long-running command and build progress (4)](catalog/v1/06-worktrees-and-terminal.md#long-running-command-and-build-progress)
- [Agent activity timelines, event logs and sparklines (6)](catalog/v1/06-worktrees-and-terminal.md#agent-activity-timelines-event-logs-and-sparklines)
- [Prompt-cache countdown timers and warmers (7)](catalog/v1/06-worktrees-and-terminal.md#prompt-cache-countdown-timers-and-warmers)
- [Agents grouped by repository or project (6)](catalog/v1/06-worktrees-and-terminal.md#agents-grouped-by-repository-or-project)
- [Agents sorted by attention and priority (9)](catalog/v1/06-worktrees-and-terminal.md#agents-sorted-by-attention-and-priority)
- [Filters that limit the agent list (7)](catalog/v1/06-worktrees-and-terminal.md#filters-that-limit-the-agent-list)
- [Alternative tab lists and compact sidebars (14)](catalog/v1/06-worktrees-and-terminal.md#alternative-tab-lists-and-compact-sidebars)
- [Herdr TUI sidebar tree of projects, worktrees and agents (5)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-sidebar-tree-of-projects-worktrees-and-agents)
- [Workspace and repository status boards (4)](catalog/v1/06-worktrees-and-terminal.md#workspace-and-repository-status-boards)
- [Herdr TUI tab names written by an AI from prompts and pane activity (19)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-tab-names-written-by-an-ai-from-prompts-and-pane-activity)
- [Herdr TUI tab names copied from Claude Code and Codex session titles (28)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-tab-names-copied-from-claude-code-and-codex-session-titles)
- [Herdr TUI tab names synced from Pi, OpenCode, Hermes, Copilot and other agent sessions (13)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-tab-names-synced-from-pi-opencode-hermes-copilot-and-other-agent-sessions)
- [Herdr TUI tab names from the foreground process (13)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-tab-names-from-the-foreground-process)
- [Herdr TUI tab names from the working directory and Git branch (11)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-tab-names-from-the-working-directory-and-git-branch)
- [Tab icons, emoji and codename labels (7)](catalog/v1/06-worktrees-and-terminal.md#tab-icons-emoji-and-codename-labels)
- [Pane border labels and agent aliases (7)](catalog/v1/06-worktrees-and-terminal.md#pane-border-labels-and-agent-aliases)
- [Outer terminal and window title sync (11)](catalog/v1/06-worktrees-and-terminal.md#outer-terminal-and-window-title-sync)
- [Herdr TUI subscription quota gauges in the sidebar (22)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-subscription-quota-gauges-in-the-sidebar)
- [Herdr TUI subscription quota in the tab bar (11)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-subscription-quota-in-the-tab-bar)
- [Herdr TUI quota popups and dashboard panes (18)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-quota-popups-and-dashboard-panes)
- [Herdr TUI quota trackers that compare several accounts and profiles (6)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-quota-trackers-that-compare-several-accounts-and-profiles)
- [Herdr TUI API credit and provider balance meters (5)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-api-credit-and-provider-balance-meters)
- [Herdr TUI token spend and cost meters for agents (17)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-token-spend-and-cost-meters-for-agents)
- [Herdr TUI context-window meters per agent (7)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-context-window-meters-per-agent)
- [Machine CPU, memory, battery and network stats (8)](catalog/v1/06-worktrees-and-terminal.md#machine-cpu-memory-battery-and-network-stats)
- [Per-agent and per-workspace CPU, memory and disk use (7)](catalog/v1/06-worktrees-and-terminal.md#per-agent-and-per-workspace-cpu-memory-and-disk-use)
- [Agent reply and conversation viewers (11)](catalog/v1/06-worktrees-and-terminal.md#agent-reply-and-conversation-viewers)
- [Agent task lists and progress panes (8)](catalog/v1/06-worktrees-and-terminal.md#agent-task-lists-and-progress-panes)
- [Recaps, summaries and explanations of recent work (7)](catalog/v1/06-worktrees-and-terminal.md#recaps-summaries-and-explanations-of-recent-work)
- [Conversation turn indexes and fork trees (10)](catalog/v1/06-worktrees-and-terminal.md#conversation-turn-indexes-and-fork-trees)
- [Subagent trees and session flow graphs (11)](catalog/v1/06-worktrees-and-terminal.md#subagent-trees-and-session-flow-graphs)
- [Copy and capture agent replies and scrollback (7)](catalog/v1/06-worktrees-and-terminal.md#copy-and-capture-agent-replies-and-scrollback)
- [Copy hints and text pickers in the style of tmux-fingers (16)](catalog/v1/06-worktrees-and-terminal.md#copy-hints-and-text-pickers-in-the-style-of-tmux-fingers)
- [Quote and reference agent output in prompts (4)](catalog/v1/06-worktrees-and-terminal.md#quote-and-reference-agent-output-in-prompts)
- [Annotating terminal text and documents for agents (10)](catalog/v1/06-worktrees-and-terminal.md#annotating-terminal-text-and-documents-for-agents)
- [Herdr TUI palettes such as Modus, Flexoki and Synthwave (9)](catalog/v1/06-worktrees-and-terminal.md#herdr-tui-palettes-such-as-modus-flexoki-and-synthwave)
- [Theme pickers, font choosers and color tools (5)](catalog/v1/06-worktrees-and-terminal.md#theme-pickers-font-choosers-and-color-tools)
- [Theme sync with Ghostty, kitty, Omarchy and other apps (8)](catalog/v1/06-worktrees-and-terminal.md#theme-sync-with-ghostty-kitty-omarchy-and-other-apps)
- [Command policies and approval gates (8)](catalog/v1/06-worktrees-and-terminal.md#command-policies-and-approval-gates)
- [Collision, secret and plugin-safety warnings (2)](catalog/v1/06-worktrees-and-terminal.md#collision-secret-and-plugin-safety-warnings)
- [Agent detection inside SSH sessions and dev containers (7)](catalog/v1/06-worktrees-and-terminal.md#agent-detection-inside-ssh-sessions-and-dev-containers)
- [Project run commands and dev-service runners (6)](catalog/v1/06-worktrees-and-terminal.md#project-run-commands-and-dev-service-runners)
- [Plugin SDKs, libraries and project starters (5)](catalog/v1/06-worktrees-and-terminal.md#plugin-sdks-libraries-and-project-starters)
- [Portable Herdr TUI setups and migration notes (8)](catalog/v1/06-worktrees-and-terminal.md#portable-herdr-tui-setups-and-migration-notes)

**[7. Apps, companion integrations, and installation (522)](catalog/v1/07-apps-and-installation.md)**

- [Native macOS terminal clients for Herdr (11)](catalog/v1/07-apps-and-installation.md#native-macos-terminal-clients-for-herdr)
- [Windows desktop clients and workbenches (3)](catalog/v1/07-apps-and-installation.md#windows-desktop-clients-and-workbenches)
- [Linux and cross-platform desktop clients (4)](catalog/v1/07-apps-and-installation.md#linux-and-cross-platform-desktop-clients)
- [Desktop apps with chat views and agent-team workspaces (4)](catalog/v1/07-apps-and-installation.md#desktop-apps-with-chat-views-and-agent-team-workspaces)
- [Launchers, Dock icons and desktop entry points (6)](catalog/v1/07-apps-and-installation.md#launchers-dock-icons-and-desktop-entry-points)
- [iPhone and iPad apps for Herdr (11)](catalog/v1/07-apps-and-installation.md#iphone-and-ipad-apps-for-herdr)
- [Android apps for Herdr (5)](catalog/v1/07-apps-and-installation.md#android-apps-for-herdr)
- [Cross-platform mobile clients, relays and gateways (11)](catalog/v1/07-apps-and-installation.md#cross-platform-mobile-clients-relays-and-gateways)
- [macOS menu bar agent trackers (17)](catalog/v1/07-apps-and-installation.md#macos-menu-bar-agent-trackers)
- [Notch panels and floating macOS widgets (2)](catalog/v1/07-apps-and-installation.md#notch-panels-and-floating-macos-widgets)
- [Omarchy bar widgets for agent status (20)](catalog/v1/07-apps-and-installation.md#omarchy-bar-widgets-for-agent-status)
- [Omarchy overlays, consoles and remote dashboards (7)](catalog/v1/07-apps-and-installation.md#omarchy-overlays-consoles-and-remote-dashboards)
- [KDE Plasma, Cinnamon and DankMaterialShell widgets (3)](catalog/v1/07-apps-and-installation.md#kde-plasma-cinnamon-and-dankmaterialshell-widgets)
- [Browser workbenches and control panels for desktop (8)](catalog/v1/07-apps-and-installation.md#browser-workbenches-and-control-panels-for-desktop)
- [Web boards showing every agent's state across sessions and machines (13)](catalog/v1/07-apps-and-installation.md#web-boards-showing-every-agents-state-across-sessions-and-machines)
- [Self-hosted web terminals for Herdr sessions (19)](catalog/v1/07-apps-and-installation.md#self-hosted-web-terminals-for-herdr-sessions)
- [Phone web dashboards that list agents and answer prompts (27)](catalog/v1/07-apps-and-installation.md#phone-web-dashboards-that-list-agents-and-answer-prompts)
- [Chat-style phone web apps with transcripts, approvals and voice input (9)](catalog/v1/07-apps-and-installation.md#chat-style-phone-web-apps-with-transcripts-approvals-and-voice-input)
- [Live session sharing, Cloudflare tunnels and cloud relays (8)](catalog/v1/07-apps-and-installation.md#live-session-sharing-cloudflare-tunnels-and-cloud-relays)
- [Stream Deck, OpenDeck and Ulanzi agent key grids (12)](catalog/v1/07-apps-and-installation.md#stream-deck-opendeck-and-ulanzi-agent-key-grids)
- [Macro pads, dials and programmable keyboards (13)](catalog/v1/07-apps-and-installation.md#macro-pads-dials-and-programmable-keyboards)
- [MIDI controllers and pad surfaces (4)](catalog/v1/07-apps-and-installation.md#midi-controllers-and-pad-surfaces)
- [Game controllers as Herdr remotes (4)](catalog/v1/07-apps-and-installation.md#game-controllers-as-herdr-remotes)
- [LED lights and microcontroller status beacons (7)](catalog/v1/07-apps-and-installation.md#led-lights-and-microcontroller-status-beacons)
- [Smartwatches, glasses, touchscreens and other secondary displays (7)](catalog/v1/07-apps-and-installation.md#smartwatches-glasses-touchscreens-and-other-secondary-displays)
- [Pixel-art and 3D office views outside the Herdr app (12)](catalog/v1/07-apps-and-installation.md#pixel-art-and-3d-office-views-outside-the-herdr-app)
- [Pets, farms, races and other game worlds outside the Herdr app (22)](catalog/v1/07-apps-and-installation.md#pets-farms-races-and-other-game-worlds-outside-the-herdr-app)
- [Terminal arcade games, video, drawing and daily cards for idle time (7)](catalog/v1/07-apps-and-installation.md#terminal-arcade-games-video-drawing-and-daily-cards-for-idle-time)
- [Docker Sandboxes and container sandboxes for agents (9)](catalog/v1/07-apps-and-installation.md#docker-sandboxes-and-container-sandboxes-for-agents)
- [Local microVMs and virtual machines for agents (7)](catalog/v1/07-apps-and-installation.md#local-microvms-and-virtual-machines-for-agents)
- [Cloud sandboxes and microVM boxes for agents (12)](catalog/v1/07-apps-and-installation.md#cloud-sandboxes-and-microvm-boxes-for-agents)
- [Hosted agent runtimes and cloud agent sessions (6)](catalog/v1/07-apps-and-installation.md#hosted-agent-runtimes-and-cloud-agent-sessions)
- [SSH helpers, Wake-on-LAN, WSL tabs and phone-sized SSH views (7)](catalog/v1/07-apps-and-installation.md#ssh-helpers-wake-on-lan-wsl-tabs-and-phone-sized-ssh-views)
- [Server and VM provisioning for always-on remote agents (8)](catalog/v1/07-apps-and-installation.md#server-and-vm-provisioning-for-always-on-remote-agents)
- [Container images that host Herdr for agents (3)](catalog/v1/07-apps-and-installation.md#container-images-that-host-herdr-for-agents)
- [Listening ports, dev servers and leftover processes (12)](catalog/v1/07-apps-and-installation.md#listening-ports-dev-servers-and-leftover-processes)
- [Dev-service dashboards and process managers (6)](catalog/v1/07-apps-and-installation.md#dev-service-dashboards-and-process-managers)
- [Docker, Kubernetes, cluster, cloud and scheduler operations panes (13)](catalog/v1/07-apps-and-installation.md#docker-kubernetes-cluster-cloud-and-scheduler-operations-panes)
- [Auto-approve and auto-enter helpers for agent prompts (5)](catalog/v1/07-apps-and-installation.md#auto-approve-and-auto-enter-helpers-for-agent-prompts)
- [Keep-awake and sleep control while agents work (10)](catalog/v1/07-apps-and-installation.md#keep-awake-and-sleep-control-while-agents-work)
- [Per-tab, per-pane and per-workspace notes and scratchpads (11)](catalog/v1/07-apps-and-installation.md#per-tab-per-pane-and-per-workspace-notes-and-scratchpads)
- [Markdown notebooks, outliners and searchable note managers (4)](catalog/v1/07-apps-and-installation.md#markdown-notebooks-outliners-and-searchable-note-managers)
- [To-do lists and task logs in a pane or popup (9)](catalog/v1/07-apps-and-installation.md#to-do-lists-and-task-logs-in-a-pane-or-popup)
- [Prompt libraries, composers and snippets (10)](catalog/v1/07-apps-and-installation.md#prompt-libraries-composers-and-snippets)
- [Clipboard history, paste buffers and file or image attachments (8)](catalog/v1/07-apps-and-installation.md#clipboard-history-paste-buffers-and-file-or-image-attachments)
- [Password, secret and credential pickers (4)](catalog/v1/07-apps-and-installation.md#password-secret-and-credential-pickers)
- [Finder and file-manager openers (5)](catalog/v1/07-apps-and-installation.md#finder-and-file-manager-openers)
- [Translation and text-explanation popups (6)](catalog/v1/07-apps-and-installation.md#translation-and-text-explanation-popups)
- [Agent skill, MCP and instruction-file tooling (7)](catalog/v1/07-apps-and-installation.md#agent-skill-mcp-and-instruction-file-tooling)
- [Git clients, activity heatmaps and GitHub Actions panes (7)](catalog/v1/07-apps-and-installation.md#git-clients-activity-heatmaps-and-github-actions-panes)
- [Database and API client panes (6)](catalog/v1/07-apps-and-installation.md#database-and-api-client-panes)
- [Mobile app simulators, emulators and build panes (3)](catalog/v1/07-apps-and-installation.md#mobile-app-simulators-emulators-and-build-panes)
- [Build systems, dbt and web-app inspection panes (5)](catalog/v1/07-apps-and-installation.md#build-systems-dbt-and-web-app-inspection-panes)
- [Google Calendar and Gmail panes (5)](catalog/v1/07-apps-and-installation.md#google-calendar-and-gmail-panes)
- [Music, radio and Spotify controls in Herdr TUI panes (12)](catalog/v1/07-apps-and-installation.md#music-radio-and-spotify-controls-in-herdr-tui-panes)
- [Clocks, Pomodoro and countdown timers in Herdr TUI panes (5)](catalog/v1/07-apps-and-installation.md#clocks-pomodoro-and-countdown-timers-in-herdr-tui-panes)
- [Feeds, stock tickers, chat and widget dashboards in Herdr TUI panes (6)](catalog/v1/07-apps-and-installation.md#feeds-stock-tickers-chat-and-widget-dashboards-in-herdr-tui-panes)
- [Shell, history and config-reload helpers (6)](catalog/v1/07-apps-and-installation.md#shell-history-and-config-reload-helpers)
- [Package-manager installs and distro packages (8)](catalog/v1/07-apps-and-installation.md#package-manager-installs-and-distro-packages)
- [Setup wizards, config syncing and getting-started guides (8)](catalog/v1/07-apps-and-installation.md#setup-wizards-config-syncing-and-getting-started-guides)
- [Herdr TUI plugin managers and marketplaces (7)](catalog/v1/07-apps-and-installation.md#herdr-tui-plugin-managers-and-marketplaces)
- [Automatic updaters for Herdr, plugins and agent CLIs (6)](catalog/v1/07-apps-and-installation.md#automatic-updaters-for-herdr-plugins-and-agent-clis)

**[8. Experimental projects (12)](catalog/v1/08-experimental.md)**

- [Plugin labs and alternative interface experiments (6)](catalog/v1/08-experimental.md#plugin-labs-and-alternative-interface-experiments)
- [Courses, maps and side projects built around Herdr (6)](catalog/v1/08-experimental.md#courses-maps-and-side-projects-built-around-herdr)

</details>

<!-- herdr-v1:end -->
