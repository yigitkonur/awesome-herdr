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

---

## 6. Apps, clients and installation

*158 projects. Desktop, mobile and web clients, companion apps and installers for herdr-core.*

### Native macOS terminal clients

*6 projects. Native macOS apps that open Herdr and herdr-core terminal sessions with attention tracking and host switching.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 110 | Opens local and SSH-hosted Herdr TUI, tmux, and Zellij sessions in a native macOS terminal with worktree creation. |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 59 | Runs a macOS-native terminal multiplexer on top of herdr-core (hc) combining Ghostty terminal panels, an in-app browser, and Markdown viewers in spatial workspaces. Exposes a c11 hc CLI adapter and agent skills so coding agents can inspect and message panes. |
| [**rarce/wooloo**](https://github.com/rarce/wooloo) | 14 | Connects a native macOS client to Herdr sessions with terminals, file browsing, editing, and Git tools. |
| [**contursofran/contr**](https://github.com/contursofran/contr) | 2 | Provides a native macOS client for herdr-core built in Go and MyGo with a project and agent-hierarchy sidebar. Collects blocked prompts and questions in a top notch while showing a worktree file tree and Claude or Codex plan usage. |
| [**PerIPan/herdr-core-GUI**](https://github.com/PerIPan/herdr-core-GUI) | 0 | Adds a Ghostty and tmux frontend for herdr-core on macOS with a project sidebar, tab bar, live agent status indicators, a Needs-you queue, and right-click menus. Supports multi-host hc servers, per-account Claude 5-hour usage lines, dev server links, drag-and-drop file uploads, and split-right child shells. |
| [**nomyfan/mux**](https://github.com/nomyfan/mux) | 0 | Provides a native macOS GUI client for herdr-core (hc) built with Go, MyGo, and libghostty-vt. Ships a bundled mux skill so agents inside panes can discover their workspace, tab, and surrounding panes. |

### Herdr app forks and custom builds

*5 projects. Downstream forks and patched distributions of the Herdr desktop app with custom mods, builds or defaults.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**NakiriYuuzu/Yuzora**](https://github.com/NakiriYuuzu/Yuzora) | 8 | Runs persistent herdr-core agent sessions alongside an editor, Git tools, and remote connections in a native macOS or Windows workspace built on herdr-app. |
| [**ruchira-edirisinghe/zendr**](https://github.com/ruchira-edirisinghe/zendr) | 3 | Packages a downstream desktop app, core daemon, and terminal UI derived from Herdr with native Windows x64 and ARM64 builds plus macOS ARM64 support. Adds custom notification controls, agent status summaries, and a built-in code reviewer alongside Herdr-compatible mods and layouts. |
| [**obqyuxi/herdr-universal-preview**](https://github.com/obqyuxi/herdr-universal-preview) | 1 | Builds a patched macOS Apple Silicon Herdr app distribution (DD-up) that adds a nativeView mod API for in-window PDF, Office, image, and media previews alongside an embedded Chromium side browser. Bundles the files-plus, browser, and tabs-plus mods, the dd-up layout, and a HarmonyOS companion bridge. |
| [**nirmitpatel9714-hue/Bubble**](https://github.com/nirmitpatel9714-hue/Bubble) | 0 | Runs a GPUI desktop terminal and coding-agent client forked from herdr-app on top of herdr-core (hc), supporting all Herdr app layouts and mods. Ports Bubble's bundled code editor, Git, AI chat, preview, diagnostics, tiled tabs, and webhook features. |
| [**ryg40/tenant-herdr**](https://github.com/ryg40/tenant-herdr) | 0 | Maintains a telemetry-free, build-from-source fork of the Herdr desktop app with opt-in release downloads via HERDR_RELEASES_URL. Bundles two local layouts and a suite of custom mods for owner task rails, agent timelines, artifacts, an embedded browser, and quota meters. |

### Desktop agent-team and chat apps

*5 projects. Desktop clients that show Herdr agent conversations, queues and team task boards.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 75 | Shows agent conversations in a native macOS app or Herdr app layout and lets users answer prompts. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Dispatches coding agents from a native macOS and Linux Kanban board and runs them in persistent herdr-core terminals. Supports per-card Git worktrees, YAML workflows, and inline diff review. |
| [**captjt/wheelhouse**](https://github.com/captjt/wheelhouse) | 3 | Tracks Claude Code, Codex, Antigravity, and Pi sessions across Herdr and Rex as signed dockets in a macOS SwiftUI app and mobile web UI. Includes an attention inbox, phone chat, blind pull-request reviews, Linear-triggered build runs, and annotated image prompts. |
| [**adari-app/adari**](https://github.com/adari-app/adari) | 1 | Provides an open-source Apple Silicon macOS desktop app with a Ghostty terminal and native Chat view for Claude Code, Codex, and Antigravity CLI sessions across local and SSH-connected Herdr hosts. Includes interactive question cards, model and effort selectors, and built-in herdr-core backend support. |
| [**fermat0118/TACT**](https://github.com/fermat0118/TACT) | 0 | Directs a Claude Code supervisor and subagent team across Codex, Gemini, Antigravity, Ollama, and OpenCode inside herdr-core (hc) terminals from a Windows desktop app. Displays live agent progress, supports drag-and-drop file or video inputs, and presents one-click approval cards in Japanese. |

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
| [**lukeed/rodeo**](https://github.com/lukeed/rodeo) | 15 | Provides a Rust terminal UI client for herdr-core on Linux and macOS using Herdr TUI keybindings and styling. Shares spaces, tabs, and split panes live with the Herdr app while supporting remote machines, worktrees, popups, copy mode, and Kitty graphics. |
| [**moonframehq/moonmux**](https://github.com/moonframehq/moonmux) | 7 | Runs a native Rust and GPUI desktop client on macOS, Linux, and Windows that keeps terminal and coding-agent sessions persistent in herdr-core or tmux. Provides spaces, split panes, an attention-grouped agents sidebar, Files and Changes panels, and live Luau customization. |
| [**Gudals0320/atrium**](https://github.com/Gudals0320/atrium) | 6 | Shows live herdr-core agent terminals and repository states on a Windows infinite canvas. |
| [**Krishnapthm/canopy**](https://github.com/Krishnapthm/canopy) | 4 | Puts coding agents, persistent herdr-core terminals, a browser, and an iOS simulator on a Figma-like canvas for macOS and Linux. Connects agents to browsers and simulators, surfaces waiting agents, and keeps sessions running when the window closes. |
| [**contursofran/contr-rune**](https://github.com/contursofran/contr-rune) | 0 | Experiments with a GPU-rendered Rust UI client built on Rune for projects, tabs, split terminals, file diffs, and herdr-core agent rows. Integrates contr session hooks while omitting features such as text selection and interactive split actions. |
| [**BTL00/hc-tui**](https://github.com/BTL00/hc-tui) | 0 | Runs an unofficial Rust terminal UI for herdr-core (hc) on Windows, Linux, and macOS that shares live workspaces, tabs, and split layouts with the Herdr desktop and mobile apps. Supports multi-machine SSH or Tailscale trees, predictive echo, Herdr TUI keybindings, and verbatim code-block copying from Claude transcripts. |

### Desktop tray and Linux bar widgets

*4 projects. Status-bar, system-tray and always-on-top desktop widgets that surface Herdr agent states and jump to panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Runs herdr servers in the Omarchy bar, with every agent inside them, and a click that lands you on the one you picked. |
| [**shu-go/hcagents**](https://github.com/shu-go/hcagents) | 0 | Shows a frameless, always-on-top desktop and system-tray window listing every herdr-app and herdr-core (hc) agent grouped by status with collapsible subagent trees. Clicking a row switches Herdr to that agent's space and tab, with pin controls, auto-hide, and custom CSS theming. |
| [**jmmaranan/omarchy-herdr-core**](https://github.com/jmmaranan/omarchy-herdr-core) | 0 | Adds an Omarchy shell bar widget that monitors live coding agents and persistent terminals from herdr-core (hc) and the Herdr app. Supports status filtering, attention badges, and one-click jumping to any space, tab, or pane in Hyprland. |
| [**Mor-dev/herdr-agent-monitor**](https://github.com/Mor-dev/herdr-agent-monitor) | 0 | Shows live Herdr TUI and Herdr app agent states in a DankMaterialShell bar widget and focuses an agent on click. |

### iPhone and iPad clients

*9 projects. Native iOS and iPadOS apps that connect to Herdr agents over SSH, Mosh or USB.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 958 | Supervises Herdr agents from an iOS console with SSH terminals, QR pairing, and push notifications. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 161 | Connects mobile devices to Herdr as an agent-native SSH client designed specifically for multiplexer workflows. |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Connects an iPhone or iPad to herdr-core over SSH to inspect agent status, answer prompts and use terminals. |
| [**cunderw/driverr**](https://github.com/cunderw/driverr) | 10 | Connects iPhone and iPad to Herdr TUI or herdr-core over SSH to view agents, answer prompts and use terminals. |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 9 | Connects an iPhone or iPad to Herdr TUI or herdr-core over SSH to browse agents and send terminal input. |
| [**forsakesoul/palmhelm**](https://github.com/forsakesoul/palmhelm) | 2 | Syncs coding-agent conversations running in Herdr panes to an iPhone and Mac companion app for reading replies, queuing prompts, and handling approvals over LAN or Tailscale. Hosts releases, a privacy policy, and an MIT-licensed handoff skill. |
| [**waycar/waycar-app**](https://github.com/waycar/waycar-app) | 2 | Connects iPhone and iPad users to Herdr, herdr-core, tmux, and Zellij coding agents over SSH and Mosh in a native SwiftUI app. Displays a status-sorted agent console, live terminals, chat view with approval cards, voice dictation, and AI quota gauges. |
| [**thorsten/Kelpie**](https://github.com/thorsten/Kelpie) | 2 | Controls Herdr spaces from an iPad or iPhone over a USB cable alongside a macOS menu-bar app and desktop widget. Shows space states with color-coded buttons, starts or stops agents, and sends alerts when a space needs attention. |
| [**Moolan-d/yochi**](https://github.com/Moolan-d/yochi) | 1 | Monitors and steers Claude Code, Codex, and Pi sessions managed by herdr-core (hc) from an iPhone SwiftUI app over Tailscale or a self-hosted Cloudflare relay. Renders conversations, permission prompts, Git diffs, and interactive Ghostty terminals with Bark push notifications. |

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

*9 projects. Mobile clients and host relays supporting both iOS and Android alongside desktop or web views.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**nwverse/persona**](https://github.com/nwverse/persona) | 477 | Monitors and drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI sessions across Herdr TUI and Herdr app hosts from iPhone, iPad, Android, Mac, Apple Watch, Vision Pro, and web clients. Supports live progress tracking, prompt approvals, and cross-device handoffs. |
| [**Crosery/herdr-pocket**](https://github.com/Crosery/herdr-pocket) | 9 | Connects Herdr terminals and coding agents across macOS, Windows, and Linux to iOS, Android, HarmonyOS NEXT, desktop, and web clients through a host daemon and self-hosted relay. Supports encrypted peer-to-peer links, worktree isolation, terminal previews, and real-time voice control. |
| [**juanibiapina/herdr-mobile**](https://github.com/juanibiapina/herdr-mobile) | 3 | Lets an Android or iOS app watch, start and talk to coding agents on all your machines over SSH by running herdr-core connect there. Needs no server or relay on the machines. |
| [**0xharkirat/herdr_mobile**](https://github.com/0xharkirat/herdr_mobile) | 0 | Monitors herdr-core agents from iOS and Android over SSH using hc connect, listing blocked agents first so you can read screens and reply from your phone. Includes a Herdr app Phone mod for one-time QR code pairing over local Wi-Fi or Tailscale. |
| [**0xroylee/herdr-mobile-app**](https://github.com/0xroylee/herdr-mobile-app) | 0 | Provides an Expo mobile and web client paired with a Bun bridge to monitor and interact with herdr-core and Herdr app agents. Connects over Tailscale Serve or a Noise-protected Cloudflare Tunnel with QR-code device pairing. |
| [**FaintGhost/herdr-nsgo**](https://github.com/FaintGhost/herdr-nsgo) | 0 | Monitors and drives Claude Code, Codex, Antigravity, Pi, and OMP sessions across herdr-core hosts from a pure Go and NSGo client for Android, iOS, macOS, Linux, and Windows. Combines a structured chat view with an interactive VT terminal, multi-host CorePool approvals, file and Git diff browsing, and voice dictation. |
| [**nyx-rattapoom/herdr-mobile-client**](https://github.com/nyx-rattapoom/herdr-mobile-client) | 0 | Connects Android and iOS devices to Herdr TUI and herdr-core (hc connect) hosts over direct SSH with multi-hop jump-host support and pinned host keys. Streams live terminal output, sends agent prompts, and delivers background completion alerts. |
| [**yudelsuarez/Remote-Shell**](https://github.com/yudelsuarez/Remote-Shell) | 0 | Connects iPhone and Android devices over SSH to machines running herdr-core (hc) to monitor and drive coding agents. Displays pane layout maps, interactive terminals with inline images, live voice dictation, and spoken reply playback. |
| [**zog-tech/herdling**](https://github.com/zog-tech/herdling) | 0 | Monitors and steers Claude Code, Codex, Pi, OpenCode, omp, and Gemini CLI agents running under herdr-core from an iOS and Android app over SSH. Pairs with a Rust companion daemon (herdlingd) to provide a status-grouped board, chat view, live terminal, and notifications. |

### macOS menu bar agent trackers

*8 projects. Lightweight macOS menu bar apps that surface Herdr agent states and jump to blocked panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Monitors Herdr TUI and herdr-core agents from the macOS menu bar and opens their sessions. |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Adds a macOS menu bar app that shows which Herdr agents are blocked, working, or finished, and opens an agent in Herdr with a click. |
| [**akiarostami/herdbar**](https://github.com/akiarostami/herdbar) | 1 | Tracks Claude Code agents in the macOS menu bar by reading herdr-core events, grouping sessions into Needs you, Working, Done, and Idle with live counts. Displays custom banners or macOS notifications with the last message and jumps straight to the agent's space and tab in the Herdr app. |
| [**olohmann/herdr-core-bar**](https://github.com/olohmann/herdr-core-bar) | 1 | Tracks blocked, finished, and working coding agents across local and remote herdr-core (hc) machines from a native macOS menu bar app. Shares read state with the Herdr app, sends notifications, shows GitHub Copilot credit usage, and focuses an agent's Herdr pane in one click. |
| [**alex-devdone/raycast-herdr-status-bar**](https://github.com/alex-devdone/raycast-herdr-status-bar) | 0 | Shows Herdr agent states, token use, and session duration in the Raycast menu bar. |
| [**nedzib/herdr-corner**](https://github.com/nedzib/herdr-corner) | 0 | Monitors herdr-core coding agents from the macOS menu bar with a color-coded status dot and agent count. Opens a popover listing each agent's task, project, state, and recent terminal output with quick copy and folder actions. |
| [**koszcz/flip**](https://github.com/koszcz/flip) | 0 | Replaces Command+Tab on macOS with a filterable window switcher in the menu bar that queries herdr-core (hc) to show blocked, done, or working agent status per Herdr window. Supports pinning and launching named Herdr app instances. |
| [**reeeeeee-dev/herdr-menubar**](https://github.com/reeeeeee-dev/herdr-menubar) | 0 | Monitors Herdr app and herdr-core agents from a native macOS menu bar item with working and blocked counts. Lists spaces and agents to jump straight to a pane, opens new tabs, and starts or stops herdr-core. |

### macOS notch panels and floating widgets

*6 projects. MacBook notch and floating desktop overlays for watching and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked Claude Code, OpenCode, Codex CLI, Pi, and Convoy sessions in a native macOS notch drop or pill. Focuses the exact Herdr pane via Herdr's CLI with one click alongside Ghostty, iTerm2, tmux, and Orca. |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Shows agent activity and lets users answer prompts from a macOS notch or menu-bar panel. |
| [**Hariketsu/herdr-perch**](https://github.com/Hariketsu/herdr-perch) | 0 | Shows Herdr agents in the MacBook notch, colored by the most urgent one, with a hover list grouped by Needs you, Done, Working, and Idle. Click a row to focus the agent's pane. |
| [**cagriy/herdr-notch-releases**](https://github.com/cagriy/herdr-notch-releases) | 0 | Distributes macOS Herdr Notch release downloads and its update feed. |
| [**mkdir-run-dev/herdr-status-notch**](https://github.com/mkdir-run-dev/herdr-status-notch) | 0 | Displays Herdr TUI and Herdr app workspace bottleneck chips in the macOS menu bar alongside a floating notch panel listing spaces, tabs, and active models. Clicking any chip or row brings Herdr.app or Rex forward and focuses the target workspace. |
| [**vietdv277/alfred-herdr**](https://github.com/vietdv277/alfred-herdr) | 0 | Adds an Alfred 6 workflow for macOS to list Herdr app agents by attention state, jump straight to blocked panes, and send quick replies without leaving the current app. Includes a floating live-updating panel and optional macOS notification banners. |

### Web workbenches and agent boards

*5 projects. Self-hosted browser workbenches and status boards for managing Herdr sessions across hosts.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 92 | Connects local and SSH Herdr TUI hosts to a web control plane for viewing agents, terminals, files, and changes on desktop or mobile. |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 41 | Shows agents across Herdr TUI sessions on a local browser board and jumps to panes needing attention. |
| [**ChrisSku/briardr**](https://github.com/ChrisSku/briardr) | 2 | Serves a self-hosted web app next to Herdr that lets you watch, answer and steer agents from a phone, tablet or desktop browser. Adds file, diff and preview panels and Web Push alerts. |
| [**ezjones/repodash**](https://github.com/ezjones/repodash) | 0 | Shows all git repositories as live cards with status, unpushed commits, GitHub issues, and waiting agents, in the terminal or browser. Opens as its own tab in Herdr and jumps into a repo. |
| [**jan5o7o/hc-watchtower**](https://github.com/jan5o7o/hc-watchtower) | 0 | Runs a self-hosted Bun web board that tracks projects, worktree cards, and Pi coding agents across every machine connected to herdr-core (hc). Lets you watch runs and attach to live terminals from a desktop or phone browser. |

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

### Self-hosted web terminals and session sharing

*6 projects. Browser terminal relays and encrypted session-sharing links for Herdr and herdr-core.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 395 | Combines Herdr agents from multiple machines in an installable phone web app. |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 75 | Streams Herdr TUI or herdr-core sessions to a self-hosted browser and mobile PWA, with a TUI plugin for opening and sharing panes. |
| [**afloury/wherdr**](https://github.com/afloury/wherdr) | 20 | Runs a self-hosted web client for following Herdr sessions, using terminals, and replying to agents from a browser or phone. |
| [**nick1udwig/libertty**](https://github.com/nick1udwig/libertty) | 1 | Serves a mobile web terminal over Tailscale with dictation repair and a Connect Herdr option. Lets you view and drive Herdr sessions from a phone. |
| [**baphuongna/herdgate**](https://github.com/baphuongna/herdgate) | 0 | Relays Herdr TUI and herdr-core sessions to browsers, a phone PWA, and Herdr Mobile over outbound WebSockets and SSH with Noise end-to-end encryption. Includes device pairing, opt-in push wake notifications, a Herdr TUI plugin, and a Herdr app mod. |
| [**jtsang4/herdr-share**](https://github.com/jtsang4/herdr-share) | 0 | Shares a live herdr-core or Herdr app terminal session through a self-hosted relay using end-to-end encrypted browser links without resizing your terminal. Lets you toggle viewers between view-only and interactive typing from a Cmd+Shift+S Herdr app dialog, the CLI, or a bundled agent skill. |

### Hardware controllers, wearables and desk displays

*7 projects. Physical macro decks, controllers, smartwatches, smart glasses and desk displays for monitoring and steering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | Drives an ESP32-S3 desk display that monitors live Herdr coding-agent states and alerts. |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Remaps Logitech MX Master 4 and other mouse buttons on macOS and opens a radial Herdr agent wheel around the pointer with haptic alerts. Jumps to agents and answers questions or permission prompts directly from the wheel. |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 5 | Drives the Herdr app with a DualShock 4 controller and on-device Whisper speech-to-text, pairing a macOS menu-bar HUD with an arcade sidebar panel and layout. Maps D-pad, triggers, rumble, and lightbar feedback to pane navigation, approvals, and agent status. |
| [**gabrielmarcano/agent-watch**](https://github.com/gabrielmarcano/agent-watch) | 1 | Sends coding-agent permission prompts and questions from Herdr to a Wear OS watch, phone, or macOS menu bar, where you can allow, deny, or reply. Uses a Go host bridge and a self-hosted relay with no open ports. |
| [**reeeeeee-dev/even-herdr**](https://github.com/reeeeeee-dev/even-herdr) | 1 | Streams active herdr-core agent screens to Even Realities G2 smart glasses over the Even app API and sends voice, tap, and yes/no ring responses back to their terminals. Includes a Herdr app settings dialog and sidebar row for starting the bridge and generating pairing QR codes on macOS. |
| [**matmolni/herdr-deck**](https://github.com/matmolni/herdr-deck) | 0 | Displays Herdr coding agents on Elgato Stream Deck keys using herdr-core (hc) and the Herdr app, color-coded by permission, error, working, subagent, and unread states. Pressing a key jumps to that agent, and a summary key tracks counts and jumps to the most urgent worker. |
| [**tkhwang/tkhwang-ulanzi-herdr-deck**](https://github.com/tkhwang/tkhwang-ulanzi-herdr-deck) | 0 | Maps Herdr desktop app coding agents onto Ulanzi D200 keys with status colors, agent badges, and focused-agent prompts on the deck's wide LCD. Lets you focus any agent, jump to the next waiting session, and approve or deny permission prompts directly from hardware keys. |

### Desktop pets and game-world agent viewers

*4 projects. Animated desktop pets, pixel-art offices and game worlds driven by live Herdr agent states.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Shows live Herdr agents as animated characters in a desktop village. |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Shows macOS desktop pets for Herdr TUI agents that move to your pointer when an agent is blocked. |
| [**fabandrade88/tamagoxtix · herdr**](https://github.com/fabandrade88/tamagoxtix/tree/main/herdr) | 4 | Adds a pixel-monster status display, usage charts and a powerline-style status line to Herdr TUI. |
| [**jsyrovy/buddr**](https://github.com/jsyrovy/buddr) | 1 | Shows a pixel-art macOS desktop buddy (sheep, corgi, dino, UFO, and more) that animates live blocked, done, working, and idle agent states across local and remote Herdr, herdr-core, and Rex sessions. Includes a menu-bar list of agents grouped by machine and workspace. |

### Agent sandboxes, microVMs and remote hosts

*7 projects. Local containers, microVMs, cloud sandboxes and server images that isolate and host Herdr agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**feroult/swarmbox**](https://github.com/feroult/swarmbox) | 8 | Isolates Claude Code, Antigravity, OpenCode, and Codex agents in a persistent rootless Podman container with automatic Git worktrees and live herdr-core sessions. Includes a self-hosted desktop and phone Web Studio, an SSH terminal cockpit, an optional task-routing operator, and offline Whisper voice input. |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Runs Claude Code or Codex from a Herdr worktree on a Prized sandbox or box, and pauses the sandbox when the pane closes. Needs the prized CLI and a Prized login. |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provides a TypeScript SDK and CLI for cloud sandbox providers with a --with herdr add-on that registers sandboxes as remote Herdr machines over Tailscale SSH. Emits OSC 7501 status inside herdr-core terminals and cleans up registered machines on teardown. |
| [**progamesigner/sleipnir**](https://github.com/progamesigner/sleipnir) | 1 | Builds a container image that runs herdr-core and Herdr TUI under s6 with Tailscale, Moshi, and agent CLIs, so the Herdr app can connect to a hosted agent fleet over SSH. |
| [**jeremyhiggs/agent-sandbox**](https://github.com/jeremyhiggs/agent-sandbox) | 0 | Creates persistent Linux sandboxes on Apple Silicon Macs using Apple's container runtime for running Codex, Claude Code, OpenCode, or shells with selective Git worktree mounts. Bundles herdr-core (hc) inside each image and opens sandboxed agents in their own Herdr space. |
| [**leszek-niewiadomski/herdr-openshell**](https://github.com/leszek-niewiadomski/herdr-openshell) | 0 | Runs Herdr worktrees or spaces inside isolated NVIDIA OpenShell microVM sandboxes with per-space credential boundaries. Syncs repositories into and out of each VM with git bundles instead of mounting host directories. |
| [**SkippySteve/glovecell**](https://github.com/SkippySteve/glovecell) | 0 | Runs isolated per-repository coding-agent sandboxes on Kubernetes Agent Sandbox with gVisor, Cilium, and credential-injecting egress proxies, alongside an optional herdr-core (hc) worker and in-cluster hub integration. Exposes a herdr-via pipe command for hc machine add so the Herdr desktop and mobile apps connect directly to worker sessions. |

### Keep-awake and sleep control helpers

*9 projects. Sleep-prevention toggles and watchers that keep your machine awake while Herdr agents work.*

| Project | Stars | What it does |
|---|--:|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 2 | Keeps macOS awake via caffeinate while Herdr TUI or Herdr app agents are working, on a schedule, or always on. Provides a mode-picker panel, Herdr actions, an optional tab-bar badge, and a CLI. |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Adds a toggle button to the Herdr app tab bar that prevents display and idle sleep using caffeinate on macOS and gnome-session-inhibit or systemd-inhibit on Linux. Releases its own sleep lock automatically when Herdr quits or when clicked again. |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Keeps a Mac awake from a Herdr app toolbar chip and menu with On, Agent, and Timer modes, optional display-on support, and power-adapter triggers. Includes a guarded closed-lid mode with battery, thermal, and root fail-safe cutoffs, plus English and Korean localization. |
| [**amuif/herdr-keep-awake**](https://github.com/amuif/herdr-keep-awake) | 0 | Adds a status-bar dropdown to the Herdr app that prevents sleep always, only while agents are running, or never. Works across macOS, Linux, and Windows without external dependencies. |
| [**dominikwozniak/herdr-keep-awake**](https://github.com/dominikwozniak/herdr-keep-awake) | 0 | Adds a tab-bar toggle to the Herdr app on macOS that runs caffeinate through herdr-core (hc) to keep the display and Mac awake while coding agents work. Remembers the toggle across restarts and cleans up automatically when Herdr quits or crashes. |
| [**murtuzaalisurti/herdr-keep-awake**](https://github.com/murtuzaalisurti/herdr-keep-awake) | 0 | Keeps a Windows PC awake while any Herdr agent is working and lets it sleep normally once agents finish or wait for input. Runs a PowerShell watcher in herdr-core toggled from the Herdr app command palette, with an optional start-at-login switch. |
| [**Umupa/herdr-better-awake**](https://github.com/Umupa/herdr-better-awake) | 0 | Adds a coffee-cup toggle mod to the Herdr app status bar that prevents system or display sleep until clicked again, for a set timer, or until all agents finish. Uses caffeinate on macOS, systemd-inhibit on Linux, and PowerShell on Windows. |
| [**giagara/herdr-mods**](https://github.com/giagara/herdr-mods) | 0 | Adds a coffee-cup button to the Herdr app status bar that keeps a Mac awake with caffeinate while long coding-agent runs finish. Clicking the toggle again restores normal system and display sleep settings. |
| [**reeeeeee-dev/herdr-espresso-switch**](https://github.com/reeeeeee-dev/herdr-espresso-switch) | 0 | Adds a one-click Espresso and caffeinate switch to the top of the Herdr app sidebar to keep macOS and its display awake while agents work. |

### Prompt helpers, auto-approvers and credential dialogs

*7 projects. Helpers that manage agent prompts, auto-approve permissions, sync instruction files and store secrets.*

| Project | Stars | What it does |
|---|--:|---|
| [**aryrabelo/gar**](https://github.com/aryrabelo/gar) | 2 | Lets coding agents hand interactive shell commands such as sudo or ssh prompts to a human to run in a real PTY and read back JSON output and exit codes. Labels the Herdr terminal via hc, integrates with a gar-run Herdr app dialog, and notifies the requesting agent over hc send. |
| [**EMRahman/herdr-prompts**](https://github.com/EMRahman/herdr-prompts) | 1 | Saves recurring prompts in a Herdr app sidebar mod and pastes them into the active pane on click for review. Supports drag-and-drop reordering, full-text hover tooltips, and direct submission through hc send. |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 1 | Keeps Claude Code, Codex, Antigravity/Gemini, and Grok aligned on one shared herdr.md instruction file and activity log. Includes a Herdr app editor panel with file-locked saving and automatic sync to each CLI's global config. |
| [**moonquddus/cruise-ctrl**](https://github.com/moonquddus/cruise-ctrl) | 0 | Answers Claude Code permission prompts with Yes so long tasks keep going, as a wrapper script plus a Herdr plugin and app mod. Passes your keyboard through so you can still intervene. |
| [**iyk2h/herdr-approvals**](https://github.com/iyk2h/herdr-approvals) | 0 | Monitors local Codex permission requests in a Herdr app panel or compact bar and sends numbered replies manually or after a configurable per-agent countdown. Includes a backup-safe Python installer and a test suite. |
| [**mazemaker/herdr-secret**](https://github.com/mazemaker/herdr-secret) | 0 | Opens a popup or Herdr app dialog when a coding agent requests credentials, saving values directly to the OS credential store without exposing them in the chat transcript. Works across macOS, Linux, and Windows and includes a CLI and agent setup helpers. |
| [**akarineren/herdr-autoyes**](https://github.com/akarineren/herdr-autoyes) | 0 | Auto-approves routine Claude Code and Codex permission prompts across local and SSH-connected herdr-core machines while holding commands that match a configurable regex blocklist. Adds a Herdr app panel with per-agent switches and a live log of approved, held, and skipped prompts. |

### Pane utilities, simulators and service monitors

*4 projects. Standalone tools for launching editors, simulators, cluster job tables and service dashboards in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays internet radio in a terminal and visualizes Herdr TUI agents in an interactive Agent Planets view. |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm and PBS clusters over SSH and shows a live job table in a pane, plus a per-machine scheduler token in the Herdr sidebar. |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds the iOS Simulator in a Herdr pane beside your coding agent. Gives the agent commands to launch apps and read logs, crashes and events. |
| [**thefahien/herdeck**](https://github.com/thefahien/herdeck) | 1 | Turns commands, processes, health checks, JSON APIs, and Prometheus queries into live tabs in a Herdr pane, declared in a TOML file. Also ships a native Herdr app mod that shows the same dashboards. |

### Nix flakes and system modules

*4 projects. Nix flakes, Home Manager modules and NixOS or nix-darwin packages that install and configure Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,350 | Packages the Herdr app, herdr-core, and Herdr TUI as daily-updated Nix flake derivations alongside other AI coding agent tools. Supports running or installing each binary on macOS and Linux via Nix. |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Installs Nix packages for the Herdr app, herdr-core, and Herdr TUI, with Home Manager and NixOS modules for the TUI. |
| [**rodeyseijkens/herdr-app-nix**](https://github.com/rodeyseijkens/herdr-app-nix) | 1 | Packages the prebuilt Linux releases of the Herdr desktop app and herdr-core (hc) as a Nix flake with NixOS, Home Manager, and overlay modules for x86_64 and ARM64. |
| [**jpe-nix/nix-herdr**](https://github.com/jpe-nix/nix-herdr) | 0 | Provides Nix flakes and Home Manager, NixOS, and nix-darwin modules for installing and configuring herdr-core (hc), Herdr TUI, Sheprd, Collie, and agent integrations declaratively. |

### Environment setups, shell tools and plugin directories

*6 projects. Workspace environment installers, shell helpers, session reloaders and browsable plugin directories for Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | Provides a browsable web directory for discovering and filtering Herdr plugins. |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Configures an integrated Herdr, ghq, and Claude Code workspace environment mapping one branch to each agent worktree. |
| [**spfr/tuidev**](https://github.com/spfr/tuidev) | 3 | Installs a terminal dev environment for coding agents with an optional Herdr pack, including a Herdr config and SSH machines. Also sandboxes Claude Code and Codex and can undo the install. |
| [**TH571/herdr-project-toolkit**](https://github.com/TH571/herdr-project-toolkit) | 1 | Separates AI coding agent scratch work areas from machine-partitioned deliverable store areas and creates or trashes matching Herdr app spaces with CLI commands and agent skills. Also syncs skills across agent directories and pre-configures project AGENTS.md and Claude Code permissions. |
| [**mkelk/skills**](https://github.com/mkelk/skills) | 0 | Provides the herdr-reload skill and Python CLI to restart stale idle Claude Code sessions onto the newest installed claude binary across local and remote herdr-core (hc) or Herdr TUI terminals. Preserves conversations via claude --resume and leaves busy sessions untouched. |
| [**Leoglez10/herdr-zsh-autosuggestions**](https://github.com/Leoglez10/herdr-zsh-autosuggestions) | 0 | Adds local zsh history and literal-path autosuggestions inside local herdr-core (HC_TERMINAL_ID) interactive shells without modifying the Herdr app. Fetches and SHA-256-verifies zsh-autosuggestions, installs cleanly into .zshrc, and leaves existing setups untouched. |

### Client SDKs and mod or layout starter templates

*4 projects. Client libraries for the herdr-core socket API and starter templates for building Herdr app mods and layouts.*

| Project | Stars | What it does |
|---|--:|---|
| [**marcelomendoncasoares/hc_client**](https://github.com/marcelomendoncasoares/hc_client) | 0 | Provides an unofficial pure-Dart client for herdr-core (hc) with typed JSON-RPC terminal calls, a reconnecting terminal mirror, and read-only or interactive stream attachment. Includes FakeHcCore and test fakes for testing integrations in-process. |
| [**oleg-koval/herdr-layout-starter**](https://github.com/oleg-koval/herdr-layout-starter) | 0 | Provides a generic Herdr desktop layout starter template with a working layout JSON, staged installer, Charter quality checks, and Gitleaks pre-commit hooks. Validates bundle installs into HERDR_APP_HOME without touching personal settings or keys. |
| [**oleg-koval/herdr-mod-starter**](https://github.com/oleg-koval/herdr-mod-starter) | 0 | Provides a generic Herdr app mod starter template with a working agent-status panel, pure domain logic, staged installer, Charter checks, and automated tests. Validates installation into HERDR_APP_HOME without modifying personal configs. |
| [**stateforge-labs/herdr-sdk**](https://github.com/stateforge-labs/herdr-sdk) | 0 | Provides a zero-dependency TypeScript client for Bun and Node covering both the herdr-core (hc) socket via its /core entry point and the Herdr socket API, with read-only, admin, Effect error, schema, and test-kit exports. Includes the herdr-drift schema checker and herdr-skill installer. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
