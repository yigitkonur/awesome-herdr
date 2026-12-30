# Awesome Herdr: Apps, clients and installation

The full list for domain 6 of [Awesome Herdr](../README.md#6-apps-clients-and-installation), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6).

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

---

## 6. Apps, clients and installation

*567 projects. Desktop, mobile and web clients, companion apps and installers for herdr-core.*

### Native macOS terminal clients

*20 projects. Native macOS apps for Herdr and herdr-core terminal sessions with attention tracking, host switching, and workspace tools.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kenn-io/ghosthub**](https://github.com/kenn-io/ghosthub) | 118 | Renders local/SSH Herdr, tmux, and Zellij sessions in libghostty, sorting waiting agents first, reconnecting SSH, and creating kwt worktrees. |
| [**Stage-11-Agentics/c11**](https://github.com/Stage-11-Agentics/c11) | 64 | Composes Ghostty, browser, and Markdown panels in spatial herdr-core workspaces with a c11 hc CLI adapter, agent skills, and sidebar alerts. |
| [**rarce/wooloo**](https://github.com/rarce/wooloo) | 14 | Connects in SwiftUI to local/SSH Herdr Spaces with sounds, toasts, unread marks, file/Markdown editing, Git diffs, and ssh -L port forwarding. |
| [**zhengbuqian/yahui**](https://github.com/zhengbuqian/yahui) | 13 | Shows local and remote Herdr agents as chats on Mac, iPhone and iPad. |
| [**Rinai-R/karas**](https://github.com/Rinai-R/karas) | 6 | Keeps macOS coding agents working in herdr-core after the Karas window closes. |
| [**saadshahd/roundup**](https://github.com/saadshahd/roundup) | 5 | Brings the next agent awaiting your attention into focus on macOS. |
| [**MelvinSDRS/swiftr**](https://github.com/MelvinSDRS/swiftr) | 3 | Adds a native Mac chat view for agents running in Herdr Core. |
| [**contursofran/contr**](https://github.com/contursofran/contr) | 2 | Monitors herdr-core in Go and MyGo with a top-notch prompt inbox, agent-hierarchy sidebar, worktree file tree, and Claude/Codex usage meters. |
| [**morafully/jo**](https://github.com/morafully/jo) | 1 | Shares persistent Herdr Core sessions between a Mac terminal and a phone. |
| [**alganoun/pavonis**](https://github.com/alganoun/pavonis) | 0 | Launches coding agents in Herdr Core terminals from a native Mac app. |
| [**yeonsh/termy**](https://github.com/yeonsh/termy) | 0 | Runs local terminal panes in herdr-core so sessions survive closing Termy. |
| [**antoine-souesme/berger**](https://github.com/antoine-souesme/berger) | 0 | Keeps terminals running in herdr-core behind a shared macOS agent window. |
| [**wenshiqi0/Kite**](https://github.com/wenshiqi0/Kite) | 0 | Combines Herdr Core conversations and remote desktop controls in a native Mac workspace. |
| [**chqs-git/modulo-app**](https://github.com/chqs-git/modulo-app) | 0 | Combines web panes and herdr-core terminals in a macOS desktop workspace. |
| [**TbusOS/islet**](https://github.com/TbusOS/islet) | 0 | Connects to Claude Code sessions running on another Mac through Herdr Core. |
| [**lkm-schulz/flock**](https://github.com/lkm-schulz/flock) | 0 | Organizes coding agents in a keyboard-driven macOS app backed by Herdr Core. |
| [**AMohamed0/relay**](https://github.com/AMohamed0/relay) | 0 | Displays Claude Code, Codex and Antigravity conversations side by side on macOS. |
| [**karlijuhkam/singularity-browser**](https://github.com/karlijuhkam/singularity-browser) | 0 | Keeps browser terminal tabs running through herdr-core after Singularity quits on macOS. |
| [**PerIPan/herdr-core-GUI**](https://github.com/PerIPan/herdr-core-GUI) | 0 | Adds a Ghostty and tmux frontend for herdr-core on macOS with a project sidebar, tab bar, live agent status indicators, a Needs-you queue, and right-click menus. Supports multi-host hc servers, per-account Claude 5-hour usage lines, dev server links, drag-and-drop file uploads, and split-right child shells. |
| [**nomyfan/mux**](https://github.com/nomyfan/mux) | 0 | Provides a native macOS GUI client for herdr-core (hc) built with Go, MyGo, and libghostty-vt. Ships a bundled mux skill so agents inside panes can discover their workspace, tab, and surrounding panes. |

### Herdr app forks and custom builds

*40 projects. Downstream Herdr forks and patched builds add custom workspace panes, native previews, code review, or new OS targets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**yuandaimaahao/herdr2**](https://github.com/yuandaimaahao/herdr2) | 24 | Adds session forks and side conversations to a separate Herdr desktop build. |
| [**matmanna/dactyl**](https://github.com/matmanna/dactyl) | 12 | Runs Herdr layouts and mods in a desktop terminal with shortcuts for managing remote sessions. |
| [**NakiriYuuzu/Yuzora**](https://github.com/NakiriYuuzu/Yuzora) | 8 | Runs persistent Claude Code, Codex, and Pi sessions with yuzora-shell-tabs splits for IntelliJ-style Git, editing, databases, and SSH/SFTP. |
| [**ruchira-edirisinghe/zendr**](https://github.com/ruchira-edirisinghe/zendr) | 3 | Packages a Herdr desktop app, daemon, and TUI adding an agent status sidebar, notifications drawer for waiting agents, and code reviewer. |
| [**BAKGODU/herdr-app**](https://github.com/BAKGODU/herdr-app) | 1 | Adds conversation tabs, browser viewing and Korean menus to Herdr. |
| [**zecod/atrous**](https://github.com/zecod/atrous) | 1 | Bundles a separate core with a Herdr fork that imports your existing layouts. |
| [**obqyuxi/herdr-universal-preview**](https://github.com/obqyuxi/herdr-universal-preview) | 1 | Patches Herdr v0.1.14 with nativeView previews (PDFKit/Quick Look/AVKit), CEF Chromium browser, tabs-plus, and an encrypted HarmonyOS bridge. |
| [**inawafalm/Perla**](https://github.com/inawafalm/Perla) | 0 | Extends the Herdr Mac app with remote terminal access from iPhone and iPad. |
| [**johnnyjack123/herdr-windows-arm64**](https://github.com/johnnyjack123/herdr-windows-arm64) | 0 | Builds native Windows ARM64 releases of the Herdr desktop app and herdr-core from upstream sources. |
| [**icareua-max/romulus**](https://github.com/icareua-max/romulus) | 0 | Packages the Herdr desktop app and core together for offline Intel Mac installation. |
| [**stellakamikaze/volta**](https://github.com/stellakamikaze/volta) | 0 | Groups Claude Code sessions from multiple machines by project in Herdr. |
| [**emilyorz/herdr-rattle-native**](https://github.com/emilyorz/herdr-rattle-native) | 0 | Tests agent turn counting and crash recovery in an Apple Silicon Herdr fork. |
| [**Silas0023/herdport-app**](https://github.com/Silas0023/herdport-app) | 0 | Adds Tailnet transfers and remote builds to Herdr on Windows and macOS. |
| [**GeneralMalit/herdr-fluid**](https://github.com/GeneralMalit/herdr-fluid) | 0 | Combines terminals, agent queues and editable notes in a customized Herdr desktop build. |
| [**lorenzo-ulter/zergr**](https://github.com/lorenzo-ulter/zergr) | 0 | Adds focus on hover and drag-to-split spaces to a glass-pane Herdr desktop fork. |
| [**shooter2062424/herdr-portable**](https://github.com/shooter2062424/herdr-portable) | 0 | Packages Herdr and herdr-core together for portable use without a separate installation. |
| [**Silas0023/herdport-core**](https://github.com/Silas0023/herdport-core) | 0 | Isolates sessions, sockets and storage so HerdPort can run alongside Herdr. |
| [**artsiomshshshsk/herdi**](https://github.com/artsiomshshshsk/herdi) | 0 | Removes telemetry and cloud services from a macOS fork of Herdr. |
| [**duduuu/herdr**](https://github.com/duduuu/herdr) | 0 | Bundles desktop pets with Windows and Linux builds for internal networks. |
| [**erikfors/herdr-app**](https://github.com/erikfors/herdr-app) | 0 | Launches separate Windows profiles for named Herdr sessions over SSH. |
| [**JSRRosenbaum/grove-sprig**](https://github.com/JSRRosenbaum/grove-sprig) | 0 | Keeps terminals running in herdr-core behind a compact project and worktree interface. |
| [**mithyer/dogr-backend**](https://github.com/mithyer/dogr-backend) | 0 | Saves terminal scrollback to disk in a separate herdr-core fork for Dogr. |
| [**praxis-labs-io/zen-server**](https://github.com/praxis-labs-io/zen-server) | 0 | Packages herdr-core for ZenTerm with viewer fixes and upstream downloads disabled. |
| [**artsiomshshshsk/herdi-core**](https://github.com/artsiomshshshsk/herdi-core) | 0 | Forks herdr-core for local and SSH terminals without cloud relays or automatic updates. |
| [**hyoje-lee/herdr-private-build**](https://github.com/hyoje-lee/herdr-private-build) | 0 | Builds Herdr from source with telemetry and automatic update requests disabled. |
| [**junyi-deep/herdr-cn**](https://github.com/junyi-deep/herdr-cn) | 0 | Adds Chinese menus and team discussions for Claude Code and Codex in split terminals. |
| [**K-4-i/kestrel**](https://github.com/K-4-i/kestrel) | 0 | Groups Antigravity agents on a macOS fleet board with centralized approval requests. |
| [**ArturAlcoverro/pastora**](https://github.com/ArturAlcoverro/pastora) | 0 | Adds Markdown styling controls and live reload for symlinked Herdr configurations. |
| [**jbonsant/herdr-core**](https://github.com/jbonsant/herdr-core) | 0 | Adds cooperative input control to selected terminals in a Herdr Core fork. |
| [**Mrhoho/rdc-herdr-core**](https://github.com/Mrhoho/rdc-herdr-core) | 0 | Builds a separate Nearshell edition of Herdr Core managed by macOS launchd. |
| [**dougburks/ohmydebn-package-build**](https://github.com/dougburks/ohmydebn-package-build) | 0 | Builds Herdr desktop and herdr-core packages from source for OhMyDebn. |
| [**cancunjc/nerdlab**](https://github.com/cancunjc/nerdlab) | 0 | Adapts the Herdr desktop app for Windows in the Nerdlab fork. |
| [**dht/herdr-catalog**](https://github.com/dht/herdr-catalog) | 0 | Provides a WebKit-based Herdr client with a Clay layout and example board. |
| [**Moody-Sin/herdr-app**](https://github.com/Moody-Sin/herdr-app) | 0 | Localizes the Herdr desktop interface and its controls into Simplified Chinese. |
| [**tepmehatop/finch**](https://github.com/tepmehatop/finch) | 0 | Adapts Herdr into a desktop workspace with split terminal and agent chat panes. |
| [**cefe-herrera/helda**](https://github.com/cefe-herrera/helda) | 0 | Keeps Helda terminals in a dedicated core session alongside the original Herdr app. |
| [**alexshpunt/circus-app**](https://github.com/alexshpunt/circus-app) | 0 | Runs coding agents on a Herdr Core fork and displays their changes as diffs. |
| [**iampmpksamy/OpTermix**](https://github.com/iampmpksamy/OpTermix) | 0 | Adds a self-hosted browser hub to a Herdr desktop fork for Windows and Linux. |
| [**h4ckm1n-dev/kommand**](https://github.com/h4ckm1n-dev/kommand) | 0 | Pairs Kubernetes diagnostics with persistent terminals in a patched Herdr desktop app. |
| [**ryg40/tenant-herdr**](https://github.com/ryg40/tenant-herdr) | 0 | Maintains a telemetry-free, build-from-source fork of the Herdr desktop app with opt-in release downloads via HERDR_RELEASES_URL. Bundles two local layouts and a suite of custom mods for owner task rails, agent timelines, artifacts, an embedded browser, and quota meters. |

### Desktop agent-team and chat apps

*38 projects. Desktop clients for managing Herdr agent chats, attention queues, Kanban boards, and team dockets.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**yetone/alma**](https://github.com/yetone/alma) | 8,038 | Shows Claude Code, Codex and Pi sessions as chats you can answer from your desktop or phone. |
| [**minchenlee/flockbook**](https://github.com/minchenlee/flockbook) | 112 | Turns Claude, Codex, pi, Antigravity, and Grok tabs into Markdown chats with a Needs-you queue, Overview grid, and a Tailscale mobile page. |
| [**jjyr/canban**](https://github.com/jjyr/canban) | 47 | Runs Claude, Codex, Cursor, agy, and pi in restart-safe herdr-core PTYs from Kanban cards with Git worktrees, YAML workflows, and diff review. |
| [**MoatCast/Assieme**](https://github.com/MoatCast/Assieme) | 16 | Runs Claude Code and Codex teams in separate Git worktrees on a fork of Herdr Core. |
| [**donovan-ratefison/toko**](https://github.com/donovan-ratefison/toko) | 10 | Sends a desktop board card to a Herdr agent and links the reply back to the original card. |
| [**glows777/Vela**](https://github.com/glows777/Vela) | 7 | Combines multi-machine Herdr sessions with project files and an iPhone companion. |
| [**conrader/swarmhub**](https://github.com/conrader/swarmhub) | 6 | Runs agent teams on a Mac or SSH host with separate Git worktrees for parallel helpers. |
| [**vst93/roost**](https://github.com/vst93/roost) | 5 | Combines live Herdr Core sessions with saved Claude Code, Codex and Pi conversations. |
| [**captjt/wheelhouse**](https://github.com/captjt/wheelhouse) | 5 | Records Claude, Codex, Antigravity, and Pi on Herdr and Rex as signed dockets with phone chat, blind PR reviews, and Linear-triggered builds. |
| [**LanderN/waddle**](https://github.com/LanderN/waddle) | 3 | Groups agent chats and persistent Herdr Core terminals by task. |
| [**Axiumine/axiboard**](https://github.com/Axiumine/axiboard) | 3 | Groups project plans and coding sessions in a desktop workspace backed by herdr-core. |
| [**GrillerGeek/AgentPanel**](https://github.com/GrillerGeek/AgentPanel) | 2 | Keeps agents running in separate worktree terminals through herdr-core between AgentPanel sessions. |
| [**yehsung/IAMCEO**](https://github.com/yehsung/IAMCEO) | 2 | Routes requests through one assistant to a team of Herdr agents on macOS. |
| [**adari-app/adari**](https://github.com/adari-app/adari) | 2 | Provides an open-source Apple Silicon macOS desktop app with a Ghostty terminal and native Chat view for Claude Code, Codex, and Antigravity CLI sessions across local and SSH-connected Herdr hosts. Includes interactive question cards, model and effort selectors, and built-in herdr-core backend support. |
| [**xiangsam/Bot-ADE**](https://github.com/xiangsam/Bot-ADE) | 1 | Runs coding agents in herdr-core terminals inside a native macOS workspace. |
| [**gaoxingxs/Carrel**](https://github.com/gaoxingxs/Carrel) | 1 | Combines Herdr Core sessions with desktop chat, Git worktrees and phone access. |
| [**sindng-ui/jjdr**](https://github.com/sindng-ui/jjdr) | 1 | Keeps coding agents running through desktop restarts while organizing Git worktrees. |
| [**azz-g1/OCH**](https://github.com/azz-g1/OCH) | 1 | Runs Herdr agent teams from an OpenCode desktop build. |
| [**suj1e/odela**](https://github.com/suj1e/odela) | 1 | Runs persistent bots that delegate to Herdr workers and request decisions through chat. |
| [**Amanon-666/Mio**](https://github.com/Amanon-666/Mio) | 1 | Reconnects Codex workbench terminals through Herdr Core after the backend restarts. |
| [**fpresta0607/code-goblins-rust-v2**](https://github.com/fpresta0607/code-goblins-rust-v2) | 1 | Turns approved plans into quests for local agents running in persistent Herdr terminals. |
| [**wlsdn020416/cera**](https://github.com/wlsdn020416/cera) | 0 | Divides tasks between Claude Code and Codex in separate Git worktrees. |
| [**singlebase-us/crew**](https://github.com/singlebase-us/crew) | 0 | Dispatches coding tasks to Herdr Core workers and presents results for review. |
| [**catundercar/dudu-app**](https://github.com/catundercar/dudu-app) | 0 | Connects a project manager and coding agents across Apple devices through herdr-core. |
| [**maskzh/lulubot**](https://github.com/maskzh/lulubot) | 0 | Sends captured Mac context to persistent Claude Code and Codex agents in Herdr Core. |
| [**diodac/the-workspace**](https://github.com/diodac/the-workspace) | 0 | Groups task briefings and Git worktrees with persistent Herdr Core sessions on macOS. |
| [**aseghehey/sheepy**](https://github.com/aseghehey/sheepy) | 0 | Turns local and remote Herdr Core agent sessions into searchable chats on macOS. |
| [**apple115/jijm**](https://github.com/apple115/jijm) | 0 | Starts and inspects Herdr Core workers from a native macOS chat interface. |
| [**MinhoKang/AInteractive**](https://github.com/MinhoKang/AInteractive) | 0 | Starts a Herdr Core server session for requesting changes to selected web elements. |
| [**mhlaghari/callsheet**](https://github.com/mhlaghari/callsheet) | 0 | Starts agents and lets you reply to herdr-core sessions from one window. |
| [**doctorllll/tianshu**](https://github.com/doctorllll/tianshu) | 0 | Shows recent output and status for a selected Herdr machine and terminal. |
| [**mi123567da/hub-panel**](https://github.com/mi123567da/hub-panel) | 0 | Groups local Herdr Core conversations and swarm tasks in a Windows workspace. |
| [**Kayphoon/SuperIU**](https://github.com/Kayphoon/SuperIU) | 0 | Runs coding agents in persistent Linux Herdr Core terminals controlled from a Mac. |
| [**mateuszpalak/hive5**](https://github.com/mateuszpalak/hive5) | 0 | Connects team members to live Herdr Core sessions for observation or control. |
| [**isaacasamoah/voyagershell**](https://github.com/isaacasamoah/voyagershell) | 0 | Combines a collaborative desktop canvas with terminals managed by Herdr Core. |
| [**RUIIIOVO/stoat-ade**](https://github.com/RUIIIOVO/stoat-ade) | 0 | Manages coding agents through Herdr Core and continues conversations on a paired phone. |
| [**williamfzc/tearoom**](https://github.com/williamfzc/tearoom) | 0 | Coordinates Claude Code, Codex and Pi workers through persistent memory and project boards. |
| [**fermat0118/TACT**](https://github.com/fermat0118/TACT) | 0 | Directs a Claude Code supervisor and subagent team across Codex, Gemini, Antigravity, Ollama, and OpenCode inside herdr-core (hc) terminals from a Windows desktop app. Displays live agent progress, supports drag-and-drop file or video inputs, and presents one-click approval cards in Japanese. |

### Windows, Linux and cross-platform desktop clients

*51 projects. Desktop, browser, and TUI clients run Herdr and herdr-core workspaces across Windows, Linux, macOS, and phones.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**sheprd-labs/sheprd**](https://github.com/sheprd-labs/sheprd) | 2,510 | Manages Herdr 1/2 and tmux sessions with bundled herdr-core, Git worktrees, split panes, unified diffs, PRs, browser previews, and mods. |
| [**moonframehq/moonframe**](https://github.com/moonframehq/moonframe) | 160 | Renders Luau desktop apps in Rust and GPUI with live hot-reload for splits, toolbars, explorer, and diffs, plus one-click herdr-core setup. |
| [**sisyphuslabs/doriterm**](https://github.com/sisyphuslabs/doriterm) | 157 | Pipes hc JSON-RPC over a Noise E2EE mesh to sync spaces, panes, and status-grouped agent sessions across Electron, browser PWA, and phones. |
| [**followcat/hc-tui**](https://github.com/followcat/hc-tui) | 126 | Controls herdr-core locally or via SSH in a Rust TUI sharing Herdr configs, with splits, zoom, floating shells, Peek, and SSH image paste. |
| [**qiudaomao/Retty**](https://github.com/qiudaomao/Retty) | 49 | Opens Rex and herdr-core sessions in one desktop client that shares layouts with the Herdr app. |
| [**kanivet-ai/kanivet-oss**](https://github.com/kanivet-ai/kanivet-oss) | 36 | Pairs cluster logs with persistent Herdr terminals and Git reviews in project spaces. |
| [**lukeed/rodeo**](https://github.com/lukeed/rodeo) | 26 | Provides a Rust terminal UI client for herdr-core on Linux and macOS using Herdr TUI keybindings and styling. Shares spaces, tabs, and split panes live with the Herdr app while supporting remote machines, worktrees, popups, copy mode, and Kitty graphics. |
| [**getshepherd/shepherd**](https://github.com/getshepherd/shepherd) | 18 | Tracks Claude Code and Codex wait durations and macOS notification approvals for Herdr workspaces with folded worktrees, diffs, and a file tree. |
| [**moonframehq/moonmux**](https://github.com/moonframehq/moonmux) | 8 | Runs a native Rust and GPUI desktop client on macOS, Linux, and Windows that keeps terminal and coding-agent sessions persistent in herdr-core or tmux. Provides spaces, split panes, an attention-grouped agents sidebar, Files and Changes panels, and live Luau customization. |
| [**Gudals0320/atrium**](https://github.com/Gudals0320/atrium) | 7 | Shows live herdr-core agent terminals and repository states on a Windows infinite canvas. |
| [**atleugim/visr**](https://github.com/atleugim/visr) | 6 | Opens persistent Herdr Core terminals in a native macOS and Windows client. |
| [**miko-mepro/HerTc**](https://github.com/miko-mepro/HerTc) | 5 | Ports Herdr's terminal interface to Herdr Core with split panes and worktree navigation. |
| [**hewel/greentty**](https://github.com/hewel/greentty) | 4 | Groups Herdr Core terminals into split panes and collects agent status updates in an inbox. |
| [**obogoni/playground**](https://github.com/obogoni/playground) | 4 | Pairs Azure DevOps tasks with Git worktrees and persistent Herdr sessions on Windows. |
| [**Krishnapthm/canopy**](https://github.com/Krishnapthm/canopy) | 4 | Puts coding agents, persistent herdr-core terminals, a browser, and an iOS simulator on a Figma-like canvas for macOS and Linux. Connects agents to browsers and simulators, surfaces waiting agents, and keeps sessions running when the window closes. |
| [**jshawnwang/herdr-rtui**](https://github.com/jshawnwang/herdr-rtui) | 3 | Runs herdr-core sessions in a Ratatui terminal client with JavaScript mods and a playable Game Boy demo. |
| [**Maidang1/hergo**](https://github.com/Maidang1/hergo) | 3 | Connects split terminals and Git worktrees to herdr-core on macOS, Windows and Linux. |
| [**neithern/Tinc**](https://github.com/neithern/Tinc) | 3 | Opens Herdr Core sessions alongside Docker terminals on macOS and Linux. |
| [**itsbreaded/plug**](https://github.com/itsbreaded/plug) | 3 | Combines persistent Herdr terminals with Git review on Windows, macOS and Linux. |
| [**TengYangTuoHai/rove**](https://github.com/TengYangTuoHai/rove) | 3 | Keeps local and remote terminals running through herdr-core after closing the desktop window. |
| [**m8/sash**](https://github.com/m8/sash) | 2 | Pairs persistent Herdr agents with a VS Code editor on Linux. |
| [**chansuke/silon**](https://github.com/chansuke/silon) | 2 | Displays live Herdr terminal screens and accepts keyboard input in Silon’s Herdboard. |
| [**weskor/rundr**](https://github.com/weskor/rundr) | 2 | Shows each agent’s terminal beside its file changes on macOS and Linux. |
| [**minifish-org/herdrlet**](https://github.com/minifish-org/herdrlet) | 1 | Resumes remote Herdr Core terminals on Mac, Linux, iPhone and iPad. |
| [**SquashMerge/combine**](https://github.com/SquashMerge/combine) | 1 | Combines terminals across machines with charts and panels built by agents. |
| [**WangsYi/gotta-term**](https://github.com/WangsYi/gotta-term) | 1 | Synchronizes spaces, tabs and agent status with herdr-core from Windows. |
| [**MattFlower/tempest-rs**](https://github.com/MattFlower/tempest-rs) | 1 | Restores Herdr Core terminals alongside editor tabs and Git or Jujutsu workspaces. |
| [**tiendvd01/Herdsman**](https://github.com/tiendvd01/Herdsman) | 1 | Keeps agent conversations, Git worktrees and Herdr Core terminals together for each task. |
| [**mithyer/dogr-desktop**](https://github.com/mithyer/dogr-desktop) | 1 | Groups machines, workspaces and terminals in columns with selectable backends per machine. |
| [**mmarcoschambi/hc-tabs**](https://github.com/mmarcoschambi/hc-tabs) | 0 | Runs Herdr Core in a Windows terminal interface with tabs you can rename, reorder and restore. |
| [**sternelee/HerdrGo**](https://github.com/sternelee/HerdrGo) | 0 | Connects to Herdr Core from a native Go client with floating previews of agent activity. |
| [**oleksa06/herdview**](https://github.com/oleksa06/herdview) | 0 | Puts persistent herdr-core terminals beside a browser you can share with your coding agents. |
| [**sternelee/nanoherdr**](https://github.com/sternelee/nanoherdr) | 0 | Groups herdr-core agents by project folder in a desktop window and highlights blocked sessions. |
| [**SMOKE-19/hc-tui-ko-public**](https://github.com/SMOKE-19/hc-tui-ko-public) | 0 | Provides Korean translations and a source build of the hc-tui terminal client. |
| [**ningw42/Porchlight**](https://github.com/ningw42/Porchlight) | 0 | Organizes local and remote herdr-core terminals by machine in a Windows client. |
| [**Ericsii/ovis-nsh**](https://github.com/Ericsii/ovis-nsh) | 0 | Connects to Ovis to manage herdr-core terminals and files across three desktop platforms. |
| [**eli0shin/horde**](https://github.com/eli0shin/horde) | 0 | Connects macOS and Linux desktops to existing herdr-core terminals using Ghostty. |
| [**ImaginationZ/herdr-chromeos**](https://github.com/ImaginationZ/herdr-chromeos) | 0 | Connects ChromeOS directly to multiple herdr-core machines over SSH using local keys. |
| [**MitosV/MyHerdr**](https://github.com/MitosV/MyHerdr) | 0 | Brings classic Herdr keyboard controls to persistent herdr-core terminals on Linux and macOS. |
| [**skyland-zero/neo-yard**](https://github.com/skyland-zero/neo-yard) | 0 | Pairs persistent herdr-core terminals with an editor and remote file browsing over SSH. |
| [**auron-labs/nominal**](https://github.com/auron-labs/nominal) | 0 | Provisions remote machines with Herdr Core and opens SSH sessions from the desktop. |
| [**FiliArrochada/Fili.Peguwire**](https://github.com/FiliArrochada/Fili.Peguwire) | 0 | Displays running herdr-core sessions in a standalone Avalonia desktop viewer. |
| [**shumco/desktop**](https://github.com/shumco/desktop) | 0 | Finds and opens herdr-core sessions from a Linux desktop sidebar. |
| [**maokai0709-jpg/lunee**](https://github.com/maokai0709-jpg/lunee) | 0 | Pairs coding agent conversations with Git history and persistent Herdr Core terminals. |
| [**hershey1990/sasori**](https://github.com/hershey1990/sasori) | 0 | Groups terminals by machine, project and worktree on Windows 11 ARM64. |
| [**kele-dev/mandor-dev**](https://github.com/kele-dev/mandor-dev) | 0 | Delegates coding tasks to command-line agents in persistent herdr-core terminals on Windows. |
| [**yzgolden86/clideck**](https://github.com/yzgolden86/clideck) | 0 | Reconnects project terminals to Herdr Core after restarting a Windows coding workspace. |
| [**netanelrevah/ide**](https://github.com/netanelrevah/ide) | 0 | Places persistent herdr-core terminals beside a fixed-width code editor and Git controls. |
| [**dawnforge2026/nous**](https://github.com/dawnforge2026/nous) | 0 | Connects machines through a shared hub with persistent Herdr terminals across platforms. |
| [**contursofran/contr-rune**](https://github.com/contursofran/contr-rune) | 0 | Experiments with a GPU-rendered Rust UI client built on Rune for projects, tabs, split terminals, file diffs, and herdr-core agent rows. Integrates contr session hooks while omitting features such as text selection and interactive split actions. |
| [**BTL00/hc-tui**](https://github.com/BTL00/hc-tui) | 0 | Runs an unofficial Rust terminal UI for herdr-core (hc) on Windows, Linux, and macOS that shares live workspaces, tabs, and split layouts with the Herdr desktop and mobile apps. Supports multi-machine SSH or Tailscale trees, predictive echo, Herdr TUI keybindings, and verbatim code-block copying from Claude transcripts. |

### Desktop tray and Linux bar widgets

*11 projects. System-tray, overlay, and Linux bar widgets that surface live Herdr agent states and jump to active panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jankeesvw/omarchy-herdr**](https://github.com/jankeesvw/omarchy-herdr) | 65 | Displays an urgency-colored server badge in the QML Omarchy bar, listing local and saved SSH sessions so clicking any row opens that agent. |
| [**arqueon/dux-herdr-fleet**](https://github.com/arqueon/dux-herdr-fleet) | 2 | Monitors agents across machines and handles requests from a Dux Shell popup. |
| [**Odonno/linux-shells**](https://github.com/Odonno/linux-shells) | 1 | Counts Herdr agents by status in a custom Hyprland desktop widget. |
| [**tekiomo/gnome-herdr-indicator**](https://github.com/tekiomo/gnome-herdr-indicator) | 0 | Marks waiting and finished Herdr agents with different colored dots in the GNOME top bar. |
| [**typhoon1217/omaafk**](https://github.com/typhoon1217/omaafk) | 0 | Overlays live Herdr agent status on Omarchy screensavers across all connected machines. |
| [**irrg/managr**](https://github.com/irrg/managr) | 0 | Shows waiting agents alongside app activity in a macOS dock using Herdr’s mod runtime. |
| [**tuanbinhtran/noctalia-plugins**](https://github.com/tuanbinhtran/noctalia-plugins) | 0 | Previews and launches Herdr Core runs from the Noctalia desktop bar. |
| [**hsanson/omarchy-agent-status**](https://github.com/hsanson/omarchy-agent-status) | 0 | Displays live Herdr Core agent events in the Omarchy desktop bar. |
| [**shu-go/hcagents**](https://github.com/shu-go/hcagents) | 0 | Renders an always-on-top Wails v3 overlay and tray for herdr-app and hc agents with pinned groups and subagent trees to switch tabs or peek. |
| [**jmmaranan/omarchy-herdr-core**](https://github.com/jmmaranan/omarchy-herdr-core) | 0 | Tracks claude, codex, agy, and pi across herdr-app and hc terminals in an Omarchy Quickshell bar, jumping to split panes with Hyprland focus. |
| [**Mor-dev/herdr-agent-monitor**](https://github.com/Mor-dev/herdr-agent-monitor) | 0 | Shows live Herdr TUI and Herdr app agent states in a DankMaterialShell bar widget and focuses an agent on click. |

### iPhone and iPad clients

*22 projects. Native iOS and iPadOS apps connect to Herdr agents over SSH, Tailscale, or LAN for chat and terminal control.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ZingerLittleBee/Heeler**](https://github.com/ZingerLittleBee/Heeler) | 1,067 | Supervises Claude Code and Codex across Herdr TUI, Core, Tmux, and Rex on iOS 18+ with QR pairing, encrypted push, and Live Activities. |
| [**kitknox/rootshell**](https://github.com/kitknox/rootshell) | 972 | Splits browser pages beside remote Herdr Core terminals on iPhone and iPad. |
| [**h3nock/remux**](https://github.com/h3nock/remux) | 563 | Opens remote Herdr Core spaces as iPhone sessions with separate tabs and panes. |
| [**kosumic/whip**](https://github.com/kosumic/whip) | 172 | Connects iPhone, iPad, and Android to Herdr for Claude Code, Codex, OpenCode, Pi, and Antigravity CLI with chat, change review, and opt-in push. |
| [**zhiyao/herdcats**](https://github.com/zhiyao/herdcats) | 11 | Drives Claude, Cursor, and Codex in Herdr TUI or Core on iOS 17+ iPhone and iPad with split views, Compose, dictation, and photo uploads. |
| [**glattziehen/hirte**](https://github.com/glattziehen/hirte) | 10 | Renders Ghostty-powered terminals for herdr-core on iOS 26+ via Secure Enclave or FIDO2 SSH with herdr spaces, tabs, and one-tap prompt replies. |
| [**cunderw/driverr**](https://github.com/cunderw/driverr) | 10 | Connects iPhone and iPad to herdr and tmux over SSH with native SwiftUI views and a Needs You chat approval inbox. |
| [**forsakesoul/palmhelm**](https://github.com/forsakesoul/palmhelm) | 4 | Syncs Claude Code and Codex to iPhone and Mac via Palmhelm Bridge, filtering tool output with queued prompts, mid-turn inserts, and approvals. |
| [**zzulanas/herdr-ios**](https://github.com/zzulanas/herdr-ios) | 3 | Connects iPhones and iPads to Herdr terminals and Claude Code chats over SSH. |
| [**mithyer/dogr**](https://github.com/mithyer/dogr) | 3 | Sets up Collie and herdr-core for pairing with the Dogr iPhone app. |
| [**waycar/waycar-app**](https://github.com/waycar/waycar-app) | 2 | Connects iPhone and iPad users to Herdr, herdr-core, tmux, and Zellij coding agents over SSH and Mosh in a native SwiftUI app. Displays a status-sorted agent console, live terminals, chat view with approval cards, voice dictation, and AI quota gauges. |
| [**thorsten/Kelpie**](https://github.com/thorsten/Kelpie) | 2 | Controls Herdr spaces from an iPad or iPhone over a USB cable alongside a macOS menu-bar app and desktop widget. Shows space states with color-coded buttons, starts or stops agents, and sends alerts when a space needs attention. |
| [**cloudmanic/shellac-swift**](https://github.com/cloudmanic/shellac-swift) | 1 | Organizes Herdr Core terminals into shared projects and split panes across Mac, iPhone and iPad. |
| [**MaroonBrian1928/bergr**](https://github.com/MaroonBrian1928/bergr) | 1 | Delivers agent alerts and conversations to iPhones and iPads from connected machines. |
| [**STRML/kevin**](https://github.com/STRML/kevin) | 1 | Reviews changes and answers agent prompts on a Mac from an iPhone over SSH. |
| [**bojanstef/ciao-host**](https://github.com/bojanstef/ciao-host) | 1 | Connects an iPhone to running coding agents with Herdr Core as a terminal option. |
| [**Moolan-d/yochi**](https://github.com/Moolan-d/yochi) | 1 | Monitors and steers Claude Code, Codex, and Pi sessions managed by herdr-core (hc) from an iPhone SwiftUI app over Tailscale or a self-hosted Cloudflare relay. Renders conversations, permission prompts, Git diffs, and interactive Ghostty terminals with Bark push notifications. |
| [**neelrocketbots/herdz**](https://github.com/neelrocketbots/herdz) | 0 | Turns Claude Code terminals into iPhone chats where you can approve prompts and follow subagents over SSH. |
| [**kfiducia/kelpie**](https://github.com/kfiducia/kelpie) | 0 | Sends actionable agent notifications to iPhone and iPad and opens terminals over SSH. |
| [**partofinc/bleat-apple**](https://github.com/partofinc/bleat-apple) | 0 | Pairs iPhones, iPads and Apple Watches with Herdr Core for remote control. |
| [**belokonandreyka/baran-host**](https://github.com/belokonandreyka/baran-host) | 0 | Routes agent notifications to Mofuro on iOS using Herdr Core terminal addresses. |
| [**digitaltracer/switchboard**](https://github.com/digitaltracer/switchboard) | 0 | Lists Herdr sessions on your phone and starts agents in existing spaces. |

### Android clients

*40 projects. Android apps that monitor Herdr and herdr-core workspaces, inspect terminals or chat feeds, and answer prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**makefunstuff/herdr-android**](https://github.com/makefunstuff/herdr-android) | 23 | Connects to Herdr and herdr-core via SSH QR pairing to sort tasks, view PR checks, answer approval cards, and open terminal or browser panes. |
| [**nimrc/bellterm**](https://github.com/nimrc/bellterm) | 9 | Renders Herdr workspaces and split panes with libghostty-vt over SSH jump hosts, OpenSSH certs, and background needs-input notifications. |
| [**finik/shepherd**](https://github.com/finik/shepherd) | 8 | Auto-detects herdr-core or Herdr TUI sockets over SSH to show a chat-only feed and option pager for Claude Code, Codex, OpenCode, Pi, and muse. |
| [**Captain-Sangam/herdr-remote**](https://github.com/Captain-Sangam/herdr-remote) | 4 | Lets you monitor and unblock Herdr agents on your Mac from Android. |
| [**tajchert/flocket**](https://github.com/tajchert/flocket) | 3 | Connects via ssh host hc connect to federated multi-host machines, pairing a status list with pinch-zoom libghostty terminals and extra keys. |
| [**HoneyPaptan/simple**](https://github.com/HoneyPaptan/simple) | 3 | Runs Claude Code, OpenCode, and Cursor via a Go daemon over Tailscale/LAN pinned TLS with diff review, offline queuing, and Allow/Deny alerts. |
| [**erikfrish/herdline**](https://github.com/erikfrish/herdline) | 2 | Connects Android to Herdr Core over SSH so you can approve requests and steer agents. |
| [**joojunpapa/yorahm**](https://github.com/joojunpapa/yorahm) | 2 | Resumes Claude Code and Codex sessions on Android through Herdr Core over Tailscale. |
| [**BillJr99/HerdrDroid**](https://github.com/BillJr99/HerdrDroid) | 2 | Monitors and controls Herdr coding agents from an Android device over SSH or SSH over WebSocket. Displays agent transcripts, board status, and usage limits while letting users answer prompts, approve commands, and send tasks from a phone. |
| [**vtinev/pocketdevdesk**](https://github.com/vtinev/pocketdevdesk) | 1 | Lists agents on an Android phone and lets you answer approval requests over SSH to Herdr Core. |
| [**Ormus-Solutions/mercurio**](https://github.com/Ormus-Solutions/mercurio) | 1 | Sends photos from Android to remote Herdr terminals and inserts the uploaded path into the prompt. |
| [**solveitag/herdr-ops-android**](https://github.com/solveitag/herdr-ops-android) | 1 | Tracks Herdr agent activity alongside Linear tickets and GitHub pull requests on Android over SSH. |
| [**justinmdickey/herdroid**](https://github.com/justinmdickey/herdroid) | 1 | Lets Android users approve requests or reply to Herdr agents from notifications. |
| [**chenqihao91/heeler-android**](https://github.com/chenqihao91/heeler-android) | 1 | Brings Heeler's agent console to Android for monitoring remote Herdr Core sessions over SSH. |
| [**ffffhx/cliprelay**](https://github.com/ffffhx/cliprelay) | 1 | Streams Herdr terminal output to Android and sends text and navigation keys back. |
| [**trevarj/goatr**](https://github.com/trevarj/goatr) | 1 | Connects Android 10+ devices to herdr-core via E2E iroh tunnels or pinned SSH, bundling a Zagal client, desktop pairing bridge, and Nix flake. |
| [**vampik33/shellherd**](https://github.com/vampik33/shellherd) | 1 | Connects an Android phone over SSH or mosh to monitor Herdr TUI and herdr-core agents, stream live pane output, and read Claude Code or Codex chats. Supports starting and closing spaces and agents, running slash commands and skills, and receiving notifications when agents finish or block. |
| [**XicuM/herdr-mobile**](https://github.com/XicuM/herdr-mobile) | 1 | Monitors Herdr agents from several machines in an Android and Linux client, streams interactive terminals, and sends background alerts when an agent needs input. Talks to the herdr-bridge daemon over Tailscale or SSH. |
| [**werlang/herdr-whistl**](https://github.com/werlang/herdr-whistl) | 1 | Provides a minimalist Kotlin and Jetpack Compose Android client that connects directly to herdr-core (hc) over SSH without servers or telemetry. Organizes machines, spaces, and blocked agents alongside a live terminal view and sticky-Ctrl shortcut bar. |
| [**chagretes/rebanho**](https://github.com/chagretes/rebanho) | 0 | Connects Android to Herdr Core over SSH and opens images referenced in terminal output. |
| [**rarce/wooloo-android**](https://github.com/rarce/wooloo-android) | 0 | Streams Herdr Core terminals to Android over SSH with scrollback and full-screen image previews. |
| [**yDog-1/kelpi**](https://github.com/yDog-1/kelpi) | 0 | Combines agent chat and a built-in terminal in a native Android client for Herdr Core. |
| [**chainlinn/Anywhere**](https://github.com/chainlinn/Anywhere) | 0 | Connects an Android terminal to remote herdr-core sessions over SSH without installing a companion server. |
| [**chmouel/chouterm**](https://github.com/chmouel/chouterm) | 0 | Reopens remote Herdr terminals over SSH in an Android client built with libghostty. |
| [**johtok/collie**](https://github.com/johtok/collie) | 0 | Pins and renames Herdr sessions on Android and syncs those changes through Herdr Core labels. |
| [**rhdtl78/dori-kiosk**](https://github.com/rhdtl78/dori-kiosk) | 0 | Shows Herdr Core activity on an Android kiosk for answering Dori questions. |
| [**xx025/herdr-pocket**](https://github.com/xx025/herdr-pocket) | 0 | Resumes remote Herdr Core sessions and sends prompts from Android over SSH. |
| [**akbxr/herdsman**](https://github.com/akbxr/herdsman) | 0 | Lets Android users answer Mac agents and resume Herdr tasks remotely. |
| [**Durvesh717/moshlet**](https://github.com/Durvesh717/moshlet) | 0 | Streams Herdr panes over SSH to Android phones and tablets. |
| [**HarshaSomaraju/MyHerdr**](https://github.com/HarshaSomaraju/MyHerdr) | 0 | Opens Herdr agent chats and terminals from an Android device. |
| [**lxblvs/manta-herdr**](https://github.com/lxblvs/manta-herdr) | 0 | Adapts Herdr Mobile for handwritten messages on Supernote Manta e-ink tablets. |
| [**chaochaoxiaochao/HeelerAndroid**](https://github.com/chaochaoxiaochao/HeelerAndroid) | 0 | Opens live Herdr Core terminals and Git diffs on Android over SSH. |
| [**rocketpuncher1000/codewip-releases**](https://github.com/rocketpuncher1000/codewip-releases) | 0 | Lets Android users answer agents running in a Windows Herdr Core workspace. |
| [**wangyuzhao0118-sketch/kiminai-phone**](https://github.com/wangyuzhao0118-sketch/kiminai-phone) | 0 | Connects Android chats to Antigravity running persistently on a Mac through Herdr. |
| [**iamwehi/kelpie**](https://github.com/iamwehi/kelpie) | 0 | Monitors and controls Herdr agents across machines from Android over SSH. |
| [**Osc100/zagal**](https://github.com/Osc100/zagal) | 0 | Connects Android phones and tablets to herdr-core machines over SSH with a native layout modeled after the Herdr app and a Ghostty VT terminal. Groups agents across multiple hosts by attention state, manages spaces, tabs, and worktrees, and forwards notifications and pasted files or photos. |
| [**enzodevs/openherdr**](https://github.com/enzodevs/openherdr) | 0 | Monitors and answers Claude Code, Codex, and Pi agents across Herdr TUI and herdr-core hosts from a native Android app over SSH. Includes a structured chat view over SFTP, inline one-tap prompt replies, interactive terminals, file uploads, and on-device voice dictation. |
| [**gongitsune/herdr-mobile**](https://github.com/gongitsune/herdr-mobile) | 0 | Connects to herdr-core (hc) hosts over SSH from a native Kotlin and Jetpack Compose Android client using the framed generation-1 binary protocol. Streams interactive terminals via Termux views, verifies SSH host key fingerprints, and organizes spaces, tabs, and subagents in a tree drawer. |
| [**qapquiz/herdm**](https://github.com/qapquiz/herdm) | 0 | Connects to remote herdr-core terminals from a native Kotlin and NDK Android terminal emulator built on libghostty-vt. Lists live sessions with OSC 7501 agent status over SSH and supports attaching, resizing, and Mosh transport. |
| [**toto-castaldi/android-dektop-mode-herdr-app**](https://github.com/toto-castaldi/android-dektop-mode-herdr-app) | 0 | Provides a native Android Desktop Mode client in Kotlin and Compose that connects over SSH to local and remote herdr-core hosts. Manages spaces, tabs, panes, and agent status on an external monitor with keyboard shortcuts and herdr-app-style agent navigation commands. |

### Cross-platform mobile clients and relays

*31 projects. iOS and Android clients with optional desktop or web views that reach coding agents via direct links, tunnels, or relays.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ovis-sh/ovis**](https://github.com/ovis-sh/ovis) | 2,510 | Connects a phone or browser to Herdr Core so you can answer coding agents remotely. |
| [**nwverse/persona**](https://github.com/nwverse/persona) | 854 | Drives Claude Code, Codex, OpenCode, Pi, DSH, and Antigravity CLI across Herdr, Orca, Paseo, and Cindy with one-tap approvals and handoffs. |
| [**farlume/termish**](https://github.com/farlume/termish) | 533 | Lists remote Herdr terminals over SSH and attaches to a selected session on Android or iOS. |
| [**goat-si/goat**](https://github.com/goat-si/goat) | 227 | Bundles herdr-core with the server for supervising coding agents across desktop and mobile. |
| [**Rinai-R/omp-mobile**](https://github.com/Rinai-R/omp-mobile) | 11 | Opens running OMP sessions on your phone while preserving their Herdr terminals. |
| [**qiudaomao/retty-mobile**](https://github.com/qiudaomao/retty-mobile) | 10 | Connects phones and tablets to remote Herdr Core terminals over SSH. |
| [**Crosery/herdr-pocket**](https://github.com/Crosery/herdr-pocket) | 9 | Links Claude Code, Codex, Gemini CLI, OpenCode, and OMP over encrypted P2P to a split chat/xterm workbench with worktrees and voiceprint lock. |
| [**osuki-dev/muqun-desktop**](https://github.com/osuki-dev/muqun-desktop) | 8 | Connects Muqun on your phone directly to terminals running on the desktop gateway’s bundled Herdr Core. |
| [**matheusb432/mimux**](https://github.com/matheusb432/mimux) | 6 | Uses herdr-core to keep Linux agent sessions available from desktop and phone. |
| [**Local1stDotApp/muxview**](https://github.com/Local1stDotApp/muxview) | 5 | Lets you follow and answer Herdr Core agents from iOS, Android, a browser or Feishu. |
| [**juanibiapina/herdr-mobile**](https://github.com/juanibiapina/herdr-mobile) | 3 | Controls Claude Code and Pi over SSH via herdr-core connect using ~/.ssh/authorized_keys, with JavaScript UI mods on Android (not yet iOS). |
| [**0xharkirat/herdr_mobile**](https://github.com/0xharkirat/herdr_mobile) | 3 | Monitors herdr-core agents from iOS and Android over SSH using hc connect, listing blocked agents first so you can read screens and reply from your phone. Includes a Herdr app Phone mod for one-time QR code pairing over local Wi-Fi or Tailscale. |
| [**sacalito/herdr-app**](https://github.com/sacalito/herdr-app) | 2 | Connects iOS and Android to Herdr terminals and agent chats over SSH. |
| [**hmob-app/aws-relay**](https://github.com/hmob-app/aws-relay) | 1 | Deploys a private AWS relay that connects Hmob to Herdr sessions without opening ports on the host. |
| [**xdgetech/muxa**](https://github.com/xdgetech/muxa) | 1 | Reconnects phones and tablets to labeled herdr-core terminals after daemon restarts. |
| [**ruddr-sh/ruddr**](https://github.com/ruddr-sh/ruddr) | 1 | Surfaces decisions from herdr-core agents on desktop and mobile devices. |
| [**FaintGhost/herdr-nsgo**](https://github.com/FaintGhost/herdr-nsgo) | 1 | Manages Claude Code, Codex, Antigravity, Pi, and OMP in pure Go + NSGo v0.4 with Chat and VT terminal views, Git diffs, and Ed25519 TOFU keys. |
| [**yudelsuarez/Remote-Shell**](https://github.com/yudelsuarez/Remote-Shell) | 1 | Connects iPhone and Android devices over SSH to machines running herdr-core (hc) to monitor and drive coding agents. Displays pane layout maps, interactive terminals with inline images, live voice dictation, and spoken reply playback. |
| [**islee23520/gild**](https://github.com/islee23520/gild) | 0 | Connects a Herdr chat layout to Gild’s mobile clients through a relay you can host yourself. |
| [**stunfollow/termperch**](https://github.com/stunfollow/termperch) | 0 | Streams Herdr Core terminals to a HarmonyOS phone and lets you switch between computers. |
| [**verf1x/herdr-kit-mobile**](https://github.com/verf1x/herdr-kit-mobile) | 0 | Lets you review changes and resume Herdr Kit conversations from Android or a mobile browser. |
| [**Zllf/Herdmony**](https://github.com/Zllf/Herdmony) | 0 | Connects HarmonyOS phones and tablets to Herdr over SSH to check progress and answer agents. |
| [**ryzn0518/agentpocket**](https://github.com/ryzn0518/agentpocket) | 0 | Connects iOS and Android devices to local and remote Herdr agents through a paired NetBird hub. |
| [**verf1x/herdr-kit-relay**](https://github.com/verf1x/herdr-kit-relay) | 0 | Relays encrypted messages between Herdr Kit desktops and a mobile web client through SSH connections. |
| [**sigoai/sigo**](https://github.com/sigoai/sigo) | 0 | Connects desktop, mobile and browser clients to persistent herdr-core terminals. |
| [**hyperfocuslab/sheltie**](https://github.com/hyperfocuslab/sheltie) | 0 | Streams Herdr Core terminals to Sheltie phones and sends keystrokes back. |
| [**shuguangnet/herdr-bot**](https://github.com/shuguangnet/herdr-bot) | 0 | Routes direct messages and group mentions to agents in Herdr Core terminals. |
| [**woremacx/ovis**](https://github.com/woremacx/ovis) | 0 | Lets you reply to Herdr agents from a phone, desktop or browser. |
| [**powtick/cove**](https://github.com/powtick/cove) | 0 | Controls Herdr agents across machines from desktop and iPhone through a shared hub. |
| [**0xroylee/herdr-mobile-app**](https://github.com/0xroylee/herdr-mobile-app) | 0 | Pairs an Expo client with a Bun bridge for herdr-core and herdr-app agents via Tailscale Serve HTTPS or a Noise-protected Cloudflare Tunnel. |
| [**zog-tech/herdling**](https://github.com/zog-tech/herdling) | 0 | Monitors and steers Claude Code, Codex, Pi, OpenCode, omp, and Gemini CLI agents running under herdr-core from an iOS and Android app over SSH. Pairs with a Rust companion daemon (herdlingd) to provide a status-grouped board, chat view, live terminal, and notifications. |

### macOS menu bar agent trackers

*19 projects. Swift macOS menu bar trackers that surface Herdr agent states and jump straight to agent panes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**minchenlee/c9watch**](https://github.com/minchenlee/c9watch) | 144 | Tracks agent launches and messages between Herdr terminals in a Mac dashboard using session transcripts. |
| [**runta-dev/fennec**](https://github.com/runta-dev/fennec) | 40 | Tracks local Herdr agents alongside cloud sessions in the Fennec menu bar on macOS. |
| [**lucax88x/wentsketchy**](https://github.com/lucax88x/wentsketchy) | 8 | Shows local and remote Herdr agents as status indicators in SketchyBar. |
| [**JinJieBeWater/herdling**](https://github.com/JinJieBeWater/herdling) | 5 | Tracks Herdr TUI and herdr-core streams in a SwiftUI/AppKit menu bar app, rolling up sub-agents and jumping to Herdr, Ghostty 1.4+, or Kero. |
| [**olohmann/herdr-core-bar**](https://github.com/olohmann/herdr-core-bar) | 2 | Subscribes to local and remote herdr-core events on macOS 27+ for 8 agents with Copilot credits, shared read state, and Recent/By Space sort. |
| [**Jrecos/HerdrBar**](https://github.com/Jrecos/HerdrBar) | 1 | Displays braille spinner, !N, and ✓N indicators on macOS 14+ with 5 grouped states, remote machine/task/age rows, and Reduce Motion support. |
| [**akiarostami/herdbar**](https://github.com/akiarostami/herdbar) | 1 | Tracks Claude Code on macOS 15+ with color-coded counts, expandable messages, custom banners, per-kind sounds, and per-agent mute rules. |
| [**reeeeeee-dev/herdr-menubar**](https://github.com/reeeeeee-dev/herdr-menubar) | 1 | Monitors Herdr app and herdr-core agents from a native macOS menu bar item with working and blocked counts. Lists spaces and agents to jump straight to a pane, opens new tabs, and starts or stops herdr-core. |
| [**shrimalmadhur/agentbar**](https://github.com/shrimalmadhur/agentbar) | 0 | Tracks Claude Code and Codex sessions from Herdr Core in the macOS menu bar. |
| [**trihargianto/herdr-bar**](https://github.com/trihargianto/herdr-bar) | 0 | Shows which Herdr agents need attention and how long each has been working in the Mac menu bar. |
| [**marek-nogiec/barkley**](https://github.com/marek-nogiec/barkley) | 0 | Lists Claude Code terminals by Herdr space in a Mac launcher. |
| [**etoundi2nd/agents-bar**](https://github.com/etoundi2nd/agents-bar) | 0 | Launches selected Claude Code accounts in Herdr tabs from the Mac menu bar. |
| [**pow-paulinho/cc-app**](https://github.com/pow-paulinho/cc-app) | 0 | Launches Claude in herdr-core and tracks agents from the Mac menu bar. |
| [**walkerthecreator/fleet**](https://github.com/walkerthecreator/fleet) | 0 | Lists running Herdr agents in the Mac menu bar without starting the core. |
| [**Nugkta/monita**](https://github.com/Nugkta/monita) | 0 | Tracks local and remote Herdr agents from the macOS menu bar. |
| [**zouyonghe/mirai**](https://github.com/zouyonghe/mirai) | 0 | Identifies Herdr as the host for agent approval requests in the macOS menu bar. |
| [**alex-devdone/raycast-herdr-status-bar**](https://github.com/alex-devdone/raycast-herdr-status-bar) | 0 | Shows Herdr agent states, token use, and session duration in the Raycast menu bar. |
| [**nedzib/herdr-corner**](https://github.com/nedzib/herdr-corner) | 0 | Monitors herdr-core coding agents from the macOS menu bar with a color-coded status dot and agent count. Opens a popover listing each agent's task, project, state, and recent terminal output with quick copy and folder actions. |
| [**koszcz/flip**](https://github.com/koszcz/flip) | 0 | Replaces Command+Tab on macOS with a filterable window switcher in the menu bar that queries herdr-core (hc) to show blocked, done, or working agent status per Herdr window. Supports pinning and launching named Herdr app instances. |

### macOS notch panels and floating widgets

*15 projects. MacBook notch panels and floating overlays for watching, focusing, and answering Herdr agents.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**ixjosemi/Moonglade**](https://github.com/ixjosemi/Moonglade) | 34 | Displays running, waiting, and blocked counts in a liquid-glass notch or pill with Metal ripple, Herdr/Ghostty/tmux focus, rename, and kill. |
| [**monotykamary/reflex**](https://github.com/monotykamary/reflex) | 18 | Routes requests to Herdr agents from a Mac sidebar or phone. |
| [**speardragon/herdr-island**](https://github.com/speardragon/herdr-island) | 5 | Expands in 0.1s from a macOS 13+ notch or menu bar with breathing edge glows to approve permissions and answer AskUserQuestion prompts. |
| [**kpostaagasi/bloodynotch**](https://github.com/kpostaagasi/bloodynotch) | 1 | Shows remote Herdr Core agents alongside local sessions in the MacBook notch. |
| [**maheshauti96/Limbo**](https://github.com/maheshauti96/Limbo) | 1 | Jumps from a floating Mac session list to the matching Claude terminal in Herdr. |
| [**MomoChenisMe/flockbell**](https://github.com/MomoChenisMe/flockbell) | 0 | Shows which Herdr agents are waiting, working or finished in the MacBook notch. |
| [**namlesz/herdr-status-overlay**](https://github.com/namlesz/herdr-status-overlay) | 0 | Floats local and remote Herdr agent status above other macOS windows. |
| [**Jiashu-Wang-39/herdr-setup**](https://github.com/Jiashu-Wang-39/herdr-setup) | 0 | Shows Claude and Codex activity as characters or dots above other macOS windows. |
| [**brianmainake/herdr-dock**](https://github.com/brianmainake/herdr-dock) | 0 | Shows agent conversations in a Mac desktop dock and accepts replies. |
| [**DaDioDa/Herdr-Capri**](https://github.com/DaDioDa/Herdr-Capri) | 0 | Shows Herdr agents that need attention in the Mac notch. |
| [**zackzhou-work/spark-go**](https://github.com/zackzhou-work/spark-go) | 0 | Shows live Pi session status on macOS using the local herdr-core socket. |
| [**Hariketsu/herdr-perch**](https://github.com/Hariketsu/herdr-perch) | 0 | Colors a macOS 14+ Apple-silicon notch pixel by urgency, peeks stacked cards, groups 4 states on hover, and focuses Herdr TUI or app on click. |
| [**cagriy/herdr-notch-releases**](https://github.com/cagriy/herdr-notch-releases) | 0 | Distributes Herdr Notch macOS DMG installers via GitHub Releases (latest v2.3.0) and hosts appcast.xml and appcast-v2.xml update feeds. |
| [**mkdir-run-dev/herdr-status-notch**](https://github.com/mkdir-run-dev/herdr-status-notch) | 0 | Displays Herdr TUI and Herdr app workspace bottleneck chips in the macOS menu bar alongside a floating notch panel listing spaces, tabs, and active models. Clicking any chip or row brings Herdr.app or Rex forward and focuses the target workspace. |
| [**vietdv277/alfred-herdr**](https://github.com/vietdv277/alfred-herdr) | 0 | Adds an Alfred 6 workflow for macOS to list Herdr app agents by attention state, jump straight to blocked panes, and send quick replies without leaving the current app. Includes a floating live-updating panel and optional macOS notification banners. |

### Web workbenches and agent boards

*34 projects. Browser status boards and web workbenches for tracking, answering, and jumping to local or remote Herdr agent sessions.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**IvoryHeart/herdr-world**](https://github.com/IvoryHeart/herdr-world) | 136 | Aggregates local and SSH Herdr hosts on desktop or phone to monitor and answer agents across Town, Board, Spaces, Files, Changes, and Chat. |
| [**fivetaku/whosup**](https://github.com/fivetaku/whosup) | 47 | Tracks local Herdr, Ovis, and Claude Code panes on a board, flagging needs-input, active, quiet, or finished states to jump to a pane on click. |
| [**normannoble/GoAgentic**](https://github.com/normannoble/GoAgentic) | 34 | Starts Claude agents in the current Herdr space from a web dashboard. |
| [**ryanlanciaux/agent-feed**](https://github.com/ryanlanciaux/agent-feed) | 8 | Delegates threaded feed requests to parallel workers running in Herdr Core. |
| [**Akshitzz/pikka**](https://github.com/Akshitzz/pikka) | 4 | Tracks Claude Code permission requests across machines using Herdr terminal labels. |
| [**ChrisSku/briardr**](https://github.com/ChrisSku/briardr) | 2 | Steers Herdr, Claude Code, and Codex agents in a PWA with live terminal peeking, file/PDF views, Git diff comments, dev Preview, and Web Push. |
| [**Lineance/studyboard**](https://github.com/Lineance/studyboard) | 1 | Launches study agents from Herdr templates alongside an Obsidian revision dashboard. |
| [**JayCJP/DevTaskConsole**](https://github.com/JayCJP/DevTaskConsole) | 1 | Opens each TAPD story’s development service in a dedicated Herdr tab. |
| [**tonylampada/aimeros**](https://github.com/tonylampada/aimeros) | 1 | Pairs each Herdr space’s conversation with live terminal panes in a browser. |
| [**ezjones/repodash**](https://github.com/ezjones/repodash) | 1 | Shows all git repositories as live cards with status, unpushed commits, GitHub issues, and waiting agents, in the terminal or browser. Opens as its own tab in Herdr and jumps into a repo. |
| [**jan5o7o/hc-watchtower**](https://github.com/jan5o7o/hc-watchtower) | 1 | Runs a self-hosted Bun web board that tracks projects, worktree cards, and Pi coding agents across every machine connected to herdr-core (hc). Lets you watch runs and attach to live terminals from a desktop or phone browser. |
| [**joeysys/herdrem**](https://github.com/joeysys/herdrem) | 0 | Lets you approve agents, browse files and review Git changes from a browser connected to Herdr Core. |
| [**EncoreMelody/agents-chat**](https://github.com/EncoreMelody/agents-chat) | 0 | Brings Herdr agents into a local group chat where mentions route tasks to individual sessions. |
| [**ng-organization/orca-board**](https://github.com/ng-organization/orca-board) | 0 | Coordinates multiple coding assistants through a local board backed by Herdr Core. |
| [**ChristinaHyh/herdr-core-UI**](https://github.com/ChristinaHyh/herdr-core-UI) | 0 | Turns live herdr-core sessions into browser chats where you can answer agents. |
| [**MondoBoricua/MT3K-AGENT-OS**](https://github.com/MondoBoricua/MT3K-AGENT-OS) | 0 | Runs agents in Herdr terminals from a web dashboard with a knowledge graph. |
| [**sacalito/herdr-web**](https://github.com/sacalito/herdr-web) | 0 | Displays Herdr spaces, agents and live terminals in a browser. |
| [**hokita/meerkat**](https://github.com/hokita/meerkat) | 0 | Monitors Herdr sessions in a local web dashboard organized by project. |
| [**RitchieLeung/shepherd**](https://github.com/RitchieLeung/shepherd) | 0 | Manages local and remote coding sessions through Herdr Core in DSH Web. |
| [**davidliyutong/veldr**](https://github.com/davidliyutong/veldr) | 0 | Connects remote herdr-core terminals and project files through a self-hosted web IDE. |
| [**kaiserdrake/niu-heimar**](https://github.com/kaiserdrake/niu-heimar) | 0 | Hosts a browser IDE with persistent herdr-core terminals and multiple coding agents. |
| [**virus11456/herdr-workbench**](https://github.com/virus11456/herdr-workbench) | 0 | Dispatches work through a lead agent from a web dashboard hosted on Mac. |
| [**WAWLixiong/DebugPlatform**](https://github.com/WAWLixiong/DebugPlatform) | 0 | Distributes debugging tasks and attached logs across Herdr Core agents. |
| [**NAMEWTA/huhu**](https://github.com/NAMEWTA/huhu) | 0 | Organizes Herdr Core terminals by machine, space and session beside a Markdown vault. |
| [**ryg40/tenant-pi-roam-core**](https://github.com/ryg40/tenant-pi-roam-core) | 0 | Starts herdr-core to host persistent terminals in the Pi Roam web interface. |
| [**sivenDev/icrew**](https://github.com/sivenDev/icrew) | 0 | Lets you chat with agents running on local or remote herdr-core machines. |
| [**Ling0925/forge-nsh**](https://github.com/Ling0925/forge-nsh) | 0 | Connects a browser workspace to remote herdr-core machines over SSH. |
| [**alexzhu778/codinghub**](https://github.com/alexzhu778/codinghub) | 0 | Hosts persistent Herdr terminals and agent status in a Linux web workbench. |
| [**ZDreamer2/forge**](https://github.com/ZDreamer2/forge) | 0 | Discovers local agents through the herdr-core socket for a browser-based changes viewer. |
| [**AydarLukmanov/messenger-core**](https://github.com/AydarLukmanov/messenger-core) | 0 | Displays herdr-core terminals alongside messages, projects and tasks in a local web app. |
| [**u7chan/hwcx**](https://github.com/u7chan/hwcx) | 0 | Manages multiple agents running in herdr-core terminals through a browser dashboard. |
| [**yarek-huang/LuWu**](https://github.com/yarek-huang/LuWu) | 0 | Combines project assignments and herdr-core terminals in browser and Electron workspaces. |
| [**AntSan813/cuddy**](https://github.com/AntSan813/cuddy) | 0 | Embeds live Herdr terminals in a dashboard for approving blocked agents across worktrees. |
| [**las-pinter/dandelion**](https://github.com/las-pinter/dandelion) | 0 | Displays live Herdr conversations and approval requests in a self-hosted web dashboard. |

### Phone web dashboards and chat apps

*32 projects. Phone-friendly web dashboards, chat UIs, and control pads for monitoring Herdr agents and replying to prompts remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**AltanS/collie**](https://github.com/AltanS/collie) | 1,797 | Tracks Claude Code, Codex, and OpenCode in an installable PWA with push alerts, tappable prompts, git diffs, and WalkyTalky messaging. |
| [**luiscleto/shepherdr**](https://github.com/luiscleto/shepherdr) | 28 | Monitors Herdr TUI and desktop spaces by status, opens real terminals, and previews, downloads, or deletes files via shepherdr share. |
| [**lntvan166/paddock**](https://github.com/lntvan166/paddock) | 8 | Triages Herdr agents as needs-you, working, or idle in a PWA with slash autocomplete, push or Telegram alerts, and HTML, PDF, or image viewing. |
| [**arcnessai/arcdr**](https://github.com/arcnessai/arcdr) | 6 | Mirrors Herdr's sidebar tree, stage colors, spaces, tabs, and Claude Code mod annotations in a PWA with QR pairing and tap-to-answer replies. |
| [**AnnasCookies/bordr**](https://github.com/AnnasCookies/bordr) | 6 | Renders 7 harnesses in a push PWA as split-pane terminals or chat with folded tool calls and VS Code highlighting, pinning blocked agents. |
| [**lru0612/herdr-mobile**](https://github.com/lru0612/herdr-mobile) | 3 | Continues Pi and Antigravity conversations in a mobile browser connected to Herdr Core. |
| [**Yubo-Cao/thyra**](https://github.com/Yubo-Cao/thyra) | 2 | Opens Herdr Core terminals and agent conversations in a browser or a phone’s home screen web app. |
| [**bborn/afkterm**](https://github.com/bborn/afkterm) | 2 | Streams Herdr terminals to a phone browser over Tailscale with Claude chat controls. |
| [**Lapis0875/herdr-relay**](https://github.com/Lapis0875/herdr-relay) | 2 | Runs Herdr app layouts and mods on a Mac and streams them over Tailscale to a PWA on an iPad, iPhone, or Android device. Lets you switch views, run mod commands, type into terminals, and get push notifications when an agent finishes. |
| [**FL-Penly/mobile-terminal**](https://github.com/FL-Penly/mobile-terminal) | 1 | Serves herdr-core terminals to phone browsers from a single Rust executable. |
| [**yjacket/omo-inbox**](https://github.com/yjacket/omo-inbox) | 1 | Collects pending agent questions on your phone and returns answers to Herdr sessions. |
| [**sroberts/tally**](https://github.com/sroberts/tally) | 1 | Presents Herdr TUI and desktop agents as a home-screen control pad with lit approval keys for Claude Code from a background login service. |
| [**fangwangme/Pigeon**](https://github.com/fangwangme/Pigeon) | 1 | Puts Herdr agents on your phone as a web app for Claude Code, Codex, OpenCode, Antigravity, and pi. Shows which agent is working or waiting, reads transcripts, answers prompts, and queues messages. |
| [**ashrodan/herdr-monitor**](https://github.com/ashrodan/herdr-monitor) | 1 | Serves a phone-first web app that lists Herdr agents by state, renders Claude Code, omp, and pi chats, and lets you answer agent questions. Sends push notifications as a PWA and shows open pull requests per space. |
| [**spacecodee/spacee-herdr-bridge**](https://github.com/spacecodee/spacee-herdr-bridge) | 1 | Serves a Go WebSocket bridge and embedded mobile PWA over Tailscale to access herdr-core terminals and coding agents from a phone. Supports Claude Code, Codex, OpenCode, and Pi chat transcripts, permission prompts, git diffs, image attachments, and Web Push alerts. |
| [**spacecodee/spacee-herdr-frontend**](https://github.com/spacecodee/spacee-herdr-frontend) | 1 | Provides the Angular and xterm.js installable phone PWA served by spacee-herdr-bridge for interacting with herdr-core terminals and coding agents. Renders Claude Code, Pi, Codex, and OpenCode sessions as chats with approval buttons, git diff views, and a touch terminal. |
| [**NishanthShankar/herdr-pages-web**](https://github.com/NishanthShankar/herdr-pages-web) | 0 | Streams live Herdr terminals from your Mac to a phone over Tailscale and lets you reply from each project page. |
| [**kijung4290/herdr-iphone-remote**](https://github.com/kijung4290/herdr-iphone-remote) | 0 | Controls Windows Herdr terminals from an iPhone browser over Tailscale and streams their live output. |
| [**yinheli/herdr-web**](https://github.com/yinheli/herdr-web) | 0 | Surfaces agents awaiting replies in a phone browser connected to Herdr Core. |
| [**jamessu1201/herdr-mobile**](https://github.com/jamessu1201/herdr-mobile) | 0 | Groups agent chats and read-only terminals by space on a phone. |
| [**yankewei/herdr-pwa**](https://github.com/yankewei/herdr-pwa) | 0 | Pairs a phone web app with Herdr Core through a desktop mod. |
| [**JoshBailey/hurrdurr**](https://github.com/JoshBailey/hurrdurr) | 0 | Opens Pi conversations from Herdr Core on your phone for reviewing diffs and replying. |
| [**smotastic/pocket-comms**](https://github.com/smotastic/pocket-comms) | 0 | Lets you read and steer Herdr Core agents from a phone browser. |
| [**ChyuWei/argali**](https://github.com/ChyuWei/argali) | 0 | Shows live herdr-core agent sessions in a mobile browser or desktop window. |
| [**fripig/myAgent**](https://github.com/fripig/myAgent) | 0 | Shows live Claude Code sessions across machines and accepts replies from a phone browser. |
| [**zanetagebka/agent-control**](https://github.com/zanetagebka/agent-control) | 0 | Lets you supervise sandboxed Codex and Antigravity runs from your phone through Herdr. |
| [**f-slg/ubuntu-iphone-suite**](https://github.com/f-slg/ubuntu-iphone-suite) | 0 | Sends commands to Ubuntu agents from an iPhone through a Herdr web app. |
| [**baessu/herdr-chat**](https://github.com/baessu/herdr-chat) | 0 | Serves a Tailscale-only web app from your Mac that renders local and connected herdr-core (hc) terminals for Claude Code, Codex, OpenCode, and Antigravity as phone-friendly chat threads. Supports one-tap prompt approvals, permission-mode switching, file uploads, web push alerts, and optional browser tab viewing. |
| [**danielmiralles/herdeck**](https://github.com/danielmiralles/herdeck) | 0 | Turns a tablet or phone into a Stream Deck-style PWA showing live agent tiles across Herdr TUI and herdr-app hosts over local or SSH-tunneled sockets. Lets users filter by space, inspect output, send replies in Herdr TUI, and tap any tile to focus its terminal. |
| [**jaygz316/termix-plugin-herdr**](https://github.com/jaygz316/termix-plugin-herdr) | 0 | Adds a Termix SSH plugin for driving herdr-core (hc) and Herdr TUI sessions from desktop or mobile browsers. Converts touch gestures into mouse input and adds a mobile key bar plus a workspace, tab, pane, and agent navigator. |
| [**syxc/alma-herdr-web**](https://github.com/syxc/alma-herdr-web) | 0 | Provides a mobile web terminal client for both herdr-core and Herdr TUI with status-grouped agent lists, live output, key controls, and phone-friendly wrapping modes. Connects directly to a local Node agent or over an end-to-end encrypted Alma relay via QR code. |
| [**VespeneLabs/herdr-pwa**](https://github.com/VespeneLabs/herdr-pwa) | 0 | Streams live herdr-core (hc) agent status and terminal screens to an installable phone web app over LAN or Tailscale. Lets you read output, reply, tap prompt keys, stop agents, and receive Web Push notifications without cloud relays or accounts. |

### Self-hosted web terminals and session sharing

*17 projects. Self-hosted web terminals and mobile relays share and control Herdr and herdr-core sessions remotely.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**0cv/herdr-mobile-relay**](https://github.com/0cv/herdr-mobile-relay) | 418 | Relays multi-machine Herdr, herdr-core, herdr-app, and OpenCode agents to a phone web app via WebRTC, Cloudflare Tunnel, or Tailscale. |
| [**lamngockhuong/termote**](https://github.com/lamngockhuong/termote) | 87 | Streams Herdr, herdr-core, Claude Code, Codex, OpenCode, and GitHub Copilot to a desktop/mobile PWA with a TUI plugin to open and share panes. |
| [**afloury/wherdr**](https://github.com/afloury/wherdr) | 22 | Connects to herdr-core via HC_SOCKET for live terminals, transcripts, one-tap replies, project boards, autopilot workflows, and Web Push. |
| [**MaximilianKhan/openbeast**](https://github.com/MaximilianKhan/openbeast) | 9 | Keeps agents running in herdr-core between visits to the phone console. |
| [**lightless233/limpet**](https://github.com/lightless233/limpet) | 3 | Serves Linux and WSL2 Herdr Core terminals to desktop and mobile browsers. |
| [**DanielFGray/herdr-web**](https://github.com/DanielFGray/herdr-web) | 2 | Opens Herdr spaces, tabs and panes in desktop and mobile browsers. |
| [**nick1udwig/libertty**](https://github.com/nick1udwig/libertty) | 2 | Runs a native-PTY mobile terminal on Linux and Apple Silicon macOS with shell-aware dictation repair, Herdr control, and completion alerts. |
| [**QwerTayu/herdr-web-app**](https://github.com/QwerTayu/herdr-web-app) | 1 | Opens Herdr Core terminals in a browser with the spaces, tabs and splits from your desktop. |
| [**hundredeyed/argus-terminals**](https://github.com/hundredeyed/argus-terminals) | 1 | Exposes persistent Herdr Core terminals through Argus HTTP and WebSocket connections. |
| [**ca-x/lazycat-neko-webshell**](https://github.com/ca-x/lazycat-neko-webshell) | 1 | Reconnects browser users to Herdr Core sessions with saved tabs and split layouts. |
| [**vineetshaw2008-bot/hernpx**](https://github.com/vineetshaw2008-bot/hernpx) | 0 | Opens Herdr Core terminals in browser splits with agent status and activity logs. |
| [**garryliun/herdr-core-web**](https://github.com/garryliun/herdr-core-web) | 0 | Opens Herdr Core terminals in a browser styled like the desktop app. |
| [**N6LKA/LCARS-HERDR**](https://github.com/N6LKA/LCARS-HERDR) | 0 | Runs Herdr agents from a browser console styled after Star Trek’s LCARS interface. |
| [**Ribiao/amber-web**](https://github.com/Ribiao/amber-web) | 0 | Reconnects browsers to persistent Herdr terminals and transfers files over NetBird. |
| [**perapp/herdr-webapp**](https://github.com/perapp/herdr-webapp) | 0 | Serves live Herdr terminals and phone navigation from one executable. |
| [**baphuongna/herdgate**](https://github.com/baphuongna/herdgate) | 0 | Relays Herdr TUI and herdr-core sessions to browsers, a phone PWA, and Herdr Mobile over outbound WebSockets and SSH with Noise end-to-end encryption. Includes device pairing, opt-in push wake notifications, a Herdr TUI plugin, and a Herdr app mod. |
| [**jtsang4/herdr-share**](https://github.com/jtsang4/herdr-share) | 0 | Shares a live herdr-core or Herdr app terminal session through a self-hosted relay using end-to-end encrypted browser links without resizing your terminal. Lets you toggle viewers between view-only and interactive typing from a Cmd+Shift+S Herdr app dialog, the CLI, or a bundled agent skill. |

### Hardware controllers, wearables and desk displays

*28 projects. Monitor and steer Herdr agents from desk displays, mice, game controllers, and wearables.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**walcew/herdr-assist**](https://github.com/walcew/herdr-assist) | 13 | Renders cross-host Herdr states, heatmaps, and Claude/Codex usage limits on a Wi-Fi ESP32-S3 3.5" touch panel with tap-to-open bell alerts. |
| [**phucledien/vibe-pad**](https://github.com/phucledien/vibe-pad) | 6 | Navigates Herdr panes and approves prompts via Bluetooth DualShock 4 with rumble, orange lightbar alerts, and local whisper.cpp voice input. |
| [**royosherove/mouse-herdr**](https://github.com/royosherove/mouse-herdr) | 5 | Steers Herdr sessions from MX Master 4 (no Logi Options+) and ~60 mice via a macOS radial wheel with haptic alerts to jump or answer prompts. |
| [**seamoce/agent-deck**](https://github.com/seamoce/agent-deck) | 2 | Maps physical OpenDeck buttons to agent actions through Herdr Core and the desktop app. |
| [**aliez-ren/pico-term**](https://github.com/aliez-ren/pico-term) | 2 | Connects a PicoCalc handheld to Herdr Core over Wi-Fi to display and control terminals. |
| [**kotler/DeckShep**](https://github.com/kotler/DeckShep) | 2 | Puts Herdr agents on Stream Deck keys alongside desktop chat sessions. |
| [**ar53n/herdr-touchbar**](https://github.com/ar53n/herdr-touchbar) | 1 | Lists live agents on the MacBook Touch Bar and lets you answer blocked prompts with a tap. |
| [**iamneilroberts/linux-coding-deck**](https://github.com/iamneilroberts/linux-coding-deck) | 1 | Maps Herdr agent sessions to LCD keys on a Linux macro pad and starts new sessions from the selected folder. |
| [**Kvmyk/herdr-ring**](https://github.com/Kvmyk/herdr-ring) | 1 | Shows live agent status on a Logitech Actions Ring and jumps to a Herdr session from the mouse. |
| [**rocalto/agent-deck**](https://github.com/rocalto/agent-deck) | 1 | Maps Stream Deck keys to Herdr agents so you can focus terminals and answer Claude prompts. |
| [**HaoxiangXia/arcs-mini3-herdr**](https://github.com/HaoxiangXia/arcs-mini3-herdr) | 1 | Turns an ARCS-Mini3 into a desk display for Herdr agent status. |
| [**Fafoooo/streamdeck-vibe-coding**](https://github.com/Fafoooo/streamdeck-vibe-coding) | 1 | Displays agent status on Stream Deck keys and accepts answers to pending questions. |
| [**Toxicalleh/herdr-deck**](https://github.com/Toxicalleh/herdr-deck) | 1 | Updates Stream Deck keys with agent status and jumps to selected terminals. |
| [**gabrielmarcano/agent-watch**](https://github.com/gabrielmarcano/agent-watch) | 1 | Routes Claude Code, OpenCode, and Antigravity prompts over a no-open-port WSS relay to Wear OS, Android, and macOS to allow, deny, or reply. |
| [**reeeeeee-dev/even-herdr**](https://github.com/reeeeeee-dev/even-herdr) | 1 | Streams active herdr-core agent screens to Even Realities G2 smart glasses over the Even app API and sends voice, tap, and yes/no ring responses back to their terminals. Includes a Herdr app settings dialog and sidebar row for starting the bridge and generating pairing QR codes on macOS. |
| [**ruivalente99/herdr-opendeck**](https://github.com/ruivalente99/herdr-opendeck) | 0 | Displays live agent status on OpenDeck controller keys and lets you launch agents with a tap. |
| [**lvmiller/esp-mosaico-agent-remote**](https://github.com/lvmiller/esp-mosaico-agent-remote) | 0 | Streams Herdr Core terminal sessions to an ESP32 handheld dashboard over SSH. |
| [**matttt/herdrBuddy**](https://github.com/matttt/herdrBuddy) | 0 | Displays live agent status on a USB-connected Waveshare board for macOS. |
| [**nt76022/macro-pad**](https://github.com/nt76022/macro-pad) | 0 | Maps Herdr agent states and terminal selection to an RGB macro pad. |
| [**nt76022/opendeck-to-herdr**](https://github.com/nt76022/opendeck-to-herdr) | 0 | Maps live agent states and commands to Stream Deck and Pico keypad buttons. |
| [**skywing/herdr-deck**](https://github.com/skywing/herdr-deck) | 0 | Maps three Ulanzi dials to Herdr pane, tab and space navigation. |
| [**kadragon/streamdeck-plugin**](https://github.com/kadragon/streamdeck-plugin) | 0 | Displays working and waiting agent counts on Stream Deck keys. |
| [**anggaprytn/shortdock**](https://github.com/anggaprytn/shortdock) | 0 | Displays Herdr Core agent activity on a physical ShortDock control surface. |
| [**tmalka2022/inkpilot**](https://github.com/tmalka2022/inkpilot) | 0 | Displays herdr-core sessions on a reMarkable tablet and accepts handwritten prompts. |
| [**shilai-li/spatial-agents**](https://github.com/shilai-li/spatial-agents) | 0 | Controls remote herdr-core agents over SSH from floating windows on a PICO headset. |
| [**tommusrhodus/chaperone**](https://github.com/tommusrhodus/chaperone) | 0 | Lets you approve requests and answer Herdr agents from a Playdate over SSH. |
| [**matmolni/herdr-deck**](https://github.com/matmolni/herdr-deck) | 0 | Displays Herdr coding agents on Elgato Stream Deck keys using herdr-core (hc) and the Herdr app, color-coded by permission, error, working, subagent, and unread states. Pressing a key jumps to that agent, and a summary key tracks counts and jumps to the most urgent worker. |
| [**tkhwang/tkhwang-ulanzi-herdr-deck**](https://github.com/tkhwang/tkhwang-ulanzi-herdr-deck) | 0 | Maps Herdr desktop app coding agents onto Ulanzi D200 keys with status colors, agent badges, and focused-agent prompts on the deck's wide LCD. Lets you focus any agent, jump to the next waiting session, and approve or deny permission prompts directly from hardware keys. |

### Desktop pets and game-world agent viewers

*21 projects. Animate live Herdr agents as desktop pets, terminal pixel monsters, and 2D/3D village worlds.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**SloeGin/ShinAzabu**](https://github.com/SloeGin/ShinAzabu) | 8 | Turns Herdr spaces into a miniature office where you can launch agents. |
| [**abhishek944/pet-town**](https://github.com/abhishek944/pet-town) | 7 | Animates live Herdr, Claude Code, Codex, and 4 other agent sessions as 2D Pet Street citizens with Three.js 3D and optional Godot worlds. |
| [**ricardofelixb/ovis-world**](https://github.com/ricardofelixb/ovis-world) | 4 | Gives each connected machine a studio floor with interactive agent desks. |
| [**hmu332233/herdr-pets**](https://github.com/hmu332233/herdr-pets) | 4 | Renders 16 click-through macOS pets across 5 Herdr states, running to your pointer with ! when blocked and celebrating done with ✓. |
| [**fabandrade88/tamagoxtix · herdr**](https://github.com/fabandrade88/tamagoxtix/tree/main/herdr) | 4 | Draws a procedural terminal pixel monster across 91 work, 77 idle, and 36 cheer scenes with git/repo status, token popups, and 12 palettes. |
| [**edjin02/dock-of-doom**](https://github.com/edjin02/dock-of-doom) | 2 | Adds a cat companion to the Mac Dock that patrols Herdr terminals. |
| [**kingdongus/waifu-ade**](https://github.com/kingdongus/waifu-ade) | 2 | Represents agent sessions and worktrees as quests on floating islands in macOS. |
| [**0xhaic/herdr-pet**](https://github.com/0xhaic/herdr-pet) | 1 | Animates a desktop pet using live herdr-core agent states on macOS and Windows. |
| [**jsyrovy/buddr**](https://github.com/jsyrovy/buddr) | 1 | Shows a pixel-art macOS desktop buddy (sheep, corgi, dino, UFO, and more) that animates live blocked, done, working, and idle agent states across local and remote Herdr, herdr-core, and Rex sessions. Includes a menu-bar list of agents grouped by machine and workspace. |
| [**adietyachristian/minecraft-ade**](https://github.com/adietyachristian/minecraft-ade) | 0 | Opens persistent herdr-core terminals inside Minecraft so you can interact with coding agents while playing. |
| [**demir-delic/hotdesk**](https://github.com/demir-delic/hotdesk) | 0 | Turns Claude Code sessions into coworkers in a 3D browser office where clicking a desk opens its terminal. |
| [**dongjushin-ai/herdr-pixel**](https://github.com/dongjushin-ai/herdr-pixel) | 0 | Maps Herdr spaces to pixel-art office rooms where each agent shows its current activity. |
| [**kenchan/kazami**](https://github.com/kenchan/kazami) | 0 | Shows a resident Claude Code agent as a Mac desktop character that changes with its Herdr status. |
| [**adityandar/herdr-iso-space**](https://github.com/adityandar/herdr-iso-space) | 0 | Maps Herdr Core workspaces to virtual rooms where characters show terminal activity. |
| [**Nampard/corchestrater-public**](https://github.com/Nampard/corchestrater-public) | 0 | Depicts Herdr terminals as mechs in a controllable 3D hangar. |
| [**ChrisPachulski/herdr-world**](https://github.com/ChrisPachulski/herdr-world) | 0 | Displays remote agents in a 3D hangar with interactive session windows. |
| [**gwcksn/codes-hq-public**](https://github.com/gwcksn/codes-hq-public) | 0 | Shows Claude Code sessions as office characters alongside live Herdr Core terminals. |
| [**JohnnieLi/ShinAzabu**](https://github.com/JohnnieLi/ShinAzabu) | 0 | Represents Herdr Core spaces and agents as a miniature desktop office. |
| [**jonagull/morten**](https://github.com/jonagull/morten) | 0 | Adds a desktop terrier with a panel for reading and messaging Herdr agents. |
| [**automagik-si/void**](https://github.com/automagik-si/void) | 0 | Connects spatial chat to persistent herdr-core sessions that survive bridge restarts. |
| [**davorb/MidMngmnt**](https://github.com/davorb/MidMngmnt) | 0 | Turns persistent Herdr terminals into cubicles you can visit in a 3D office. |

### Agent sandboxes, microVMs and remote hosts

*45 projects. Run and isolate Herdr agents in local containers, cloud sandboxes, and remote server images.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChifferCo/woodshed**](https://github.com/ChifferCo/woodshed) | 19 | Adds a cloud development session to the Herdr sidebar through a Woodshed tunnel. |
| [**zekker6/devsandbox**](https://github.com/zekker6/devsandbox) | 18 | Restores agent sessions inside project sandboxes through a filtered Herdr integration. |
| [**feroult/swarmbox**](https://github.com/feroult/swarmbox) | 9 | Isolates 4 agents in rootless Podman on Linux, WSL2, or macOS with sb/wt-* worktrees, herdr-core, :7681 Web Studio, SSH, and Whisper voice. |
| [**omagentic/omarig**](https://github.com/omagentic/omarig) | 7 | Opens a team of agents isolated in a virtual machine as separate tabs in one Herdr space. |
| [**filippolmt/toolbox**](https://github.com/filippolmt/toolbox) | 3 | Runs disposable Debian development environments with Herdr Core and coding agents. |
| [**gschlager/silo**](https://github.com/gschlager/silo) | 2 | Runs Incus development agents in new tabs inside each project’s Herdr space. |
| [**prized-dev/integrations · herdr**](https://github.com/prized-dev/integrations/tree/main/herdr) | 2 | Copies a Herdr worktree to a Prized cloud sandbox, runs Claude Code or Codex in tmux, auto-pauses on pane close, and pulls edits via git apply. |
| [**beachside-compute/beachside**](https://github.com/beachside-compute/beachside) | 2 | Provisions sandboxes across 10 cloud providers (Daytona, E2B, Modal) via a TypeScript SDK and CLI with Tailscale SSH and OSC 7501 for Herdr. |
| [**zewelor/hbox**](https://github.com/zewelor/hbox) | 1 | Runs Codex in remote OpenShell sandboxes and reconnects through Herdr for local review. |
| [**bond-labs-hq/bond-orchestrator**](https://github.com/bond-labs-hq/bond-orchestrator) | 1 | Registers each Docker run as a Herdr Core machine without opening SSH ports. |
| [**mkforsb/dockerclaude-vibes**](https://github.com/mkforsb/dockerclaude-vibes) | 1 | Runs Claude Code in a separate Docker container for each Herdr space. |
| [**aboutlo/agent-container**](https://github.com/aboutlo/agent-container) | 1 | Brokers Herdr worker terminals for Pi and Claude inside Apple containers. |
| [**akentner/homeassistant-addons**](https://github.com/akentner/homeassistant-addons) | 1 | Runs Claude Code and Codex in Herdr Core sessions on Home Assistant hosts. |
| [**frisksitron/agentos**](https://github.com/frisksitron/agentos) | 1 | Registers disposable Fedora machines with Herdr for running coding agents remotely. |
| [**progamesigner/sleipnir**](https://github.com/progamesigner/sleipnir) | 1 | Bundles herdr, herdr-core, Moshi, code-tunnel, and 3 agents in a non-root Ubuntu s6-overlay Docker/K8s image with Tailscale and GPG unlock. |
| [**SkippySteve/glovecell**](https://github.com/SkippySteve/glovecell) | 1 | Runs isolated per-repository coding-agent sandboxes on Kubernetes Agent Sandbox with gVisor, Cilium, and credential-injecting egress proxies, alongside an optional herdr-core (hc) worker and in-cluster hub integration. Exposes a herdr-via pipe command for hc machine add so the Herdr desktop and mobile apps connect directly to worker sessions. |
| [**dyegolara/dev-server**](https://github.com/dyegolara/dev-server) | 0 | Exposes pipeline stage status from Herdr Core terminals in an SSH development container. |
| [**drmartinwimmer/aiw**](https://github.com/drmartinwimmer/aiw) | 0 | Launches sandboxed coding agents in Git worktrees or Jujutsu workspaces through Herdr. |
| [**zaubermaerchen/sbx-kits**](https://github.com/zaubermaerchen/sbx-kits) | 0 | Configures Docker sandboxes to inherit agent environment settings through herdr-core. |
| [**awyl/Docker-Agent**](https://github.com/awyl/Docker-Agent) | 0 | Connects containerized agents through a broker limited to designated Herdr terminals. |
| [**datasophie/herdr-pergola**](https://github.com/datasophie/herdr-pergola) | 0 | Deploys Herdr Core on Pergola for persistent remote terminal sessions. |
| [**mrbraztech/docker-ai-agents**](https://github.com/mrbraztech/docker-ai-agents) | 0 | Runs coding agents and a herdr-core console inside a Debian container. |
| [**aashah/gh-herdr**](https://github.com/aashah/gh-herdr) | 0 | Opens GitHub Codespaces in Herdr with a Copilot agent ready to work. |
| [**bolstad/claude-vps-guard**](https://github.com/bolstad/claude-vps-guard) | 0 | Runs Claude Code in named Herdr terminals with automatic session recovery. |
| [**GeorgSchenzel/stew**](https://github.com/GeorgSchenzel/stew) | 0 | Runs isolated workspaces with dedicated Herdr cores and exports sessions before teardown. |
| [**ogre0403/codeing-agent-devcontainer-template**](https://github.com/ogre0403/codeing-agent-devcontainer-template) | 0 | Installs Herdr Core and file viewing tools inside a development container. |
| [**dotsent/wherdr-docker**](https://github.com/dotsent/wherdr-docker) | 0 | Runs wherdr and Herdr Core together as an unprivileged Docker user. |
| [**paolo-santucci/airtight-box**](https://github.com/paolo-santucci/airtight-box) | 0 | Registers rootless Podman development containers with Herdr Core for isolated agent sessions. |
| [**alekc/claude-remote-container**](https://github.com/alekc/claude-remote-container) | 0 | Packages a remote Claude Code host for Herdr desktop connections over SSH. |
| [**mikitahimpel/agent-box**](https://github.com/mikitahimpel/agent-box) | 0 | Configures Linux and WSL hosts for remote Herdr agents over Tailscale. |
| [**zewelor/codex-images**](https://github.com/zewelor/codex-images) | 0 | Packages Codex and Herdr Core in multi-architecture container images with SSH access. |
| [**thinkseek/spawn-node**](https://github.com/thinkseek/spawn-node) | 0 | Runs sandboxed agent jobs on remote nodes and supervises their Herdr Core terminals. |
| [**shields/cog**](https://github.com/shields/cog) | 0 | Registers new Lima virtual machines with Herdr and removes them when deleted. |
| [**PipalAI/root**](https://github.com/PipalAI/root) | 0 | Sets up Ubuntu development servers with Herdr Core terminals that survive SSH disconnects. |
| [**spott/orchard**](https://github.com/spott/orchard) | 0 | Runs persistent Herdr Core terminals in per-workspace Incus containers behind one SSH endpoint. |
| [**Rubio-Enterprises/pi-sandbox**](https://github.com/Rubio-Enterprises/pi-sandbox) | 0 | Runs sandboxed Pi helpers as nested herdr-core terminals on macOS. |
| [**bugrasan/devcontainer-base-ai**](https://github.com/bugrasan/devcontainer-base-ai) | 0 | Registers development containers as Herdr machines with stable identities across launches. |
| [**hyperfocus1337/coding-agent-sandbox**](https://github.com/hyperfocus1337/coding-agent-sandbox) | 0 | Seeds Docker microVMs with Herdr settings and records resume commands in tab labels. |
| [**mvysny/horda**](https://github.com/mvysny/horda) | 0 | Keeps project terminals running in virtual machines through Herdr Core. |
| [**StephanWald/CoderScaffold**](https://github.com/StephanWald/CoderScaffold) | 0 | Provisions Coder workspace images with herdr-core installed outside the persistent home directory. |
| [**ss-koishi/docker-sandbox-launcher**](https://github.com/ss-koishi/docker-sandbox-launcher) | 0 | Opens Docker sandbox sessions in persistent Herdr terminals from a macOS launcher. |
| [**nao23/mbx**](https://github.com/nao23/mbx) | 0 | Runs Claude Code inside a microVM with access to additional Herdr tabs. |
| [**centerionware/herdr-agent-deployments**](https://github.com/centerionware/herdr-agent-deployments) | 0 | Deploys Kubernetes agent containers with Herdr and herdr-core configured for Zsh. |
| [**jeremyhiggs/agent-sandbox**](https://github.com/jeremyhiggs/agent-sandbox) | 0 | Creates persistent Linux sandboxes on Apple Silicon Macs using Apple's container runtime for running Codex, Claude Code, OpenCode, or shells with selective Git worktree mounts. Bundles herdr-core (hc) inside each image and opens sandboxed agents in their own Herdr space. |
| [**leszek-niewiadomski/herdr-openshell**](https://github.com/leszek-niewiadomski/herdr-openshell) | 0 | Runs Herdr worktrees or spaces inside isolated NVIDIA OpenShell microVM sandboxes with per-space credential boundaries. Syncs repositories into and out of each VM with git bundles instead of mounting host directories. |

### Keep-awake and sleep control helpers

*10 projects. Herdr plugins and app mods that prevent system or display sleep via agent watchers, toggles, timers, or schedules.*

| Project | Stars | What it does |
|---|--:|---|
| [**andymartinezot/avocado-keep-awake**](https://github.com/andymartinezot/avocado-keep-awake) | 5 | Prevents macOS idle sleep via caffeinate -i in zsh for Herdr TUI and app, offering On, Agent, Off, and Schedule modes via panel, badge, or CLI. |
| [**jrobertojunior/herdr-caffe**](https://github.com/jrobertojunior/herdr-caffe) | 1 | Places a 76px tab-bar button blocking display/idle sleep via caffeinate -d -i, gnome-session-inhibit, or systemd-inhibit until clicked or quit. |
| [**Lapis0875/herdr-caffeinate**](https://github.com/Lapis0875/herdr-caffeinate) | 1 | Runs PID-watched caffeinate in Agent (30s linger), Timer, On/Off, and AC modes, adding pmset closed-lid mode with thermal and battery cutoffs. |
| [**SelStrom/herdr-keep-awake**](https://github.com/SelStrom/herdr-keep-awake) | 0 | Adds a coffee cup toggle that keeps your Mac awake while letting the display sleep normally. |
| [**varunkvv/herdr-caffeinate**](https://github.com/varunkvv/herdr-caffeinate) | 0 | Keeps the Mac and its display awake while agents work. |
| [**amuif/herdr-keep-awake**](https://github.com/amuif/herdr-keep-awake) | 0 | Blocks sleep on macOS, Linux, and Windows without external dependencies via a status-bar dropdown with Always, When agents run, and Off modes. |
| [**dominikwozniak/herdr-keep-awake**](https://github.com/dominikwozniak/herdr-keep-awake) | 0 | Adds a tab-bar toggle to the Herdr app on macOS that runs caffeinate through herdr-core (hc) to keep the display and Mac awake while coding agents work. Remembers the toggle across restarts and cleans up automatically when Herdr quits or crashes. |
| [**murtuzaalisurti/herdr-keep-awake**](https://github.com/murtuzaalisurti/herdr-keep-awake) | 0 | Keeps a Windows PC awake while any Herdr agent is working and lets it sleep normally once agents finish or wait for input. Runs a PowerShell watcher in herdr-core toggled from the Herdr app command palette, with an optional start-at-login switch. |
| [**giagara/herdr-mods**](https://github.com/giagara/herdr-mods) | 0 | Adds a coffee-cup button to the Herdr app status bar that keeps a Mac awake with caffeinate while long coding-agent runs finish. Clicking the toggle again restores normal system and display sleep settings. |
| [**reeeeeee-dev/herdr-espresso-switch**](https://github.com/reeeeeee-dev/herdr-espresso-switch) | 0 | Adds a one-click Espresso and caffeinate switch to the top of the Herdr app sidebar to keep macOS and its display awake while agents work. |

### Prompt helpers, auto-approvers and credential dialogs

*16 projects. Helpers that save prompt templates, sync instruction files, auto-approve permissions, and hand off interactive prompts.*

| Project | Stars | What it does |
|---|--:|---|
| [**CiTroNaK/Quick-Access-for-Pass**](https://github.com/CiTroNaK/Quick-Access-for-Pass) | 38 | Shows which Herdr terminal requested an SSH operation in Proton Pass approval prompts on macOS. |
| [**delete-cloud/next-prompt**](https://github.com/delete-cloud/next-prompt) | 7 | Suggests the next prompt in a floating card over Herdr Desktop. |
| [**hiqsol/askpass**](https://github.com/hiqsol/askpass) | 5 | Opens a sudo password prompt in a split above the Herdr pane that requested it. |
| [**b0dea/fortkeep**](https://github.com/b0dea/fortkeep) | 3 | Checks commands sent through hc and herdr-app for risky operations before an agent runs them. |
| [**aryrabelo/gar**](https://github.com/aryrabelo/gar) | 3 | Delegates sudo, ssh, and interactive commands to a human PTY, returning JSON output and exit codes via Herdr gar-run dialogs and hc send. |
| [**Emrelushig/herdr-md**](https://github.com/Emrelushig/herdr-md) | 2 | Syncs ~/.herdr-md/herdr.md across Claude Code, Codex, Gemini, and Grok from a Herdr editor panel with OS file locking and marked blocks. |
| [**jmitchel3/agent-clip**](https://github.com/jmitchel3/agent-clip) | 1 | Queues commands for manual execution and jumps to the originating Herdr pane. |
| [**mathijshenquet/macos-agent-inbox**](https://github.com/mathijshenquet/macos-agent-inbox) | 1 | Routes remote agent requests through Touch ID before handing them to local Herdr sessions. |
| [**EMRahman/herdr-prompts**](https://github.com/EMRahman/herdr-prompts) | 1 | Adds a Herdr sidebar mod backed by shared.json to paste saved prompts for review, submit with hc send, and reorder entries by drag-and-drop. |
| [**ohashioki/herdr-app-autoaccept**](https://github.com/ohashioki/herdr-app-autoaccept) | 0 | Automatically accepts simple yes-or-no prompts for agents you choose to watch. |
| [**pollenjp/ask-reason**](https://github.com/pollenjp/ask-reason) | 0 | Identifies the requesting Herdr terminal and explains why an agent needs approval. |
| [**tshm/lmsuggest**](https://github.com/tshm/lmsuggest) | 0 | Reads Herdr pane output to suggest Zsh commands based on recent results. |
| [**moonquddus/cruise-ctrl**](https://github.com/moonquddus/cruise-ctrl) | 0 | Auto-approves Claude Code '❯ 1. Yes' permission prompts with keyboard passthrough as an expect wrapper, Herdr TUI plugin, and desktop app mod. |
| [**iyk2h/herdr-approvals**](https://github.com/iyk2h/herdr-approvals) | 0 | Monitors local Codex permission requests in a Herdr app panel or compact bar and sends numbered replies manually or after a configurable per-agent countdown. Includes a backup-safe Python installer and a test suite. |
| [**mazemaker/herdr-secret**](https://github.com/mazemaker/herdr-secret) | 0 | Opens a popup or Herdr app dialog when a coding agent requests credentials, saving values directly to the OS credential store without exposing them in the chat transcript. Works across macOS, Linux, and Windows and includes a CLI and agent setup helpers. |
| [**akarineren/herdr-autoyes**](https://github.com/akarineren/herdr-autoyes) | 0 | Auto-approves routine Claude Code and Codex permission prompts across local and SSH-connected herdr-core machines while holding commands that match a configurable regex blocklist. Adds a Herdr app panel with per-agent switches and a live log of approved, held, and skipped prompts. |

### Pane utilities, simulators and service monitors

*11 projects. Run simulators, cluster job monitors, and audio or service utilities directly inside Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**knu/tfil**](https://github.com/knu/tfil) | 7 | Filters terminal escape sequences automatically when running Codex inside herdr-core. |
| [**takemo101/wave-tui**](https://github.com/takemo101/wave-tui) | 5 | Plays MP3/AAC radio in Rust without ffplay or mpv, with a 6-mode FFT visualizer, Signal View, and Herdr 0.7+ Agent Planets view. |
| [**ivanvykopal/herdr-slurm**](https://github.com/ivanvykopal/herdr-slurm) | 2 | Polls Slurm/PBS clusters over SSH every 20s with a split-pane job table, log/GPU/action side panel, and $scheduler/$slurm sidebar tokens. |
| [**MattJColes/herdr-ios-simulator**](https://github.com/MattJColes/herdr-ios-simulator) | 2 | Embeds an iOS Simulator split pane without Simulator.app, forwarding input and exposing a herdr-ios agent CLI to build, launch, and read logs. |
| [**thefahien/herdeck**](https://github.com/thefahien/herdeck) | 2 | Turns commands, processes, health checks, JSON APIs, and Prometheus queries into live tabs in a Herdr pane, declared in a TOML file. Also ships a native Herdr app mod that shows the same dashboards. |
| [**JosXa/herdr-ctrl**](https://github.com/JosXa/herdr-ctrl) | 1 | Lets agents inspect Herdr interface elements and interact with them by reference. |
| [**novarii/agent-hibernate**](https://github.com/novarii/agent-hibernate) | 0 | Frees memory by suspending idle agents and wakes them when a message arrives through Herdr Core. |
| [**YoyogiPinball/yp-wipeout**](https://github.com/YoyogiPinball/yp-wipeout) | 0 | Closes idle local Herdr tabs that contain only a Bash shell. |
| [**MatthewAlner/herdr-core-helper**](https://github.com/MatthewAlner/herdr-core-helper) | 0 | Identifies the current terminal’s space, tab and pane by name and ID. |
| [**romiluz13/whostarted**](https://github.com/romiluz13/whostarted) | 0 | Traces resource-hungry processes back to the Herdr pane and agent that launched them. |
| [**miorin-chan/dsh-byo-service-hosts**](https://github.com/miorin-chan/dsh-byo-service-hosts) | 0 | Runs development servers and file watchers in herdr-core terminals outside DeepSeek Harness. |

### Nix flakes and system modules

*14 projects. Nix flakes, overlays, Home Manager, and NixOS modules that package, install, and configure Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**nix-community/home-manager**](https://github.com/nix-community/home-manager) | 10,677 | Configures Herdr Core and the desktop app through Home Manager, including declarative terminal settings. |
| [**numtide/llm-agents.nix**](https://github.com/numtide/llm-agents.nix) | 2,450 | Installs daily-updated Herdr app, herdr-core, and TUI alongside Claude Code, Codex, and Amp on macOS and Linux via Nix packages and a devshell. |
| [**kevinpita/herdr-nix**](https://github.com/kevinpita/herdr-nix) | 6 | Builds herdr-app from source without telemetry or self-update, compiles static musl hc on Linux, and validates 211 TUI settings at build time. |
| [**rodeyseijkens/herdr-app-nix**](https://github.com/rodeyseijkens/herdr-app-nix) | 2 | Wraps prebuilt Linux x86-64/ARM64 herdr-app releases with hc on PATH, updates every 6h via GitHub Actions, and enables Vulkan and EGL on NixOS. |
| [**engimatic-systems/nix-engimatic-pkgs**](https://github.com/engimatic-systems/nix-engimatic-pkgs) | 1 | Packages Herdr Desktop and Herdr Core for x86_64 Linux in a Nix flake. |
| [**cormacc/nix-herdr-app**](https://github.com/cormacc/nix-herdr-app) | 0 | Packages Herdr Desktop and Herdr Core as separate Nix flake outputs. |
| [**bovf/herdr-app-nix**](https://github.com/bovf/herdr-app-nix) | 0 | Builds the Herdr desktop app from source with a Nix flake. |
| [**lorenzorapetti/herdr**](https://github.com/lorenzorapetti/herdr) | 0 | Installs cached Herdr app and core builds through Nix Home Manager. |
| [**trevorwhitney/tw-herdr-mod**](https://github.com/trevorwhitney/tw-herdr-mod) | 0 | Builds Herdr Desktop for Apple Silicon with bundled custom mods through Nix. |
| [**bjsemrad/herdr-app-nix**](https://github.com/bjsemrad/herdr-app-nix) | 0 | Packages the Herdr desktop app and Core CLI in a Nix flake. |
| [**haug1/herdr-app-nix**](https://github.com/haug1/herdr-app-nix) | 0 | Packages the Herdr desktop app and Core for x86-64 Linux with Nix. |
| [**ushiradineth/herdr-config**](https://github.com/ushiradineth/herdr-config) | 0 | Installs Herdr layouts, mods and a factory command through a Nix flake. |
| [**kaznak/nur-packages**](https://github.com/kaznak/nur-packages) | 0 | Packages the Herdr desktop app with its bundled Core runtime for x86_64 Linux. |
| [**jpe-nix/nix-herdr**](https://github.com/jpe-nix/nix-herdr) | 0 | Provides Nix flakes and Home Manager, NixOS, and nix-darwin modules for installing and configuring herdr-core (hc), Herdr TUI, Sheprd, Collie, and agent integrations declaratively. |

### Environment setups, shell tools and plugin directories

*36 projects. Workspace environment installers, shell helpers, and browsable plugin directories for Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**dariogriffo/debian.griffo.io**](https://github.com/dariogriffo/debian.griffo.io) | 76 | Packages Herdr desktop and Herdr Core for installation through Debian apt. |
| [**sparkfabrik/archlinux-ansible-provisioner**](https://github.com/sparkfabrik/archlinux-ansible-provisioner) | 24 | Provisions Herdr on Arch desktops and installs herdr-core alone on headless hosts. |
| [**MIDO-ruby7/herdr-plugins-directory**](https://github.com/MIDO-ruby7/herdr-plugins-directory) | 13 | Indexes 981 herdr-plugin GitHub repos every 6 hours into a 19-category browsable directory, with PR overrides in data/overrides.json. |
| [**Myraxion/Rojem-Scoop**](https://github.com/Myraxion/Rojem-Scoop) | 6 | Installs Herdr Core on Windows through Scoop and exposes the hc command. |
| [**social4hyq/homebrew-core**](https://github.com/social4hyq/homebrew-core) | 5 | Packages the Herdr desktop app and herdr-core with HarmonyOS platform patches. |
| [**spfr/tuidev**](https://github.com/spfr/tuidev) | 5 | Installs a Starship/tmux setup with an optional Herdr SSH pack, agents session monitor, and sbx file sandbox for Claude Code and Codex. |
| [**Marie673/herdr-env**](https://github.com/Marie673/herdr-env) | 3 | Maps each git branch to a gwq worktree, Herdr workspace, and Claude Code agent, with a ghq branch-blocking hook and zsh gwt helper. |
| [**theDeemoonn/DevOrchestrator**](https://github.com/theDeemoonn/DevOrchestrator) | 2 | Installs herdr-core alongside development tools through a cross-platform setup wizard. |
| [**TH571/herdr-project-toolkit**](https://github.com/TH571/herdr-project-toolkit) | 2 | Splits work from machine-partitioned stores, creates/trashes Herdr app spaces, and syncs skills, AGENTS.md, and Claude Code permissions. |
| [**freeoxide/toride**](https://github.com/freeoxide/toride) | 1 | Installs Herdr Core on local or remote machines through Toride. |
| [**ahze/ahze-ports**](https://github.com/ahze/ahze-ports) | 1 | Packages Herdr Core and Ovis as ports for FreeBSD. |
| [**MelchiorKokernoot/herdr-windows-arm**](https://github.com/MelchiorKokernoot/herdr-windows-arm) | 1 | Installs Herdr on Windows ARM64 with optional WSL integration. |
| [**bok1c4/herdr-config**](https://github.com/bok1c4/herdr-config) | 0 | Syncs Herdr settings and layouts across Windows, macOS and Linux machines with a command-line helper. |
| [**dariogriffo/herdr-app-debian**](https://github.com/dariogriffo/herdr-app-debian) | 0 | Builds Debian and Ubuntu packages for the Herdr desktop application. |
| [**dariogriffo/herdr-core-debian**](https://github.com/dariogriffo/herdr-core-debian) | 0 | Builds Debian packages for installing herdr-core on Linux machines. |
| [**Vandermode/herdr-setup**](https://github.com/Vandermode/herdr-setup) | 0 | Installs a pinned Herdr layout and remote workspace tools on Apple silicon. |
| [**Kang-Jacob-GitLB/mccm**](https://github.com/Kang-Jacob-GitLB/mccm) | 0 | Syncs Herdr mods, layouts and keybindings across computers through a GitHub Gist. |
| [**wosonday/wezterm-herdr**](https://github.com/wosonday/wezterm-herdr) | 0 | Builds a terminal ID layout from installed Herdr files on Windows and Linux. |
| [**gurveerlali/pi-config**](https://github.com/gurveerlali/pi-config) | 0 | Shares agent rules and prompts across Pi, Claude Code, Antigravity and Herdr. |
| [**ifahad50dev/ai-coding-setup**](https://github.com/ifahad50dev/ai-coding-setup) | 0 | Installs Herdr and coding agents on desktops or herdr-core alone on headless servers. |
| [**jayweihung/agentkit**](https://github.com/jayweihung/agentkit) | 0 | Notifies running Herdr agents when shared rules, skills or plugins change. |
| [**Phenrique-DataDev/setup-rustdesk**](https://github.com/Phenrique-DataDev/setup-rustdesk) | 0 | Installs Herdr and hc alongside RustDesk on Windows with signature checks. |
| [**blane-work27/pi-bridge**](https://github.com/blane-work27/pi-bridge) | 0 | Builds Herdr desktop for Rocky Linux and installs Core alongside Pi. |
| [**onsaemiro00/herdr_install**](https://github.com/onsaemiro00/herdr_install) | 0 | Installs Herdr desktop and Core offline from downloaded Windows release archives. |
| [**oytal/copr**](https://github.com/oytal/copr) | 0 | Provides Fedora COPR packages for Herdr desktop and Herdr Core. |
| [**rf-2027/kaku-herdr**](https://github.com/rf-2027/kaku-herdr) | 0 | Installs pinned Herdr mods and Linux compatibility scripts on Arch Linux. |
| [**thelad-dev/shdft**](https://github.com/thelad-dev/shdft) | 0 | Installs Herdr Core as a user service and adds the desktop app on graphical machines. |
| [**sparkfabrik/arch-packages**](https://github.com/sparkfabrik/arch-packages) | 0 | Packages official Herdr desktop and Core releases for a signed Arch Linux repository. |
| [**wpyoga/private-apt-docker**](https://github.com/wpyoga/private-apt-docker) | 0 | Builds separate Debian packages for Herdr Core and the desktop app through APT. |
| [**yun-lun-li/devcontainer-helper**](https://github.com/yun-lun-li/devcontainer-helper) | 0 | Installs herdr-core and its companion agent skill inside development containers. |
| [**stujay/omarchy-kit**](https://github.com/stujay/omarchy-kit) | 0 | Configures agent hooks and installs herdr-core for phone access on Omarchy. |
| [**ericyan/homebrew-tap**](https://github.com/ericyan/homebrew-tap) | 0 | Installs prebuilt herdr-core binaries on Apple Silicon through a Homebrew tap. |
| [**codefriendly/repo.codefriendly.com**](https://github.com/codefriendly/repo.codefriendly.com) | 0 | Distributes signed herdr-core packages for Arch Linux through a pacman repository. |
| [**wearesublingual/sublingual-os-installer**](https://github.com/wearesublingual/sublingual-os-installer) | 0 | Installs Herdr and its background service with Sublingual OS settings on macOS. |
| [**mkelk/skills**](https://github.com/mkelk/skills) | 0 | Provides the herdr-reload skill and Python CLI to restart stale idle Claude Code sessions onto the newest installed claude binary across local and remote herdr-core (hc) or Herdr TUI terminals. Preserves conversations via claude --resume and leaves busy sessions untouched. |
| [**Leoglez10/herdr-zsh-autosuggestions**](https://github.com/Leoglez10/herdr-zsh-autosuggestions) | 0 | Adds local zsh history and literal-path autosuggestions inside local herdr-core (HC_TERMINAL_ID) interactive shells without modifying the Herdr app. Fetches and SHA-256-verifies zsh-autosuggestions, installs cleanly into .zshrc, and leaves existing setups untouched. |

### Client SDKs and mod or layout starter templates

*16 projects. Client SDKs for the herdr-core JSON-RPC socket and starter templates for building Herdr layouts and app mods.*

| Project | Stars | What it does |
|---|--:|---|
| [**krishnaagrawal-dev/hc-client**](https://github.com/krishnaagrawal-dev/hc-client) | 1 | Streams live Herdr Core terminal output to TypeScript clients in Node.js and browsers with built-in flow control. |
| [**wyattjoh/herdr-kit**](https://github.com/wyattjoh/herdr-kit) | 1 | Provides reusable Herdr interface components and a cached mod validation runner. |
| [**Matt-Cam/herdr-shadcn**](https://github.com/Matt-Cam/herdr-shadcn) | 0 | Provides theme-aware buttons, cards and other shadcn-style components with a demo for Herdr mod developers. |
| [**seidlr/herdr-ui**](https://github.com/seidlr/herdr-ui) | 0 | Provides a searchable gallery of native GPUI components with snippets you can copy into Herdr mods. |
| [**aurimasniekis/go-x**](https://github.com/aurimasniekis/go-x) | 0 | Provides a Go client for herdr-core that can start and take over interactive Claude Code sessions. |
| [**mithyer/dogr-shell**](https://github.com/mithyer/dogr-shell) | 0 | Gives Rust applications a common interface for controlling terminals in herdr-core and Rex. |
| [**Otard95/herdr-shared-mod-lib**](https://github.com/Otard95/herdr-shared-mod-lib) | 0 | Gives Herdr mod authors reusable JavaScript helpers for tracking spaces, tabs and Git worktrees. |
| [**shin1ohno/yebisu-modhost**](https://github.com/shin1ohno/yebisu-modhost) | 0 | Renders Herdr JavaScript mods on Linux and exports snapshots for client development. |
| [**swdunlop/herdr-go**](https://github.com/swdunlop/herdr-go) | 0 | Provides a Go client for Herdr Core with a companion command-line tool. |
| [**listeningGlass/herdr-dashboard-demo**](https://github.com/listeningGlass/herdr-dashboard-demo) | 0 | Demonstrates native dashboard controls with simulated service health and a floating monitor. |
| [**yDog-1/herdr-kt**](https://github.com/yDog-1/herdr-kt) | 0 | Connects Kotlin applications on JVM and Android to Herdr Core. |
| [**minifish-org/nsh-ghostty**](https://github.com/minifish-org/nsh-ghostty) | 0 | Provides Rust terminal rendering components for Herdrlet using Ghostty’s virtual terminal library. |
| [**ruddr-sh/hc_client**](https://github.com/ruddr-sh/hc_client) | 0 | Connects Dart apps to herdr-core via typed hc JSON-RPC calls, a 15s-heartbeat HcGateway mirror, attach streams, and FakeHcCore test fakes. |
| [**oleg-koval/herdr-layout-starter**](https://github.com/oleg-koval/herdr-layout-starter) | 0 | Scaffolds starter-layout.json with a 220px sidebar, Spaces, Agents, and shipped work tabs, plus HERDR_APP_HOME staging, Charter, and Gitleaks. |
| [**oleg-koval/herdr-mod-starter**](https://github.com/oleg-koval/herdr-mod-starter) | 0 | Scaffolds an agent-status starter-panel mod (main.js, mod.json, domain/summary.js) with HERDR_APP_HOME staging, check:herdr, and Gitleaks. |
| [**stateforge-labs/herdr-sdk**](https://github.com/stateforge-labs/herdr-sdk) | 0 | Provides a zero-dependency TypeScript client for Bun and Node covering both the herdr-core (hc) socket via its /core entry point and the Herdr socket API, with read-only, admin, Effect error, schema, and test-kit exports. Includes the herdr-drift schema checker and herdr-skill installer. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=6) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
