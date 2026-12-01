# Awesome Herdr: Apps, clients and installation

The full list for domain 6 of [Awesome Herdr](../README.md#6-apps-clients-and-installation), ordered by GitHub stars.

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

---

## 6. Apps, clients and installation

*167 projects. Desktop, mobile and web clients, companion apps and installers for herdr-core.*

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
| [**joshuaswarren/allward**](https://github.com/joshuaswarren/allward) | 2 | Runs a native macOS terminal for coding agents across machines. |
| [**wio-apps/shepi**](https://github.com/wio-apps/shepi) | 2 | Offers a native Mac client for Herdr that shows every agent in a real terminal and highlights the one that needs you. Paid app with a 14-day trial; this repo holds release notes and feedback. |
| [**contursofran/contr**](https://github.com/contursofran/contr) | 2 | Provides a native macOS client for herdr-core built in Go and MyGo with a project and agent-hierarchy sidebar. Collects blocked prompts and questions in a top notch while showing a worktree file tree and Claude or Codex plan usage. |
| [**PerIPan/herdr-core-GUI**](https://github.com/PerIPan/herdr-core-GUI) | 0 | Adds a Ghostty and tmux frontend for herdr-core on macOS with a project sidebar, tab bar, live agent status indicators, a Needs-you queue, and right-click menus. Supports multi-host hc servers, per-account Claude 5-hour usage lines, dev server links, drag-and-drop file uploads, and split-right child shells. |

### Desktop agent-team and chat apps

*6 projects. Desktop clients that show Herdr agent conversations, queues and team task boards.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 74 | Shows agent conversations in a native macOS app or Herdr app layout and lets users answer prompts. |
| [**paulmillr/dispatch**](https://github.com/paulmillr/dispatch) | 30 | Maps Herdr sessions to native macOS tabs and spaces and offers a chat view for agents. |
| [**theam/shepherdr**](https://github.com/theam/shepherdr) | 13 | Shows a prioritized queue of coding agents across Herdr machines in a native macOS client. |
| [**erikedling/herdquarters**](https://github.com/erikedling/herdquarters) | 5 | Runs a desktop team of Claude Code, Pi or Codex agents in Herdr TUI worktrees with a task board. |
| [**captjt/wheelhouse**](https://github.com/captjt/wheelhouse) | 3 | Tracks Claude Code, Codex, Antigravity, and Pi sessions across Herdr and Rex as signed dockets in a macOS SwiftUI app and mobile web UI. Includes an attention inbox, phone chat, blind pull-request reviews, Linear-triggered build runs, and annotated image prompts. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 42 | Dispatches coding agents from a native macOS and Linux Kanban board and runs them in persistent herdr-core terminals. Supports per-card Git worktrees, YAML workflows, and inline diff review. |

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
| [**moonframehq/moonmux**](https://github.com/moonframehq/moonmux) | 7 | Runs a native Rust and GPUI desktop client on macOS, Linux, and Windows that keeps terminal and coding-agent sessions persistent in herdr-core or tmux. Provides spaces, split panes, an attention-grouped agents sidebar, Files and Changes panels, and live Luau customization. |
| [**Gudals0320/atrium**](https://github.com/Gudals0320/atrium) | 6 | Shows Herdr TUI agent terminals and their states on a Windows desktop canvas. |
| [**re2zero/zenix**](https://github.com/re2zero/zenix) | 4 | Manages Herdr TUI workspaces, tabs, and panes in a native GPUI desktop client. |
| [**lewtec/rterm**](https://github.com/lewtec/rterm) | 4 | Attaches to local or SSH-hosted Herdr, tmux, and screen sessions from saved tabs in a desktop app. |
| [**Krishnapthm/canopy**](https://github.com/Krishnapthm/canopy) | 4 | Puts coding agents, persistent herdr-core terminals, a browser, and an iOS simulator on a Figma-like canvas for macOS and Linux. Connects agents to browsers and simulators, surfaces waiting agents, and keeps sessions running when the window closes. |
| [**ruchira-edirisinghe/zendr**](https://github.com/ruchira-edirisinghe/zendr) | 3 | Packages a downstream desktop app, core daemon, and terminal UI derived from Herdr with native Windows x64 and ARM64 builds plus macOS ARM64 support. Adds custom notification controls, agent status summaries, and a built-in code reviewer alongside Herdr-compatible mods and layouts. |
| [**wlingze/muxterm**](https://github.com/wlingze/muxterm) | 3 | Runs a cross-platform Rust and GPUI terminal workbench that integrates Herdr workspaces alongside tmux and local shells over local or SSH connections. Preserves tab and pane layouts while adding attention tracking, Git worktree templates, and remote port forwarding. |
| [**likangmax/KodeWork**](https://github.com/likangmax/KodeWork) | 2 | Connects a Windows workbench to remote Linux hosts over SSH and reattaches to Herdr TUI sessions. |
| [**alex-jax/jax-herdr-hud**](https://github.com/alex-jax/jax-herdr-hud) | 2 | Wraps local Herdr terminals and agents in a native GTK and VTE companion window for Ubuntu, with a floating H toggle. A macOS AppKit build is in the v1.2 release. |
| [**contursofran/contr-rune**](https://github.com/contursofran/contr-rune) | 0 | Experiments with a GPU-rendered Rust UI client built on Rune for projects, tabs, split terminals, file diffs, and herdr-core agent rows. Integrates contr session hooks while omitting features such as text selection and interactive split actions. |

### iPhone and iPad clients

*13 projects. Native iOS and iPadOS apps that connect to Herdr agents over SSH, Mosh or USB.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 957 | Supervises Herdr agents from an iOS console with SSH terminals, QR pairing, and push notifications. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 160 | Connects mobile devices to Herdr as an agent-native SSH client designed specifically for multiplexer workflows. |
| [**AkinoKaede/Termind**](https://github.com/AkinoKaede/Termind) | 19 | Reconnects to Herdr sessions from a remote workspace app for Mac, iPhone, and iPad. |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Connects an iPhone or iPad to herdr-core over SSH to inspect agent status, answer prompts and use terminals. |
| [**cunderw/driverr**](https://github.com/cunderw/driverr) | 10 | Connects iPhone and iPad to Herdr TUI or herdr-core over SSH to view agents, answer prompts and use terminals. |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 9 | Connects an iPhone or iPad to Herdr TUI or herdr-core over SSH to browse agents and send terminal input. |
| [**fcoury/hoshi**](https://github.com/fcoury/hoshi) | 6 | Connects iPhone and iPad users to Herdr sessions over SSH or Mosh and shows agent status. |
| [**keinstn/drover**](https://github.com/keinstn/drover) | 5 | Supervises Herdr TUI and herdr-core agents over SSH from an iOS or macOS app, including chat and permission prompts. |
| [**forsakesoul/palmhelm**](https://github.com/forsakesoul/palmhelm) | 2 | Syncs coding-agent conversations running in Herdr panes to an iPhone and Mac companion app for reading replies, queuing prompts, and handling approvals over LAN or Tailscale. Hosts releases, a privacy policy, and an MIT-licensed handoff skill. |
| [**waycar/waycar-app**](https://github.com/waycar/waycar-app) | 2 | Connects iPhone and iPad users to Herdr, herdr-core, tmux, and Zellij coding agents over SSH and Mosh in a native SwiftUI app. Displays a status-sorted agent console, live terminals, chat view with approval cards, voice dictation, and AI quota gauges. |
| [**raychiutw/purrdr.ios**](https://github.com/raychiutw/purrdr.ios) | 1 | Monitors, answers, and steers coding agents running under Herdr from a native iPhone and iPad app over Tailscale SSH, OpenSSH, or an optional HTTPS host service. Includes a chat view for agent questions and permission prompts, full terminal access, and a built-in demo host. |
| [**thorsten/Kelpie**](https://github.com/thorsten/Kelpie) | 1 | Controls Herdr spaces from an iPad or iPhone over a USB cable alongside a macOS menu-bar app and desktop widget. Shows space states with color-coded buttons, starts or stops agents, and sends alerts when a space needs attention. |
| [**3loc/herden**](https://github.com/3loc/herden) | 0 | Connects an iPhone console to a persistent Herdr-derived agent host using SSH pairing. |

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
| [**deex2/herdroid**](https://github.com/deex2/herdroid) | 2 | Connects an Android device to Herdr sessions over SSH and displays live workspace state. |
| [**HoneyPaptan/simple**](https://github.com/HoneyPaptan/simple) | 2 | Runs and steers coding agents in Herdr panes from an Android app over Tailscale or LAN using a Go daemon with pinned TLS. Supports starting Claude Code, OpenCode, and Cursor sessions, answering permission prompts from notifications, reviewing diffs, and queuing messages offline. |
| [**XicuM/herdr-mobile**](https://github.com/XicuM/herdr-mobile) | 0 | Monitors Herdr agents from several machines in an Android and Linux client, streams interactive terminals, and sends background alerts when an agent needs input. Talks to the herdr-bridge daemon over Tailscale or SSH. |
| [**BillJr99/HerdrDroid**](https://github.com/BillJr99/HerdrDroid) | 0 | Monitors and controls Herdr coding agents from an Android device over SSH or SSH over WebSocket. Displays agent transcripts, board status, and usage limits while letting users answer prompts, approve commands, and send tasks from a phone. |
| [**Osc100/zagal**](https://github.com/Osc100/zagal) | 0 | Connects Android phones and tablets to herdr-core machines over SSH with a native layout modeled after the Herdr app and a Ghostty VT terminal. Groups agents across multiple hosts by attention state, manages spaces, tabs, and worktrees, and forwards notifications and pasted files or photos. |

### Cross-platform mobile clients and relays

*5 projects. Mobile clients and host relays supporting both iOS and Android alongside desktop or web views.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**nwverse/persona**](https://github.com/nwverse/persona) | 468 | Monitors and drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI sessions across Herdr TUI and Herdr app hosts from iPhone, iPad, Android, Mac, Apple Watch, Vision Pro, and web clients. Supports live progress tracking, prompt approvals, and cross-device handoffs. |
| [**weekitmo/herdr-pocket**](https://github.com/weekitmo/herdr-pocket) | 25 | Monitors Herdr agents and opens their terminals from a Flutter client over SSH on mobile and desktop. |
| [**osuki-dev/muqun-app**](https://github.com/osuki-dev/muqun-app) | 12 | Connects iPhone, iPad, and Android users to Herdr TUI terminals through Muqun Gateway. |
| [**Crosery/herdr-pocket**](https://github.com/Crosery/herdr-pocket) | 8 | Connects Herdr terminals and coding agents across macOS, Windows, and Linux to iOS, Android, HarmonyOS NEXT, desktop, and web clients through a host daemon and self-hosted relay. Supports encrypted peer-to-peer links, worktree isolation, terminal previews, and real-time voice control. |
| [**juanibiapina/herdr-mobile**](https://github.com/juanibiapina/herdr-mobile) | 3 | Lets an Android or iOS app watch, start and talk to coding agents on all your machines over SSH by running herdr-core connect there. Needs no server or relay on the machines. |

### macOS menu bar agent trackers

*6 projects. Lightweight macOS menu bar apps that surface Herdr agent states and jump to blocked panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Monitors Herdr TUI and herdr-core agents from the macOS menu bar and opens their sessions. |
| [**pierre-charles/herdr-menu**](https://github.com/pierre-charles/herdr-menu) | 5 | Adds a macOS menu bar for viewing Herdr TUI agents and running pane, tab, and workspace actions. |
| [**muleyuck/turnray**](https://github.com/muleyuck/turnray) | 1 | Shows the status of agents running under Herdr in the macOS menu bar, plus Claude Code and Codex sessions through a plugin. Tells you which are waiting for you. |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Adds a macOS menu bar app that shows which Herdr agents are blocked, working, or finished, and opens an agent in Herdr with a click. |
| [**alex-devdone/raycast-herdr-status-bar**](https://github.com/alex-devdone/raycast-herdr-status-bar) | 0 | Shows Herdr agent states, token use, and session duration in the Raycast menu bar. |
| [**nedzib/herdr-corner**](https://github.com/nedzib/herdr-corner) | 0 | Monitors herdr-core coding agents from the macOS menu bar with a color-coded status dot and agent count. Opens a popover listing each agent's task, project, state, and recent terminal output with quick copy and folder actions. |

### macOS notch panels and floating widgets

*5 projects. MacBook notch and floating desktop overlays for watching and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 31 | Displays running, waiting, and blocked Claude Code, OpenCode, Codex CLI, Pi, and Convoy sessions in a native macOS notch drop or pill. Focuses the exact Herdr pane via Herdr's CLI with one click alongside Ghostty, iTerm2, tmux, and Orca. |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Shows agent activity and lets users answer prompts from a macOS notch or menu-bar panel. |
| [**AsgardMuninn/asgardmuninn.ainoch**](https://github.com/AsgardMuninn/asgardmuninn.ainoch) | 0 | Shows blocked Herdr agent questions in a macOS notch panel and sends selected answers back to the pane. |
| [**Hariketsu/herdr-perch**](https://github.com/Hariketsu/herdr-perch) | 0 | Shows Herdr agents in the MacBook notch, colored by the most urgent one, with a hover list grouped by Needs you, Done, Working, and Idle. Click a row to focus the agent's pane. |
| [**cagriy/herdr-notch-releases**](https://github.com/cagriy/herdr-notch-releases) | 0 | Distributes macOS Herdr Notch release downloads and its update feed. |

### Linux bar, tray and desktop widgets

*6 projects. Status-bar, system-tray and desktop widgets for Omarchy, KDE Plasma and DankMaterialShell.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 62 | Runs herdr servers in the Omarchy bar, with every agent inside them, and a click that lands you on the one you picked. |
| [**gigq/OmarchyRemote**](https://github.com/gigq/OmarchyRemote) | 11 | Accesses Herdr agents and an Omarchy desktop from mobile devices, desktop apps, or a browser over a private network. |
| [**fatihaydost/herdrboard**](https://github.com/fatihaydost/herdrboard) | 2 | Puts Herdr in the KDE Plasma 6 system tray with every server and agent, a badge when one needs you, and one-click open, focus or kill. |
| [**jeremylongshore/omarchy-crew-chief-entry**](https://github.com/jeremylongshore/omarchy-crew-chief-entry) | 0 | Shows Herdr TUI agent states in the Omarchy bar and highlights sessions waiting for attention. |
| [**jmmaranan/omarchy-herdr-core**](https://github.com/jmmaranan/omarchy-herdr-core) | 0 | Adds an Omarchy shell bar widget that monitors live coding agents and persistent terminals from herdr-core (hc) and the Herdr app. Supports status filtering, attention badges, and one-click jumping to any space, tab, or pane in Hyprland. |
| [**Mor-dev/herdr-agent-monitor**](https://github.com/Mor-dev/herdr-agent-monitor) | 0 | Shows live Herdr TUI and Herdr app agent states in a DankMaterialShell bar widget and focuses an agent on click. |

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
| [**Eden-Sun/agents-manager**](https://github.com/Eden-Sun/agents-manager) | 2 | Manages multiple coding-agent CLIs running in Herdr panes via a Rust Axum daemon and React frontend. |
| [**ChrisSku/briardr**](https://github.com/ChrisSku/briardr) | 2 | Serves a self-hosted web app next to Herdr that lets you watch, answer and steer agents from a phone, tablet or desktop browser. Adds file, diff and preview panels and Web Push alerts. |
| [**ezjones/repodash**](https://github.com/ezjones/repodash) | 0 | Shows all git repositories as live cards with status, unpushed commits, GitHub issues, and waiting agents, in the terminal or browser. Opens as its own tab in Herdr and jumps into a repo. |
| [**jan5o7o/hc-watchtower**](https://github.com/jan5o7o/hc-watchtower) | 0 | Runs a self-hosted Bun web board that tracks projects, worktree cards, and Pi coding agents across every machine connected to herdr-core (hc). Lets you watch runs and attach to live terminals from a desktop or phone browser. |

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
| [**fellnerse/herdr-mobile**](https://github.com/fellnerse/herdr-mobile) | 1 | Adds a minimal mobile web interface for Herdr agent management. |
| [**sroberts/tally**](https://github.com/sroberts/tally) | 1 | Shows which Herdr agents need you on a phone web page or a hardware pad, and lets you approve, interrupt, or dictate. Reaches the phone over Tailscale. |
| [**NoamCohen48/whistle**](https://github.com/NoamCohen48/whistle) | 1 | Turns a phone browser into a remote for agents running in Herdr over Tailscale. Shows which agent needs you, answers in the real terminal, and starts agents and worktrees. |
| [**fangwangme/Pigeon**](https://github.com/fangwangme/Pigeon) | 1 | Puts Herdr agents on your phone as a web app for Claude Code, Codex, OpenCode, Antigravity, and pi. Shows which agent is working or waiting, reads transcripts, answers prompts, and queues messages. |
| [**ashrodan/herdr-monitor**](https://github.com/ashrodan/herdr-monitor) | 1 | Serves a phone-first web app that lists Herdr agents by state, renders Claude Code, omp, and pi chats, and lets you answer agent questions. Sends push notifications as a PWA and shows open pull requests per space. |
| [**spacecodee/spacee-herdr-bridge**](https://github.com/spacecodee/spacee-herdr-bridge) | 1 | Serves a Go WebSocket bridge and embedded mobile PWA over Tailscale to access herdr-core terminals and coding agents from a phone. Supports Claude Code, Codex, OpenCode, and Pi chat transcripts, permission prompts, git diffs, image attachments, and Web Push alerts. |
| [**spacecodee/spacee-herdr-frontend**](https://github.com/spacecodee/spacee-herdr-frontend) | 1 | Provides the Angular and xterm.js installable phone PWA served by spacee-herdr-bridge for interacting with herdr-core terminals and coding agents. Renders Claude Code, Pi, Codex, and OpenCode sessions as chats with approval buttons, git diff views, and a touch terminal. |
| [**Lapis0875/herdr-relay**](https://github.com/Lapis0875/herdr-relay) | 0 | Runs Herdr app layouts and mods on a Mac and streams them over Tailscale to a PWA on an iPad, iPhone, or Android device. Lets you switch views, run mod commands, type into terminals, and get push notifications when an agent finishes. |
| [**jclement/herdrer**](https://github.com/jclement/herdrer) | 0 | Shows a review inbox and terminal for Herdr agents that users can answer from a phone. |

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

### Hardware key grids, pads and controllers

*6 projects. Macro keypads, mouse wheels, MIDI pads and game controllers mapped to Herdr actions.*

| Project | Stars | What it does |
|---|--:|---|
| [**niklasberglund/herdr-logi-plugin**](https://github.com/niklasberglund/herdr-logi-plugin) | 6 | Shows Herdr TUI workspace and agent status on a Logitech MX Keypad and focuses a selected pane on keypress. |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Remaps Logitech MX Master 4 and other mouse buttons on macOS and opens a radial Herdr agent wheel around the pointer with haptic alerts. Jumps to agents and answers questions or permission prompts directly from the wheel. |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 5 | Drives the Herdr app with a DualShock 4 controller and on-device Whisper speech-to-text, pairing a macOS menu-bar HUD with an arcade sidebar panel and layout. Maps D-pad, triggers, rumble, and lightbar feedback to pane navigation, approvals, and agent status. |
| [**pnomolos/herdr-kontrol**](https://github.com/pnomolos/herdr-kontrol) | 1 | Shows Herdr TUI agent status and focuses panes using a Maschine MK3 or Plus controller on macOS. |
| [**matmolni/herdr-deck**](https://github.com/matmolni/herdr-deck) | 0 | Displays Herdr coding agents on Elgato Stream Deck keys using herdr-core (hc) and the Herdr app, color-coded by permission, error, working, subagent, and unread states. Pressing a key jumps to that agent, and a summary key tracks counts and jumps to the most urgent worker. |
| [**tkhwang/tkhwang-ulanzi-herdr-deck**](https://github.com/tkhwang/tkhwang-ulanzi-herdr-deck) | 0 | Maps Herdr desktop app coding agents onto Ulanzi D200 keys with status colors, agent badges, and focused-agent prompts on the deck's wide LCD. Lets you focus any agent, jump to the next waiting session, and approve or deny permission prompts directly from hardware keys. |

### Wearable, desk and secondary displays

*6 projects. Smartwatches, smart glasses, desk microcontrollers and secondary touchscreens for Herdr alerts.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**spencerbull/xeneon-edge-agents**](https://github.com/spencerbull/xeneon-edge-agents) | 15 | An Omarchy and Herdr agent command center designed for the Corsair XENEON EDGE display, with conservative handling when state cannot be confirmed. |
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | An ESP32-S3 desk display that shows Herdr session states and sounds a bell when an agent is waiting for a decision or approval. |
| [**hrdle/hrdle**](https://github.com/hrdle/hrdle) | 5 | Controls Herdr TUI coding agents through a phone browser or Even Realities G2 glasses. |
| [**dkarter/foreman**](https://github.com/dkarter/foreman) | 2 | Shows live Herdr TUI agents on a Raspberry Pi touchscreen and focuses their panes by tap. |
| [**gabrielmarcano/agent-watch**](https://github.com/gabrielmarcano/agent-watch) | 1 | Sends coding-agent permission prompts and questions from Herdr to a Wear OS watch, phone, or macOS menu bar, where you can allow, deny, or reply. Uses a Go host bridge and a self-hosted relay with no open ports. |
| [**reeeeeee-dev/even-herdr**](https://github.com/reeeeeee-dev/even-herdr) | 1 | Streams active herdr-core agent screens to Even Realities G2 smart glasses over the Even app API and sends voice, tap, and yes/no ring responses back to their terminals. Includes a Herdr app settings dialog and sidebar row for starting the bridge and generating pairing QR codes on macOS. |

### Desktop pets and game-world agent viewers

*7 projects. Animated desktop pets, pixel-art offices and game worlds driven by live Herdr agent states.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**JoseValencia125/agents-pixel-dungeon**](https://github.com/JoseValencia125/agents-pixel-dungeon) | 51 | Displays Herdr agents as interactive pixel-art dungeon characters on desktop and lets users answer prompts. |
| [**BlackAngel242/MyTeam**](https://github.com/BlackAngel242/MyTeam) | 29 | Shows Herdr agents in a local pixel-art office where users can send instructions and read replies. |
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Shows live Herdr agents as animated characters in a desktop village. |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Shows macOS desktop pets for Herdr TUI agents that move to your pointer when an agent is blocked. |
| [**fabandrade88/tamagoxtix · herdr**](https://github.com/fabandrade88/tamagoxtix/tree/main/herdr) | 4 | Adds a pixel-monster status display, usage charts and a powerline-style status line to Herdr TUI. |
| [**minyona/herdr-screensaver-omarchy**](https://github.com/minyona/herdr-screensaver-omarchy) | 1 | Adds an Omarchy screensaver that imitates a live Herdr session with fake agents and hidden easter eggs, and locks the screen on wake. |
| [**jsyrovy/buddr**](https://github.com/jsyrovy/buddr) | 1 | Shows a pixel-art macOS desktop buddy (sheep, corgi, dino, UFO, and more) that animates live blocked, done, working, and idle agent states across local and remote Herdr, herdr-core, and Rex sessions. Includes a menu-bar list of agents grouped by machine and workspace. |

### Local sandboxes and microVMs for agents

*5 projects. Local containers, Windows Sandboxes and microVMs that isolate Herdr agent workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**gnepud/herdr-sbx-box**](https://github.com/gnepud/herdr-sbx-box) | 4 | Provides a modular Docker Sandbox (sbx) multi-agent workspace managed by Herdr. |
| [**errantpacket/RhubarbTart · tools/rhubarb/herdr.py**](https://github.com/errantpacket/RhubarbTart/blob/main/tools/rhubarb/herdr.py) | 3 | Starts scoped security-research agents in Herdr TUI against assigned Tart VM clones with command approval controls. |
| [**hdosys/herdr-sandbox**](https://github.com/hdosys/herdr-sandbox) | 3 | Runs coding agents in disposable Windows Sandbox workstations isolated from the host. |
| [**jeremyhiggs/agent-sandbox**](https://github.com/jeremyhiggs/agent-sandbox) | 0 | Creates persistent Linux sandboxes on Apple Silicon Macs using Apple's container runtime for running Codex, Claude Code, OpenCode, or shells with selective Git worktree mounts. Bundles herdr-core (hc) inside each image and opens sandboxed agents in their own Herdr space. |
| [**leszek-niewiadomski/herdr-openshell**](https://github.com/leszek-niewiadomski/herdr-openshell) | 0 | Runs Herdr worktrees or spaces inside isolated NVIDIA OpenShell microVM sandboxes with per-space credential boundaries. Syncs repositories into and out of each VM with git bundles instead of mounting host directories. |

### Cloud sandboxes, containers and remote servers

*10 projects. Cloud sandboxes, container images and server provisioners for always-on remote Herdr agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**mifunedev/agro**](https://github.com/mifunedev/agro) | 43 | Runs Herdr inside a Docker workspace for coding agents on a laptop or remote VM, installed with `agro tool install herdr`. Parallel agents use separate git worktrees, work continues after the terminal disconnects, and you choose the harness: Claude Code, Codex, Pi, OpenCode, or T3 Code. |
| [**Amore-Labs-Inc/femme**](https://github.com/Amore-Labs-Inc/femme) | 3 | Sets up a server that keeps Claude Code, Codex and Pi running under Herdr after you close the laptop. Includes a Herdr plugin that forks a local agent and its folder onto the server. |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Runs Claude Code or Codex from a Herdr worktree on a Prized sandbox or box, and pauses the sandbox when the pane closes. Needs the prized CLI and a Prized login. |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provides a TypeScript SDK and CLI for cloud sandbox providers with a --with herdr add-on that registers sandboxes as remote Herdr machines over Tailscale SSH. Emits OSC 7501 status inside herdr-core terminals and cleans up registered machines on teardown. |
| [**aronjanosch/roost**](https://github.com/aronjanosch/roost) | 2 | Runs a Docker container that hosts Herdr and your coding agents on an always-on machine you reach over SSH. Ships a setup skill that walks an agent through git identity and tool login. |
| [**berryk/herdr-cloud**](https://github.com/berryk/herdr-cloud) | 2 | Deploys Herdr and Claude Code in Cloudflare Containers as a per-project browser workspace on your own account. Sleeps when idle and wakes where you left off. |
| [**GoldenBerry-SO/devbox**](https://github.com/GoldenBerry-SO/devbox) | 1 | Provisions a Hetzner development server with Ansible and Herdr TUI for persistent remote agent sessions. |
| [**progamesigner/sleipnir**](https://github.com/progamesigner/sleipnir) | 1 | Builds a container image that runs herdr-core and Herdr TUI under s6 with Tailscale, Moshi, and agent CLIs, so the Herdr app can connect to a hosted agent fleet over SSH. |
| [**shaiu/ha-herdr**](https://github.com/shaiu/ha-herdr) | 1 | Runs a Herdr server with Claude Code as a Home Assistant app (formerly add-on), so the HA box appears as a saved SSH machine in your Herdr client. Includes key-only SSH, an ingress panel attached to the same session, and Home Assistant tools through ha-mcp. |
| [**TheShellLand/herdr-agent**](https://github.com/TheShellLand/herdr-agent) | 0 | A Herdr agent project with no further description in the source catalog. |

### Keep-awake and sleep control helpers

*8 projects. Sleep-prevention toggles and watchers that keep your machine awake while Herdr agents work.*

| Project | Stars | What it does |
|---|--:|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 2 | Keeps macOS awake via caffeinate while Herdr TUI or Herdr app agents are working, on a schedule, or always on. Provides a mode-picker panel, Herdr actions, an optional tab-bar badge, and a CLI. |
| [**simfor99/herdr-night-watch**](https://github.com/simfor99/herdr-night-watch) | 1 | Monitors Herdr agents from a Windows tray app and can sleep or shut down the machine after work finishes. |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Adds a toggle button to the Herdr app tab bar that prevents display and idle sleep using caffeinate on macOS and gnome-session-inhibit or systemd-inhibit on Linux. Releases its own sleep lock automatically when Herdr quits or when clicked again. |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Keeps a Mac awake from a Herdr app toolbar chip and menu with On, Agent, and Timer modes, optional display-on support, and power-adapter triggers. Includes a guarded closed-lid mode with battery, thermal, and root fail-safe cutoffs, plus English and Korean localization. |
| [**amuif/herdr-keep-awake**](https://github.com/amuif/herdr-keep-awake) | 0 | Adds a status-bar dropdown to the Herdr app that prevents sleep always, only while agents are running, or never. Works across macOS, Linux, and Windows without external dependencies. |
| [**dominikwozniak/herdr-keep-awake**](https://github.com/dominikwozniak/herdr-keep-awake) | 0 | Adds a tab-bar toggle to the Herdr app on macOS that runs caffeinate through herdr-core (hc) to keep the display and Mac awake while coding agents work. Remembers the toggle across restarts and cleans up automatically when Herdr quits or crashes. |
| [**murtuzaalisurti/herdr-keep-awake**](https://github.com/murtuzaalisurti/herdr-keep-awake) | 0 | Keeps a Windows PC awake while any Herdr agent is working and lets it sleep normally once agents finish or wait for input. Runs a PowerShell watcher in herdr-core toggled from the Herdr app command palette, with an optional start-at-login switch. |
| [**Umupa/herdr-better-awake**](https://github.com/Umupa/herdr-better-awake) | 0 | Adds a coffee-cup toggle mod to the Herdr app status bar that prevents system or display sleep until clicked again, for a set timer, or until all agents finish. Uses caffeinate on macOS, systemd-inhibit on Linux, and PowerShell on Windows. |

### Prompt helpers, auto-approvers and credential dialogs

*5 projects. Helpers that manage agent prompts, auto-approve permissions, sync instruction files and store secrets.*

| Project | Stars | What it does |
|---|--:|---|
| [**EMRahman/herdr-prompts**](https://github.com/EMRahman/herdr-prompts) | 1 | Saves recurring prompts in a Herdr app sidebar mod and pastes them into the active pane on click for review. Supports drag-and-drop reordering, full-text hover tooltips, and direct submission through hc send. |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 1 | Keeps Claude Code, Codex, Antigravity/Gemini, and Grok aligned on one shared herdr.md instruction file and activity log. Includes a Herdr app editor panel with file-locked saving and automatic sync to each CLI's global config. |
| [**moonquddus/cruise-ctrl**](https://github.com/moonquddus/cruise-ctrl) | 0 | Answers Claude Code permission prompts with Yes so long tasks keep going, as a wrapper script plus a Herdr plugin and app mod. Passes your keyboard through so you can still intervene. |
| [**iyk2h/herdr-approvals**](https://github.com/iyk2h/herdr-approvals) | 0 | Monitors local Codex permission requests in a Herdr app panel or compact bar and sends numbered replies manually or after a configurable per-agent countdown. Includes a backup-safe Python installer and a test suite. |
| [**mazemaker/herdr-secret**](https://github.com/mazemaker/herdr-secret) | 0 | Opens a popup or Herdr app dialog when a coding agent requests credentials, saving values directly to the OS credential store without exposing them in the chat transcript. Works across macOS, Linux, and Windows and includes a CLI and agent setup helpers. |

### Pane utilities, simulators and service monitors

*5 projects. Standalone tools for launching editors, simulators, cluster job tables and service dashboards in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays internet radio in a terminal and visualizes Herdr TUI agents in an interactive Agent Planets view. |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm and PBS clusters over SSH and shows a live job table in a pane, plus a per-machine scheduler token in the Herdr sidebar. |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds the iOS Simulator in a Herdr pane beside your coding agent. Gives the agent commands to launch apps and read logs, crashes and events. |
| [**ndom91/open-text-in-vim**](https://github.com/ndom91/open-text-in-vim) | 1 | Opens text and code files from macOS Finder in Neovim inside a new Herdr TUI tab and brings Ghostty or the configured terminal to the front. Includes a macOS app bundle builder, YAML configuration, and a duti script to register default file associations. |
| [**thefahien/herdeck**](https://github.com/thefahien/herdeck) | 1 | Turns commands, processes, health checks, JSON APIs, and Prometheus queries into live tabs in a Herdr pane, declared in a TOML file. Also ships a native Herdr app mod that shows the same dashboards. |

### Package managers, environment setups and plugin directories

*9 projects. Nix flakes, Homebrew taps, environment installers, plugin directories and session reloaders for Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,347 | Packages the Herdr app, herdr-core, and Herdr TUI as daily-updated Nix flake derivations alongside other AI coding agent tools. Supports running or installing each binary on macOS and Linux via Nix. |
| [**Yassimba/loom**](https://github.com/Yassimba/loom) | 13 | A curated collection of agent skills, Pi packages, and Herdr plugins with a single command-line setup tool. |
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | A directory of Herdr plugins organized by the task a user wants to accomplish. |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Installs Nix packages for the Herdr app, herdr-core, and Herdr TUI, with Home Manager and NixOS modules for the TUI. |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Configures an integrated Herdr, ghq, and Claude Code workspace environment mapping one branch to each agent worktree. |
| [**spfr/tuidev**](https://github.com/spfr/tuidev) | 3 | Installs a terminal dev environment for coding agents with an optional Herdr pack, including a Herdr config and SSH machines. Also sandboxes Claude Code and Codex and can undo the install. |
| [**TH571/herdr-project-toolkit**](https://github.com/TH571/herdr-project-toolkit) | 1 | Separates AI coding agent scratch work areas from machine-partitioned deliverable store areas and creates or trashes matching Herdr app spaces with CLI commands and agent skills. Also syncs skills across agent directories and pre-configures project AGENTS.md and Claude Code permissions. |
| [**2lab-ai/homebrew-tap · Formula**](https://github.com/2lab-ai/homebrew-tap/tree/main/Formula) | 0 | Installs the Herdr-derived herdr-mx distribution through Homebrew stable and preview formulae. |
| [**mkelk/skills**](https://github.com/mkelk/skills) | 0 | Provides the herdr-reload skill and Python CLI to restart stale idle Claude Code sessions onto the newest installed claude binary across local and remote herdr-core (hc) or Herdr TUI terminals. Preserves conversations via claude --resume and leaves busy sessions untouched. |

---

Looking for Herdr v1 (TUI) plugins? They are kept separately in [catalog/v1/](v1/) and listed at the bottom of the [README](../README.md#herdr-v1-tui-plugins).
