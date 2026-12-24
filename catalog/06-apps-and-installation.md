# Awesome Herdr: Apps, clients and installation

The full list for domain 6 of [Awesome Herdr](../README.md#6-apps-clients-and-installation), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6).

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
- [Phone web dashboards and chat apps (18)](#phone-web-dashboards-and-chat-apps)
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

---

## 6. Apps, clients and installation

*159 projects. Desktop, mobile and web clients, companion apps and installers for herdr-core.*

### Native macOS terminal clients

*6 projects. Native macOS apps for Herdr and herdr-core terminal sessions with attention tracking, host switching, and workspace tools.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Renders local/SSH Herdr, tmux, and Zellij sessions in libghostty, sorting waiting agents first, reconnecting SSH, and creating kwt worktrees. |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 59 | Composes Ghostty, browser, and Markdown panels in spatial herdr-core workspaces with a c11 hc CLI adapter, agent skills, and sidebar alerts. |
| [**rarce/wooloo**](https://github.com/rarce/wooloo) | 14 | Connects in SwiftUI to local/SSH Herdr Spaces with sounds, toasts, unread marks, file/Markdown editing, Git diffs, and ssh -L port forwarding. |
| [**contursofran/contr**](https://github.com/contursofran/contr) | 2 | Monitors herdr-core in Go and MyGo with a top-notch prompt inbox, agent-hierarchy sidebar, worktree file tree, and Claude/Codex usage meters. |
| [**PerIPan/herdr-core-GUI**](https://github.com/PerIPan/herdr-core-GUI) | 0 | Adds a Ghostty and tmux frontend for herdr-core on macOS with a project sidebar, tab bar, live agent status indicators, a Needs-you queue, and right-click menus. Supports multi-host hc servers, per-account Claude 5-hour usage lines, dev server links, drag-and-drop file uploads, and split-right child shells. |
| [**nomyfan/mux**](https://github.com/nomyfan/mux) | 0 | Provides a native macOS GUI client for herdr-core (hc) built with Go, MyGo, and libghostty-vt. Ships a bundled mux skill so agents inside panes can discover their workspace, tab, and surrounding panes. |

### Herdr app forks and custom builds

*5 projects. Downstream Herdr forks and patched builds add custom workspace panes, native previews, code review, or new OS targets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**NakiriYuuzu/Yuzora**](https://github.com/NakiriYuuzu/Yuzora) | 8 | Runs persistent Claude Code, Codex, and Pi sessions with yuzora-shell-tabs splits for IntelliJ-style Git, editing, databases, and SSH/SFTP. |
| [**ruchira-edirisinghe/zendr**](https://github.com/ruchira-edirisinghe/zendr) | 3 | Packages a Herdr desktop app, daemon, and TUI adding an agent status sidebar, notifications drawer for waiting agents, and code reviewer. |
| [**obqyuxi/herdr-universal-preview**](https://github.com/obqyuxi/herdr-universal-preview) | 1 | Patches Herdr v0.1.14 with nativeView previews (PDFKit/Quick Look/AVKit), CEF Chromium browser, tabs-plus, and an encrypted HarmonyOS bridge. |
| [**nirmitpatel9714-hue/Bubble**](https://github.com/nirmitpatel9714-hue/Bubble) | 0 | Runs a GPUI desktop terminal and coding-agent client forked from herdr-app on top of herdr-core (hc), supporting all Herdr app layouts and mods. Ports Bubble's bundled code editor, Git, AI chat, preview, diagnostics, tiled tabs, and webhook features. |
| [**ryg40/tenant-herdr**](https://github.com/ryg40/tenant-herdr) | 0 | Maintains a telemetry-free, build-from-source fork of the Herdr desktop app with opt-in release downloads via HERDR_RELEASES_URL. Bundles two local layouts and a suite of custom mods for owner task rails, agent timelines, artifacts, an embedded browser, and quota meters. |

### Desktop agent-team and chat apps

*5 projects. Desktop clients for managing Herdr agent chats, attention queues, Kanban boards, and team dockets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 75 | Turns Claude, Codex, pi, Antigravity, and Grok tabs into Markdown chats with a Needs-you queue, Overview grid, and a Tailscale mobile page. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Runs Claude, Codex, Cursor, agy, and pi in restart-safe herdr-core PTYs from Kanban cards with Git worktrees, YAML workflows, and diff review. |
| [**captjt/wheelhouse**](https://github.com/captjt/wheelhouse) | 3 | Records Claude, Codex, Antigravity, and Pi on Herdr and Rex as signed dockets with phone chat, blind PR reviews, and Linear-triggered builds. |
| [**adari-app/adari**](https://github.com/adari-app/adari) | 1 | Provides an open-source Apple Silicon macOS desktop app with a Ghostty terminal and native Chat view for Claude Code, Codex, and Antigravity CLI sessions across local and SSH-connected Herdr hosts. Includes interactive question cards, model and effort selectors, and built-in herdr-core backend support. |
| [**fermat0118/TACT**](https://github.com/fermat0118/TACT) | 0 | Directs a Claude Code supervisor and subagent team across Codex, Gemini, Antigravity, Ollama, and OpenCode inside herdr-core (hc) terminals from a Windows desktop app. Displays live agent progress, supports drag-and-drop file or video inputs, and presents one-click approval cards in Japanese. |

### Windows, Linux and cross-platform desktop clients

*11 projects. Desktop, browser, and TUI clients run Herdr and herdr-core workspaces across Windows, Linux, macOS, and phones.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,404 | Manages Herdr 1/2 and tmux sessions with bundled herdr-core, Git worktrees, split panes, unified diffs, PRs, browser previews, and mods. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 140 | Renders Luau desktop apps in Rust and GPUI with live hot-reload for splits, toolbars, explorer, and diffs, plus one-click herdr-core setup. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 68 | Pipes hc JSON-RPC over a Noise E2EE mesh to sync spaces, panes, and status-grouped agent sessions across Electron, browser PWA, and phones. |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 41 | Controls herdr-core locally or via SSH in a Rust TUI sharing Herdr configs, with splits, zoom, floating shells, Peek, and SSH image paste. |
| [**getshepherd/shepherd**](https://github.com/getshepherd/shepherd) | 16 | Tracks Claude Code and Codex wait durations and macOS notification approvals for Herdr workspaces with folded worktrees, diffs, and a file tree. |
| [**lukeed/rodeo**](https://github.com/lukeed/rodeo) | 15 | Provides a Rust terminal UI client for herdr-core on Linux and macOS using Herdr TUI keybindings and styling. Shares spaces, tabs, and split panes live with the Herdr app while supporting remote machines, worktrees, popups, copy mode, and Kitty graphics. |
| [**moonframehq/moonmux**](https://github.com/moonframehq/moonmux) | 7 | Runs a native Rust and GPUI desktop client on macOS, Linux, and Windows that keeps terminal and coding-agent sessions persistent in herdr-core or tmux. Provides spaces, split panes, an attention-grouped agents sidebar, Files and Changes panels, and live Luau customization. |
| [**Gudals0320/atrium**](https://github.com/Gudals0320/atrium) | 6 | Shows live herdr-core agent terminals and repository states on a Windows infinite canvas. |
| [**Krishnapthm/canopy**](https://github.com/Krishnapthm/canopy) | 4 | Puts coding agents, persistent herdr-core terminals, a browser, and an iOS simulator on a Figma-like canvas for macOS and Linux. Connects agents to browsers and simulators, surfaces waiting agents, and keeps sessions running when the window closes. |
| [**contursofran/contr-rune**](https://github.com/contursofran/contr-rune) | 0 | Experiments with a GPU-rendered Rust UI client built on Rune for projects, tabs, split terminals, file diffs, and herdr-core agent rows. Integrates contr session hooks while omitting features such as text selection and interactive split actions. |
| [**BTL00/hc-tui**](https://github.com/BTL00/hc-tui) | 0 | Runs an unofficial Rust terminal UI for herdr-core (hc) on Windows, Linux, and macOS that shares live workspaces, tabs, and split layouts with the Herdr desktop and mobile apps. Supports multi-machine SSH or Tailscale trees, predictive echo, Herdr TUI keybindings, and verbatim code-block copying from Claude transcripts. |

### Desktop tray and Linux bar widgets

*4 projects. System-tray, overlay, and Linux bar widgets that surface live Herdr agent states and jump to active panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Displays an urgency-colored server badge in the QML Omarchy bar, listing local and saved SSH sessions so clicking any row opens that agent. |
| [**shu-go/hcagents**](https://github.com/shu-go/hcagents) | 0 | Renders an always-on-top Wails v3 overlay and tray for herdr-app and hc agents with pinned groups and subagent trees to switch tabs or peek. |
| [**jmmaranan/omarchy-herdr-core**](https://github.com/jmmaranan/omarchy-herdr-core) | 0 | Tracks claude, codex, agy, and pi across herdr-app and hc terminals in an Omarchy Quickshell bar, jumping to split panes with Hyprland focus. |
| [**Mor-dev/herdr-agent-monitor**](https://github.com/Mor-dev/herdr-agent-monitor) | 0 | Shows live Herdr TUI and Herdr app agent states in a DankMaterialShell bar widget and focuses an agent on click. |

### iPhone and iPad clients

*9 projects. Native iOS and iPadOS apps connect to Herdr agents over SSH, Tailscale, or LAN for chat and terminal control.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 958 | Supervises Claude Code and Codex across Herdr TUI, Core, Tmux, and Rex on iOS 18+ with QR pairing, encrypted push, and Live Activities. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 161 | Connects iPhone, iPad, and Android to Herdr for Claude Code, Codex, OpenCode, Pi, and Antigravity CLI with chat, change review, and opt-in push. |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Renders Ghostty-powered terminals for herdr-core on iOS 26+ via Secure Enclave or FIDO2 SSH with herdr spaces, tabs, and one-tap prompt replies. |
| [**cunderw/driverr**](https://github.com/cunderw/driverr) | 10 | Connects iPhone and iPad to herdr and tmux over SSH with native SwiftUI views and a Needs You chat approval inbox. |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 9 | Drives Claude, Cursor, and Codex in Herdr TUI or Core on iOS 17+ iPhone and iPad with split views, Compose, dictation, and photo uploads. |
| [**forsakesoul/palmhelm**](https://github.com/forsakesoul/palmhelm) | 2 | Syncs Claude Code and Codex to iPhone and Mac via Palmhelm Bridge, filtering tool output with queued prompts, mid-turn inserts, and approvals. |
| [**waycar/waycar-app**](https://github.com/waycar/waycar-app) | 2 | Connects iPhone and iPad users to Herdr, herdr-core, tmux, and Zellij coding agents over SSH and Mosh in a native SwiftUI app. Displays a status-sorted agent console, live terminals, chat view with approval cards, voice dictation, and AI quota gauges. |
| [**thorsten/Kelpie**](https://github.com/thorsten/Kelpie) | 2 | Controls Herdr spaces from an iPad or iPhone over a USB cable alongside a macOS menu-bar app and desktop widget. Shows space states with color-coded buttons, starts or stops agents, and sends alerts when a space needs attention. |
| [**Moolan-d/yochi**](https://github.com/Moolan-d/yochi) | 1 | Monitors and steers Claude Code, Codex, and Pi sessions managed by herdr-core (hc) from an iPhone SwiftUI app over Tailscale or a self-hosted Cloudflare relay. Renders conversations, permission prompts, Git diffs, and interactive Ghostty terminals with Bark push notifications. |

### Android clients

*15 projects. Android apps that monitor Herdr and herdr-core workspaces, inspect terminals or chat feeds, and answer prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**makefunstuff/herdr-android**](https://github.com/makefunstuff/herdr-android) | 20 | Connects to Herdr and herdr-core via SSH QR pairing to sort tasks, view PR checks, answer approval cards, and open terminal or browser panes. |
| [**nimrc/bellterm**](https://github.com/nimrc/bellterm) | 9 | Renders Herdr workspaces and split panes with libghostty-vt over SSH jump hosts, OpenSSH certs, and background needs-input notifications. |
| [**finik/shepherd**](https://github.com/finik/shepherd) | 6 | Auto-detects herdr-core or Herdr TUI sockets over SSH to show a chat-only feed and option pager for Claude Code, Codex, OpenCode, Pi, and muse. |
| [**tajchert/flocket**](https://github.com/tajchert/flocket) | 3 | Connects via ssh host hc connect to federated multi-host machines, pairing a status list with pinch-zoom libghostty terminals and extra keys. |
| [**HoneyPaptan/simple**](https://github.com/HoneyPaptan/simple) | 2 | Runs Claude Code, OpenCode, and Cursor via a Go daemon over Tailscale/LAN pinned TLS with diff review, offline queuing, and Allow/Deny alerts. |
| [**trevarj/goatr**](https://github.com/trevarj/goatr) | 1 | Connects Android 10+ devices to herdr-core via E2E iroh tunnels or pinned SSH, bundling a Zagal client, desktop pairing bridge, and Nix flake. |
| [**vampik33/shellherd**](https://github.com/vampik33/shellherd) | 1 | Connects an Android phone over SSH or mosh to monitor Herdr TUI and herdr-core agents, stream live pane output, and read Claude Code or Codex chats. Supports starting and closing spaces and agents, running slash commands and skills, and receiving notifications when agents finish or block. |
| [**XicuM/herdr-mobile**](https://github.com/XicuM/herdr-mobile) | 0 | Monitors Herdr agents from several machines in an Android and Linux client, streams interactive terminals, and sends background alerts when an agent needs input. Talks to the herdr-bridge daemon over Tailscale or SSH. |
| [**BillJr99/HerdrDroid**](https://github.com/BillJr99/HerdrDroid) | 0 | Monitors and controls Herdr coding agents from an Android device over SSH or SSH over WebSocket. Displays agent transcripts, board status, and usage limits while letting users answer prompts, approve commands, and send tasks from a phone. |
| [**Osc100/zagal**](https://github.com/Osc100/zagal) | 0 | Connects Android phones and tablets to herdr-core machines over SSH with a native layout modeled after the Herdr app and a Ghostty VT terminal. Groups agents across multiple hosts by attention state, manages spaces, tabs, and worktrees, and forwards notifications and pasted files or photos. |
| [**enzodevs/openherdr**](https://github.com/enzodevs/openherdr) | 0 | Monitors and answers Claude Code, Codex, and Pi agents across Herdr TUI and herdr-core hosts from a native Android app over SSH. Includes a structured chat view over SFTP, inline one-tap prompt replies, interactive terminals, file uploads, and on-device voice dictation. |
| [**gongitsune/herdr-mobile**](https://github.com/gongitsune/herdr-mobile) | 0 | Connects to herdr-core (hc) hosts over SSH from a native Kotlin and Jetpack Compose Android client using the framed generation-1 binary protocol. Streams interactive terminals via Termux views, verifies SSH host key fingerprints, and organizes spaces, tabs, and subagents in a tree drawer. |
| [**qapquiz/herdm**](https://github.com/qapquiz/herdm) | 0 | Connects to remote herdr-core terminals from a native Kotlin and NDK Android terminal emulator built on libghostty-vt. Lists live sessions with OSC 7501 agent status over SSH and supports attaching, resizing, and Mosh transport. |
| [**toto-castaldi/android-dektop-mode-herdr-app**](https://github.com/toto-castaldi/android-dektop-mode-herdr-app) | 0 | Provides a native Android Desktop Mode client in Kotlin and Compose that connects over SSH to local and remote herdr-core hosts. Manages spaces, tabs, panes, and agent status on an external monitor with keyboard shortcuts and herdr-app-style agent navigation commands. |
| [**werlang/herdr-whistl**](https://github.com/werlang/herdr-whistl) | 0 | Provides a minimalist Kotlin and Jetpack Compose Android client that connects directly to herdr-core (hc) over SSH without servers or telemetry. Organizes machines, spaces, and blocked agents alongside a live terminal view and sticky-Ctrl shortcut bar. |

### Cross-platform mobile clients and relays

*9 projects. iOS and Android clients with optional desktop or web views that reach coding agents via direct links, tunnels, or relays.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**nwverse/persona**](https://github.com/nwverse/persona) | 477 | Drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI across Herdr, Orca, Paseo, and Cindy with one-tap approvals and handoffs. |
| [**Crosery/herdr-pocket**](https://github.com/Crosery/herdr-pocket) | 9 | Links Claude Code, Codex, Gemini CLI, OpenCode, and OMP over encrypted P2P to a split chat/xterm workbench with worktrees and voiceprint lock. |
| [**juanibiapina/herdr-mobile**](https://github.com/juanibiapina/herdr-mobile) | 3 | Controls Claude Code and Pi over SSH via herdr-core connect using ~/.ssh/authorized_keys, with JavaScript UI mods on Android (not yet iOS). |
| [**0xharkirat/herdr_mobile**](https://github.com/0xharkirat/herdr_mobile) | 0 | Monitors herdr-core agents from iOS and Android over SSH using hc connect, listing blocked agents first so you can read screens and reply from your phone. Includes a Herdr app Phone mod for one-time QR code pairing over local Wi-Fi or Tailscale. |
| [**0xroylee/herdr-mobile-app**](https://github.com/0xroylee/herdr-mobile-app) | 0 | Pairs an Expo client with a Bun bridge for herdr-core and herdr-app agents via Tailscale Serve HTTPS or a Noise-protected Cloudflare Tunnel. |
| [**FaintGhost/herdr-nsgo**](https://github.com/FaintGhost/herdr-nsgo) | 0 | Manages Claude Code, Codex, Antigravity, Pi, and OMP in pure Go + NSGo v0.4 with Chat and VT terminal views, Git diffs, and Ed25519 TOFU keys. |
| [**nyx-rattapoom/herdr-mobile-client**](https://github.com/nyx-rattapoom/herdr-mobile-client) | 0 | Connects Android and iOS devices to Herdr TUI and herdr-core (hc connect) hosts over direct SSH with multi-hop jump-host support and pinned host keys. Streams live terminal output, sends agent prompts, and delivers background completion alerts. |
| [**yudelsuarez/Remote-Shell**](https://github.com/yudelsuarez/Remote-Shell) | 0 | Connects iPhone and Android devices over SSH to machines running herdr-core (hc) to monitor and drive coding agents. Displays pane layout maps, interactive terminals with inline images, live voice dictation, and spoken reply playback. |
| [**zog-tech/herdling**](https://github.com/zog-tech/herdling) | 0 | Monitors and steers Claude Code, Codex, Pi, OpenCode, omp, and Gemini CLI agents running under herdr-core from an iOS and Android app over SSH. Pairs with a Rust companion daemon (herdlingd) to provide a status-grouped board, chat view, live terminal, and notifications. |

### macOS menu bar agent trackers

*8 projects. Swift macOS menu bar trackers that surface Herdr agent states and jump straight to agent panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Tracks Herdr TUI and herdr-core streams in a SwiftUI/AppKit menu bar app, rolling up sub-agents and jumping to Herdr, Ghostty 1.4+, or Kero. |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Displays braille spinner, !N, and ✓N indicators on macOS 14+ with 5 grouped states, remote machine/task/age rows, and Reduce Motion support. |
| [**akiarostami/herdbar**](https://github.com/akiarostami/herdbar) | 1 | Tracks Claude Code on macOS 15+ with color-coded counts, expandable messages, custom banners, per-kind sounds, and per-agent mute rules. |
| [**olohmann/herdr-core-bar**](https://github.com/olohmann/herdr-core-bar) | 1 | Subscribes to local and remote herdr-core events on macOS 27+ for 8 agents with Copilot credits, shared read state, and Recent/By Space sort. |
| [**alex-devdone/raycast-herdr-status-bar**](https://github.com/alex-devdone/raycast-herdr-status-bar) | 0 | Shows Herdr agent states, token use, and session duration in the Raycast menu bar. |
| [**nedzib/herdr-corner**](https://github.com/nedzib/herdr-corner) | 0 | Monitors herdr-core coding agents from the macOS menu bar with a color-coded status dot and agent count. Opens a popover listing each agent's task, project, state, and recent terminal output with quick copy and folder actions. |
| [**koszcz/flip**](https://github.com/koszcz/flip) | 0 | Replaces Command+Tab on macOS with a filterable window switcher in the menu bar that queries herdr-core (hc) to show blocked, done, or working agent status per Herdr window. Supports pinning and launching named Herdr app instances. |
| [**reeeeeee-dev/herdr-menubar**](https://github.com/reeeeeee-dev/herdr-menubar) | 0 | Monitors Herdr app and herdr-core agents from a native macOS menu bar item with working and blocked counts. Lists spaces and agents to jump straight to a pane, opens new tabs, and starts or stops herdr-core. |

### macOS notch panels and floating widgets

*6 projects. MacBook notch panels and floating overlays for watching, focusing, and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked counts in a liquid-glass notch or pill with Metal ripple, Herdr/Ghostty/tmux focus, rename, and kill. |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Expands in 0.1s from a macOS 13+ notch or menu bar with breathing edge glows to approve permissions and answer AskUserQuestion prompts. |
| [**Hariketsu/herdr-perch**](https://github.com/Hariketsu/herdr-perch) | 0 | Colors a macOS 14+ Apple-silicon notch pixel by urgency, peeks stacked cards, groups 4 states on hover, and focuses Herdr TUI or app on click. |
| [**cagriy/herdr-notch-releases**](https://github.com/cagriy/herdr-notch-releases) | 0 | Distributes Herdr Notch macOS DMG installers via GitHub Releases (latest v2.3.0) and hosts appcast.xml and appcast-v2.xml update feeds. |
| [**mkdir-run-dev/herdr-status-notch**](https://github.com/mkdir-run-dev/herdr-status-notch) | 0 | Displays Herdr TUI and Herdr app workspace bottleneck chips in the macOS menu bar alongside a floating notch panel listing spaces, tabs, and active models. Clicking any chip or row brings Herdr.app or Rex forward and focuses the target workspace. |
| [**vietdv277/alfred-herdr**](https://github.com/vietdv277/alfred-herdr) | 0 | Adds an Alfred 6 workflow for macOS to list Herdr app agents by attention state, jump straight to blocked panes, and send quick replies without leaving the current app. Includes a floating live-updating panel and optional macOS notification banners. |

### Web workbenches and agent boards

*5 projects. Browser status boards and web workbenches for tracking, answering, and jumping to local or remote Herdr agent sessions.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Aggregates local and SSH Herdr hosts on desktop or phone to monitor and answer agents across Town, Board, Spaces, Files, Changes, and Chat. |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 41 | Tracks local Herdr, Ovis, and Claude Code panes on a board, flagging needs-input, active, quiet, or finished states to jump to a pane on click. |
| [**ChrisSku/briardr**](https://github.com/ChrisSku/briardr) | 2 | Steers Herdr, Claude Code, and Codex agents in a PWA with live terminal peeking, file/PDF views, Git diff comments, dev Preview, and Web Push. |
| [**ezjones/repodash**](https://github.com/ezjones/repodash) | 0 | Shows all git repositories as live cards with status, unpushed commits, GitHub issues, and waiting agents, in the terminal or browser. Opens as its own tab in Herdr and jumps into a repo. |
| [**jan5o7o/hc-watchtower**](https://github.com/jan5o7o/hc-watchtower) | 0 | Runs a self-hosted Bun web board that tracks projects, worktree cards, and Pi coding agents across every machine connected to herdr-core (hc). Lets you watch runs and attach to live terminals from a desktop or phone browser. |

### Phone web dashboards and chat apps

*18 projects. Phone-friendly web dashboards, chat UIs, and control pads for monitoring Herdr agents and replying to prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,734 | Tracks Claude Code, Codex, and OpenCode in an installable PWA with push alerts, tappable prompts, git diffs, and WalkyTalky messaging. |
| [**luiscleto/shepherdr**](https://github.com/luiscleto/shepherdr) | 26 | Monitors Herdr TUI and desktop spaces by status, opens real terminals, and previews, downloads, or deletes files via shepherdr share. |
| [**lntvan166/paddock**](https://github.com/lntvan166/paddock) | 8 | Triages Herdr agents as needs-you, working, or idle in a PWA with slash autocomplete, push or Telegram alerts, and HTML, PDF, or image viewing. |
| [**arcnessai/arcdr**](https://github.com/arcnessai/arcdr) | 5 | Mirrors Herdr's sidebar tree, stage colors, spaces, tabs, and Claude Code mod annotations in a PWA with QR pairing and tap-to-answer replies. |
| [**AnnasCookies/bordr**](https://github.com/AnnasCookies/bordr) | 5 | Renders 7 harnesses in a push PWA as split-pane terminals or chat with folded tool calls and VS Code highlighting, pinning blocked agents. |
| [**sroberts/tally**](https://github.com/sroberts/tally) | 1 | Presents Herdr TUI and desktop agents as a home-screen control pad with lit approval keys for Claude Code from a background login service. |
| [**fangwangme/Pigeon**](https://github.com/fangwangme/Pigeon) | 1 | Puts Herdr agents on your phone as a web app for Claude Code, Codex, OpenCode, Antigravity, and pi. Shows which agent is working or waiting, reads transcripts, answers prompts, and queues messages. |
| [**ashrodan/herdr-monitor**](https://github.com/ashrodan/herdr-monitor) | 1 | Serves a phone-first web app that lists Herdr agents by state, renders Claude Code, omp, and pi chats, and lets you answer agent questions. Sends push notifications as a PWA and shows open pull requests per space. |
| [**spacecodee/spacee-herdr-bridge**](https://github.com/spacecodee/spacee-herdr-bridge) | 1 | Serves a Go WebSocket bridge and embedded mobile PWA over Tailscale to access herdr-core terminals and coding agents from a phone. Supports Claude Code, Codex, OpenCode, and Pi chat transcripts, permission prompts, git diffs, image attachments, and Web Push alerts. |
| [**spacecodee/spacee-herdr-frontend**](https://github.com/spacecodee/spacee-herdr-frontend) | 1 | Provides the Angular and xterm.js installable phone PWA served by spacee-herdr-bridge for interacting with herdr-core terminals and coding agents. Renders Claude Code, Pi, Codex, and OpenCode sessions as chats with approval buttons, git diff views, and a touch terminal. |
| [**Lapis0875/herdr-relay**](https://github.com/Lapis0875/herdr-relay) | 0 | Runs Herdr app layouts and mods on a Mac and streams them over Tailscale to a PWA on an iPad, iPhone, or Android device. Lets you switch views, run mod commands, type into terminals, and get push notifications when an agent finishes. |
| [**baessu/herdr-chat**](https://github.com/baessu/herdr-chat) | 0 | Serves a Tailscale-only web app from your Mac that renders local and connected herdr-core (hc) terminals for Claude Code, Codex, OpenCode, and Antigravity as phone-friendly chat threads. Supports one-tap prompt approvals, permission-mode switching, file uploads, web push alerts, and optional browser tab viewing. |
| [**danielmiralles/herdeck**](https://github.com/danielmiralles/herdeck) | 0 | Turns a tablet or phone into a Stream Deck-style PWA showing live agent tiles across Herdr TUI and herdr-app hosts over local or SSH-tunneled sockets. Lets users filter by space, inspect output, send replies in Herdr TUI, and tap any tile to focus its terminal. |
| [**jaygz316/termix-plugin-herdr**](https://github.com/jaygz316/termix-plugin-herdr) | 0 | Adds a Termix SSH plugin for driving herdr-core (hc) and Herdr TUI sessions from desktop or mobile browsers. Converts touch gestures into mouse input and adds a mobile key bar plus a workspace, tab, pane, and agent navigator. |
| [**StefMVP/herdr-mobile**](https://github.com/StefMVP/herdr-mobile) | 0 | Serves a Tailscale-only mobile web app for herdr-core (hc) and the Herdr app with a status-grouped agent inbox, live xterm.js terminals, and mobile input and dictation controls. Also browses HTML, Markdown, PDF, and image report folders and supports creating or closing spaces via herdr-app. |
| [**syxc/alma-herdr-web**](https://github.com/syxc/alma-herdr-web) | 0 | Provides a mobile web terminal client for both herdr-core and Herdr TUI with status-grouped agent lists, live output, key controls, and phone-friendly wrapping modes. Connects directly to a local Node agent or over an end-to-end encrypted Alma relay via QR code. |
| [**VespeneLabs/herdr-pwa**](https://github.com/VespeneLabs/herdr-pwa) | 0 | Streams live herdr-core (hc) agent status and terminal screens to an installable phone web app over LAN or Tailscale. Lets you read output, reply, tap prompt keys, stop agents, and receive Web Push notifications without cloud relays or accounts. |
| [**NishanthShankar/herdr-pages-web**](https://github.com/NishanthShankar/herdr-pages-web) | 0 | Serves Herdr Pages projects to a phone as a Home Screen web app from a small Bun server on your Mac, reachable only over Tailscale. Swipes between project pages, opens live xterm.js terminals with a reply bar and shortcut keys, and sends push notifications when a bot finishes or waits on you. |

### Self-hosted web terminals and session sharing

*6 projects. Self-hosted web terminals and mobile relays share and control Herdr and herdr-core sessions remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 395 | Relays multi-machine Herdr, herdr-core, herdr-app, and OpenCode agents to a phone web app via WebRTC, Cloudflare Tunnel, or Tailscale. |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 75 | Streams Herdr, herdr-core, Claude Code, Codex, OpenCode, and GitHub Copilot to a desktop/mobile PWA with a TUI plugin to open and share panes. |
| [**afloury/wherdr**](https://github.com/afloury/wherdr) | 20 | Connects to herdr-core via HC_SOCKET for live terminals, transcripts, one-tap replies, project boards, autopilot workflows, and Web Push. |
| [**nick1udwig/libertty**](https://github.com/nick1udwig/libertty) | 1 | Runs a native-PTY mobile terminal on Linux and Apple Silicon macOS with shell-aware dictation repair, Herdr control, and completion alerts. |
| [**baphuongna/herdgate**](https://github.com/baphuongna/herdgate) | 0 | Relays Herdr TUI and herdr-core sessions to browsers, a phone PWA, and Herdr Mobile over outbound WebSockets and SSH with Noise end-to-end encryption. Includes device pairing, opt-in push wake notifications, a Herdr TUI plugin, and a Herdr app mod. |
| [**jtsang4/herdr-share**](https://github.com/jtsang4/herdr-share) | 0 | Shares a live herdr-core or Herdr app terminal session through a self-hosted relay using end-to-end encrypted browser links without resizing your terminal. Lets you toggle viewers between view-only and interactive typing from a Cmd+Shift+S Herdr app dialog, the CLI, or a bundled agent skill. |

### Hardware controllers, wearables and desk displays

*7 projects. Monitor and steer Herdr agents from desk displays, mice, game controllers, and wearables.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | Renders cross-host Herdr states, heatmaps, and Claude/Codex usage limits on a Wi-Fi ESP32-S3 3.5" touch panel with tap-to-open bell alerts. |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Steers Herdr sessions from MX Master 4 (no Logi Options+) and ~60 mice via a macOS radial wheel with haptic alerts to jump or answer prompts. |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 5 | Navigates Herdr panes and approves prompts via Bluetooth DualShock 4 with rumble, orange lightbar alerts, and local whisper.cpp voice input. |
| [**gabrielmarcano/agent-watch**](https://github.com/gabrielmarcano/agent-watch) | 1 | Routes Claude Code, OpenCode, and Antigravity prompts over a no-open-port WSS relay to Wear OS, Android, and macOS to allow, deny, or reply. |
| [**reeeeeee-dev/even-herdr**](https://github.com/reeeeeee-dev/even-herdr) | 1 | Streams active herdr-core agent screens to Even Realities G2 smart glasses over the Even app API and sends voice, tap, and yes/no ring responses back to their terminals. Includes a Herdr app settings dialog and sidebar row for starting the bridge and generating pairing QR codes on macOS. |
| [**matmolni/herdr-deck**](https://github.com/matmolni/herdr-deck) | 0 | Displays Herdr coding agents on Elgato Stream Deck keys using herdr-core (hc) and the Herdr app, color-coded by permission, error, working, subagent, and unread states. Pressing a key jumps to that agent, and a summary key tracks counts and jumps to the most urgent worker. |
| [**tkhwang/tkhwang-ulanzi-herdr-deck**](https://github.com/tkhwang/tkhwang-ulanzi-herdr-deck) | 0 | Maps Herdr desktop app coding agents onto Ulanzi D200 keys with status colors, agent badges, and focused-agent prompts on the deck's wide LCD. Lets you focus any agent, jump to the next waiting session, and approve or deny permission prompts directly from hardware keys. |

### Desktop pets and game-world agent viewers

*4 projects. Animate live Herdr agents as desktop pets, terminal pixel monsters, and 2D/3D village worlds.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Animates live Herdr, Claude Code, Codex, and 4 other agent sessions as 2D Pet Street citizens with Three.js 3D and optional Godot worlds. |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Renders 16 click-through macOS pets across 5 Herdr states, running to your pointer with ! when blocked and celebrating done with ✓. |
| [**fabandrade88/tamagoxtix · herdr**](https://github.com/fabandrade88/tamagoxtix/tree/main/herdr) | 4 | Draws a procedural terminal pixel monster across 91 work, 77 idle, and 36 cheer scenes with git/repo status, token popups, and 12 palettes. |
| [**jsyrovy/buddr**](https://github.com/jsyrovy/buddr) | 1 | Shows a pixel-art macOS desktop buddy (sheep, corgi, dino, UFO, and more) that animates live blocked, done, working, and idle agent states across local and remote Herdr, herdr-core, and Rex sessions. Includes a menu-bar list of agents grouped by machine and workspace. |

### Agent sandboxes, microVMs and remote hosts

*7 projects. Run and isolate Herdr agents in local containers, cloud sandboxes, and remote server images.*

| Project | Stars | What it does |
|---|--:|---|
| [**feroult/swarmbox**](https://github.com/feroult/swarmbox) | 8 | Isolates 4 agents in rootless Podman on Linux, WSL2, or macOS with sb/wt-* worktrees, herdr-core, :7681 Web Studio, SSH, and Whisper voice. |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Copies a Herdr worktree to a Prized cloud sandbox, runs Claude Code or Codex in tmux, auto-pauses on pane close, and pulls edits via git apply. |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provisions sandboxes across 10 cloud providers (Daytona, E2B, Modal) via a TypeScript SDK and CLI with Tailscale SSH and OSC 7501 for Herdr. |
| [**progamesigner/sleipnir**](https://github.com/progamesigner/sleipnir) | 1 | Bundles herdr, herdr-core, Moshi, code-tunnel, and 3 agents in a non-root Ubuntu s6-overlay Docker/K8s image with Tailscale and GPG unlock. |
| [**jeremyhiggs/agent-sandbox**](https://github.com/jeremyhiggs/agent-sandbox) | 0 | Creates persistent Linux sandboxes on Apple Silicon Macs using Apple's container runtime for running Codex, Claude Code, OpenCode, or shells with selective Git worktree mounts. Bundles herdr-core (hc) inside each image and opens sandboxed agents in their own Herdr space. |
| [**leszek-niewiadomski/herdr-openshell**](https://github.com/leszek-niewiadomski/herdr-openshell) | 0 | Runs Herdr worktrees or spaces inside isolated NVIDIA OpenShell microVM sandboxes with per-space credential boundaries. Syncs repositories into and out of each VM with git bundles instead of mounting host directories. |
| [**SkippySteve/glovecell**](https://github.com/SkippySteve/glovecell) | 0 | Runs isolated per-repository coding-agent sandboxes on Kubernetes Agent Sandbox with gVisor, Cilium, and credential-injecting egress proxies, alongside an optional herdr-core (hc) worker and in-cluster hub integration. Exposes a herdr-via pipe command for hc machine add so the Herdr desktop and mobile apps connect directly to worker sessions. |

### Keep-awake and sleep control helpers

*9 projects. Herdr plugins and app mods that prevent system or display sleep via agent watchers, toggles, timers, or schedules.*

| Project | Stars | What it does |
|---|--:|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 2 | Prevents macOS idle sleep via caffeinate -i in zsh for Herdr TUI and app, offering On, Agent, Off, and Schedule modes via panel, badge, or CLI. |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Places a 76px tab-bar button blocking display/idle sleep via caffeinate -d -i, gnome-session-inhibit, or systemd-inhibit until clicked or quit. |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Runs PID-watched caffeinate in Agent (30s linger), Timer, On/Off, and AC modes, adding pmset closed-lid mode with thermal and battery cutoffs. |
| [**amuif/herdr-keep-awake**](https://github.com/amuif/herdr-keep-awake) | 0 | Blocks sleep on macOS, Linux, and Windows without external dependencies via a status-bar dropdown with Always, When agents run, and Off modes. |
| [**dominikwozniak/herdr-keep-awake**](https://github.com/dominikwozniak/herdr-keep-awake) | 0 | Adds a tab-bar toggle to the Herdr app on macOS that runs caffeinate through herdr-core (hc) to keep the display and Mac awake while coding agents work. Remembers the toggle across restarts and cleans up automatically when Herdr quits or crashes. |
| [**murtuzaalisurti/herdr-keep-awake**](https://github.com/murtuzaalisurti/herdr-keep-awake) | 0 | Keeps a Windows PC awake while any Herdr agent is working and lets it sleep normally once agents finish or wait for input. Runs a PowerShell watcher in herdr-core toggled from the Herdr app command palette, with an optional start-at-login switch. |
| [**Umupa/herdr-better-awake**](https://github.com/Umupa/herdr-better-awake) | 0 | Adds a 32px status-bar cup blocking system or display+system sleep via caffeinate, systemd-inhibit, or PowerShell in click, agent, or 24h modes. |
| [**giagara/herdr-mods**](https://github.com/giagara/herdr-mods) | 0 | Adds a coffee-cup button to the Herdr app status bar that keeps a Mac awake with caffeinate while long coding-agent runs finish. Clicking the toggle again restores normal system and display sleep settings. |
| [**reeeeeee-dev/herdr-espresso-switch**](https://github.com/reeeeeee-dev/herdr-espresso-switch) | 0 | Adds a one-click Espresso and caffeinate switch to the top of the Herdr app sidebar to keep macOS and its display awake while agents work. |

### Prompt helpers, auto-approvers and credential dialogs

*7 projects. Helpers that save prompt templates, sync instruction files, auto-approve permissions, and hand off interactive prompts.*

| Project | Stars | What it does |
|---|--:|---|
| [**aryrabelo/gar**](https://github.com/aryrabelo/gar) | 2 | Delegates sudo, ssh, and interactive commands to a human PTY, returning JSON output and exit codes via Herdr gar-run dialogs and hc send. |
| [**EMRahman/herdr-prompts**](https://github.com/EMRahman/herdr-prompts) | 1 | Adds a Herdr sidebar mod backed by shared.json to paste saved prompts for review, submit with hc send, and reorder entries by drag-and-drop. |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 1 | Syncs ~/.herdr-md/herdr.md across Claude Code, Codex, Gemini, and Grok from a Herdr editor panel with OS file locking and marked blocks. |
| [**moonquddus/cruise-ctrl**](https://github.com/moonquddus/cruise-ctrl) | 0 | Auto-approves Claude Code '❯ 1. Yes' permission prompts with keyboard passthrough as an expect wrapper, Herdr TUI plugin, and desktop app mod. |
| [**iyk2h/herdr-approvals**](https://github.com/iyk2h/herdr-approvals) | 0 | Monitors local Codex permission requests in a Herdr app panel or compact bar and sends numbered replies manually or after a configurable per-agent countdown. Includes a backup-safe Python installer and a test suite. |
| [**mazemaker/herdr-secret**](https://github.com/mazemaker/herdr-secret) | 0 | Opens a popup or Herdr app dialog when a coding agent requests credentials, saving values directly to the OS credential store without exposing them in the chat transcript. Works across macOS, Linux, and Windows and includes a CLI and agent setup helpers. |
| [**akarineren/herdr-autoyes**](https://github.com/akarineren/herdr-autoyes) | 0 | Auto-approves routine Claude Code and Codex permission prompts across local and SSH-connected herdr-core machines while holding commands that match a configurable regex blocklist. Adds a Herdr app panel with per-agent switches and a live log of approved, held, and skipped prompts. |

### Pane utilities, simulators and service monitors

*4 projects. Run simulators, cluster job monitors, and audio or service utilities directly inside Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays MP3/AAC radio in Rust without ffplay or mpv, with a 6-mode FFT visualizer, Signal View, and Herdr 0.7+ Agent Planets view. |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm/PBS clusters over SSH every 20s with a split-pane job table, log/GPU/action side panel, and $scheduler/$slurm sidebar tokens. |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds an iOS Simulator split pane without Simulator.app, forwarding input and exposing a herdr-ios agent CLI to build, launch, and read logs. |
| [**thefahien/herdeck**](https://github.com/thefahien/herdeck) | 1 | Turns commands, processes, health checks, JSON APIs, and Prometheus queries into live tabs in a Herdr pane, declared in a TOML file. Also ships a native Herdr app mod that shows the same dashboards. |

### Nix flakes and system modules

*4 projects. Nix flakes, overlays, Home Manager, and NixOS modules that package, install, and configure Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,350 | Installs daily-updated Herdr app, herdr-core, and TUI alongside Claude Code, Codex, and Amp on macOS and Linux via Nix packages and a devshell. |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Builds herdr-app from source without telemetry or self-update, compiles static musl hc on Linux, and validates 211 TUI settings at build time. |
| [**rodeyseijkens/herdr-app-nix**](https://github.com/rodeyseijkens/herdr-app-nix) | 1 | Wraps prebuilt Linux x86-64/ARM64 herdr-app releases with hc on PATH, updates every 6h via GitHub Actions, and enables Vulkan and EGL on NixOS. |
| [**jpe-nix/nix-herdr**](https://github.com/jpe-nix/nix-herdr) | 0 | Provides Nix flakes and Home Manager, NixOS, and nix-darwin modules for installing and configuring herdr-core (hc), Herdr TUI, Sheprd, Collie, and agent integrations declaratively. |

### Environment setups, shell tools and plugin directories

*6 projects. Workspace environment installers, shell helpers, and browsable plugin directories for Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | Indexes 981 herdr-plugin GitHub repos every 6 hours into a 19-category browsable directory, with PR overrides in data/overrides.json. |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Maps each git branch to a gwq worktree, Herdr workspace, and Claude Code agent, with a ghq branch-blocking hook and zsh gwt helper. |
| [**spfr/tuidev**](https://github.com/spfr/tuidev) | 3 | Installs a Starship/tmux setup with an optional Herdr SSH pack, agents session monitor, and sbx file sandbox for Claude Code and Codex. |
| [**TH571/herdr-project-toolkit**](https://github.com/TH571/herdr-project-toolkit) | 1 | Splits work from machine-partitioned stores, creates/trashes Herdr app spaces, and syncs skills, AGENTS.md, and Claude Code permissions. |
| [**mkelk/skills**](https://github.com/mkelk/skills) | 0 | Provides the herdr-reload skill and Python CLI to restart stale idle Claude Code sessions onto the newest installed claude binary across local and remote herdr-core (hc) or Herdr TUI terminals. Preserves conversations via claude --resume and leaves busy sessions untouched. |
| [**Leoglez10/herdr-zsh-autosuggestions**](https://github.com/Leoglez10/herdr-zsh-autosuggestions) | 0 | Adds local zsh history and literal-path autosuggestions inside local herdr-core (HC_TERMINAL_ID) interactive shells without modifying the Herdr app. Fetches and SHA-256-verifies zsh-autosuggestions, installs cleanly into .zshrc, and leaves existing setups untouched. |

### Client SDKs and mod or layout starter templates

*4 projects. Client SDKs for the herdr-core JSON-RPC socket and starter templates for building Herdr layouts and app mods.*

| Project | Stars | What it does |
|---|--:|---|
| [**marcelomendoncasoares/hc_client**](https://github.com/marcelomendoncasoares/hc_client) | 0 | Connects Dart apps to herdr-core via typed hc JSON-RPC calls, a 15s-heartbeat HcGateway mirror, attach streams, and FakeHcCore test fakes. |
| [**oleg-koval/herdr-layout-starter**](https://github.com/oleg-koval/herdr-layout-starter) | 0 | Scaffolds starter-layout.json with a 220px sidebar, Spaces, Agents, and shipped work tabs, plus HERDR_APP_HOME staging, Charter, and Gitleaks. |
| [**oleg-koval/herdr-mod-starter**](https://github.com/oleg-koval/herdr-mod-starter) | 0 | Scaffolds an agent-status starter-panel mod (main.js, mod.json, domain/summary.js) with HERDR_APP_HOME staging, check:herdr, and Gitleaks. |
| [**stateforge-labs/herdr-sdk**](https://github.com/stateforge-labs/herdr-sdk) | 0 | Provides a zero-dependency TypeScript client for Bun and Node covering both the herdr-core (hc) socket via its /core entry point and the Herdr socket API, with read-only, admin, Effect error, schema, and test-kit exports. Includes the herdr-drift schema checker and herdr-skill installer. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
