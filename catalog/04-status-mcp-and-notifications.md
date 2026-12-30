# Awesome Herdr: Agent status, MCP and notifications

The full list for domain 4 of [Awesome Herdr](../README.md#4-agent-status-mcp-and-notifications), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4).

- [MCP and ACP bridges for AI clients (24)](#mcp-and-acp-bridges-for-ai-clients)
- [Bridges to other terminals and agent platforms (54)](#bridges-to-other-terminals-and-agent-platforms)
- [Agent status reporters and telemetry exporters (51)](#agent-status-reporters-and-telemetry-exporters)
- [Chat bots, messaging bridges and webhook alerts (20)](#chat-bots-messaging-bridges-and-webhook-alerts)
- [Voice control, dictation and audio alerts (24)](#voice-control-dictation-and-audio-alerts)
- [Remote access and SSH helpers (21)](#remote-access-and-ssh-helpers)

---

## 4. Agent status, MCP and notifications

*194 projects. Status reporters, MCP servers, chat bridges and alerts that connect agents to herdr-core.*

### MCP and ACP bridges for AI clients

*24 projects. Expose local or remote Herdr panes, workspaces, and coding agents to ChatGPT, Claude, Grok, and other MCP clients.*

| Project | Stars | What it does |
|---|--:|---|
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 13 | Exposes 18 FS, patch, Git, and test tools over an OAuth Cloudflare Worker endpoint to manage local Herdr workspaces and dispatch coding agents. |
| [**Hsiang0717/muse-bridge-cli**](https://github.com/Hsiang0717/muse-bridge-cli) | 7 | Exposes an optional hc bridge to Muse when it detects Herdr. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Wraps ~35 herdr CLI commands in 7 stdio tools to manage local or remote herdr TUI and hc agents, plus 5 read-only transcript search tools. |
| [**execution-associates/herdr-mcp**](https://github.com/execution-associates/herdr-mcp) | 6 | Exposes Herdr Core terminal operations as MCP tools derived from the installed schema. |
| [**Rayul0325/tenawa**](https://github.com/Rayul0325/tenawa) | 5 | Connects chat apps to herdr-core terminals through MCP for monitoring and answering prompts. |
| [**pablosalme/t3-autopilot**](https://github.com/pablosalme/t3-autopilot) | 4 | Recommends models and reasoning levels for delegated Herdr tasks through an MCP server. |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 4 | Connects MCP clients to Herdr and hc agents via a hosted outbound WebSocket relay with zero inbound ports to stream status and message them. |
| [**roaming-panda-llc/rp-herdr-core-mcp**](https://github.com/roaming-panda-llc/rp-herdr-core-mcp) | 2 | Connects MCP clients to configured Herdr Core hosts locally or over SSH. |
| [**CloudHolic/hc-mcp**](https://github.com/CloudHolic/hc-mcp) | 1 | Connects MCP clients to herdr-core so you can watch their terminal activity in the Herdr app. |
| [**yammaku/herdr-kylon-acp-router**](https://github.com/yammaku/herdr-kylon-acp-router) | 1 | Routes Kylon room and thread messages to local herdr-core agent sessions over ACP. |
| [**Da1mon/claude-delegate**](https://github.com/Da1mon/claude-delegate) | 1 | Lets Claude Desktop delegate tasks to Claude Code workers through Herdr Core. |
| [**nytafar/herdr-spawn**](https://github.com/nytafar/herdr-spawn) | 1 | Starts coding agents in hc spaces or herdr panes via MCP with an optional web UI, returning Claude Code Remote Control links or live terminals. |
| [**ArnoChenFx/rovloom**](https://github.com/ArnoChenFx/rovloom) | 1 | Exposes local Herdr, herdr-core, and Luvus sessions across multiple machines through a self-hosted MCP gateway and outbound device connectors. Provides explicit device, runtime, and session targeting with Bearer-token access controls and a browser management page. |
| [**Zhaoyikaiii/herdr-codex-mcp**](https://github.com/Zhaoyikaiii/herdr-codex-mcp) | 0 | Lets MCP clients launch interactive Codex sessions in Herdr Core and return to them for follow-up tasks. |
| [**gustavoilhamorais/herdr-ask**](https://github.com/gustavoilhamorais/herdr-ask) | 0 | Lets agents ask questions through an MCP server and collect answers from cards in the Herdr sidebar. |
| [**kbkiefer/herdr-remote-bridge**](https://github.com/kbkiefer/herdr-remote-bridge) | 0 | Lets MCP clients inspect Herdr terminals on a Mac and request approval before typing. |
| [**tracy-e/hc-gemini-mcp**](https://github.com/tracy-e/hc-gemini-mcp) | 0 | Connects Gemini for macOS to existing Herdr spaces and terminals through local MCP. |
| [**paulbellamy/herdr-acp**](https://github.com/paulbellamy/herdr-acp) | 0 | Connects ACP clients to coding agents running in persistent Herdr Core terminals. |
| [**nzkbuild/claude-duet-mcp**](https://github.com/nzkbuild/claude-duet-mcp) | 0 | Lets remote Claude sessions control Herdr Core terminals through an MCP server. |
| [**dgrijalva/outstanding-mcp**](https://github.com/dgrijalva/outstanding-mcp) | 0 | Tracks open questions per Claude Code session using Herdr terminal labels. |
| [**irootkernel/tether**](https://github.com/irootkernel/tether) | 0 | Connects Gemini clients to Herdr Core terminals on a Mac through MCP. |
| [**automagik-si/alex-hands**](https://github.com/automagik-si/alex-hands) | 0 | Lists, reads and messages Herdr terminals across connected machines through MCP tools. |
| [**BTL00/herdr-mcp**](https://github.com/BTL00/herdr-mcp) | 0 | Exposes herdr-core (hc) terminal inspection, background execution, waiting, key presses, and ephemeral sessions as an MCP server for Claude and other AI clients. Runs as a single zero-dependency Node.js script with an optional read-only mode. |
| [**polpo666/herdr-core-mcp**](https://github.com/polpo666/herdr-core-mcp) | 0 | Exposes local and federated herdr-core terminals to ChatGPT web as a remote MCP server over Streamable HTTP with OAuth 2.1 authentication. Supports listing, reading, waiting on, messaging, and interrupting terminals while logging all writes. |

### Bridges to other terminals and agent platforms

*54 projects. Connect Herdr workspaces and herdr-core terminals to Tern, Rex, deco.chat, Mux-Swarm, and external agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**okou-ai/okou**](https://github.com/okou-ai/okou) | 1,172 | Connects Okou agent terminals to bundled Herdr Core and follows terminal events as agents run. |
| [**olovalabs/shob**](https://github.com/olovalabs/shob) | 237 | Launches coding tasks from Shob in Herdr terminals and labels them for the desktop app. |
| [**HamedMP/matrix-os**](https://github.com/HamedMP/matrix-os) | 95 | Connects Matrix OS desktop and gateway sessions to remote Herdr Core terminals through a shared client. |
| [**Oh-My-Soup/oh-my-soup**](https://github.com/Oh-My-Soup/oh-my-soup) | 37 | Launches Oh My Soup subprocesses in fresh Herdr terminals and sends each launch command through hc. |
| [**decocms/chat**](https://github.com/decocms/chat) | 24 | Pairs Herdr workspaces with deco.chat rooms via TypeScript CLI and MCP, opening Claude Code or Codex per room and polling unread messages. |
| [**feigo313/oh-my-pi-zh**](https://github.com/feigo313/oh-my-pi-zh) | 20 | Launches commands in Herdr terminals from the Chinese-language Windows build of Oh My Pi. |
| [**sisyphuslabs/fap-drivers**](https://github.com/sisyphuslabs/fap-drivers) | 4 | Runs interactive Claude, Codex or Antigravity sessions in Herdr terminals through FAP. |
| [**evilgaoshu/paseo-mux**](https://github.com/evilgaoshu/paseo-mux) | 3 | Connects Paseo chats to coding agents running in persistent Herdr Core terminals. |
| [**xxb/herdr-tui**](https://github.com/xxb/herdr-tui) | 3 | Synchronizes spaces and tabs between a lightweight terminal client and herdr-core. |
| [**alws34/ha-agent-sessions**](https://github.com/alws34/ha-agent-sessions) | 3 | Starts and resumes Herdr agent sessions from Home Assistant, grouped by folder. |
| [**digiogithub/agentd**](https://github.com/digiogithub/agentd) | 3 | Exposes persistent agentd sessions to Herdr desktop and mobile clients through the core protocol. |
| [**DarkoKuzmanovic/tern-herd**](https://github.com/DarkoKuzmanovic/tern-herd) | 3 | Displays and steers a herdr-core tree of Claude Code and Codex terminals in Tern via a Luau plugin with 4 status filters and an Activity inbox. |
| [**Danh295/herdr-bridge**](https://github.com/Danh295/herdr-bridge) | 2 | Mirrors Herdr TUI agents into Herdr Core so you can control them from the official mobile app. |
| [**seefs001/dsh-plugins**](https://github.com/seefs001/dsh-plugins) | 2 | Connects DeepSeek Harness to persistent herdr-core terminals, agent status trees and SSH machines. |
| [**yjsoon/herdrex-bridge**](https://github.com/yjsoon/herdrex-bridge) | 2 | Maps live herdr-core terminals into titled Rex windows via Python, syncing two-way I/O and resizes with --observe, --once, and --dry-run. |
| [**M1racleShih/herdr-agent-bridge**](https://github.com/M1racleShih/herdr-agent-bridge) | 2 | Routes Hermes Agent and Grok Bot to Pi and Codex CLI in herdr-core via Python, keeping threads while verifying git diffs and test exit codes. |
| [**spiritledsoftware/t3pane**](https://github.com/spiritledsoftware/t3pane) | 1 | Displays T3 Code sessions in native split panes inside the Herdr app. |
| [**RookieZoe/tern-plugin-herdr-picker**](https://github.com/RookieZoe/tern-plugin-herdr-picker) | 1 | Opens an existing herdr-core terminal in a Tern split through a pane picker. |
| [**indesperate/kitty-herdr**](https://github.com/indesperate/kitty-herdr) | 1 | Adds a terminal hub, dock and notifications for Herdr Core inside Kitty. |
| [**jnotsknab/muxswarm-herdr-integrations**](https://github.com/jnotsknab/muxswarm-herdr-integrations) | 1 | Streams Mux-Swarm status and subagents to Herdr via Python hooks, /herdr commands, and herdr_* tools with 5 layouts, 3 mods, and 2 hc templates. |
| [**FiliArrochada/Herdr.NET**](https://github.com/FiliArrochada/Herdr.NET) | 1 | Provides a strongly typed async .NET client library and NuGet package for herdr-core over Unix sockets, Windows named pipes, or hc connect. Supports framed JSON-RPC 2.0 calls, flow-controlled terminal streams, typed event subscriptions, a live TerminalMirror, and ConnectionSupervisor reconnects. |
| [**shuguangnet/kettu-herdr-sync**](https://github.com/shuguangnet/kettu-herdr-sync) | 0 | Lists Kettu sessions alongside Herdr terminals and lets you transfer sessions in either direction. |
| [**swcstudiospace/continuum**](https://github.com/swcstudiospace/continuum) | 0 | Runs Continuum subprocesses in separate Herdr terminals and closes them through hc when needed. |
| [**nettzsu/epimelios**](https://github.com/nettzsu/epimelios) | 0 | Lets Hermes control external coding agents running in persistent herdr-core terminals. |
| [**openvandra/vandra-agy-plugin**](https://github.com/openvandra/vandra-agy-plugin) | 0 | Connects Vandra to Antigravity CLI sessions through a herdr-core plugin. |
| [**KOP-XIAO/alma-magpie-bridge**](https://github.com/KOP-XIAO/alma-magpie-bridge) | 0 | Renders the Herdr Magpie mod inside Alma on macOS through a local bridge. |
| [**barnuri/herdr-hc-attach**](https://github.com/barnuri/herdr-hc-attach) | 0 | Mirrors live herdr-core terminals in Herdr TUI panes for shared access. |
| [**wr1/hb**](https://github.com/wr1/hb) | 0 | Attaches to running herdr-core terminals from a status bar shared across coding agents. |
| [**junousia/tmux-agent-panes**](https://github.com/junousia/tmux-agent-panes) | 0 | Connects tmux panes to persistent coding agent terminals managed by herdr-core. |
| [**rimmer/gascity-pack-herdr-core**](https://github.com/rimmer/gascity-pack-herdr-core) | 0 | Runs Gas City sessions in persistent Herdr Core terminals. |
| [**xiaoyumuxi/lithe-plugin-alma-herdr**](https://github.com/xiaoyumuxi/lithe-plugin-alma-herdr) | 0 | Connects Lithe chats to persistent Herdr terminals running Claude Code, Codex or Pi. |
| [**get-outpost/outpost-herdr**](https://github.com/get-outpost/outpost-herdr) | 0 | Mirrors Herdr Core agents as Outpost sessions and routes phone commands back. |
| [**demetre19/omp-annotation**](https://github.com/demetre19/omp-annotation) | 0 | Sends annotated website feedback from Brave to Oh My Pi in Herdr. |
| [**reta-ygs/rex-herdr**](https://github.com/reta-ygs/rex-herdr) | 0 | Attaches Rex panes to Herdr Core terminals and restores them after restarts. |
| [**alimohammed1624/corral-tui**](https://github.com/alimohammed1624/corral-tui) | 0 | Adds split panes and kitty graphics to a herdr-core and Rex terminal client. |
| [**Dappen24/swamp-herdr-desktop-app**](https://github.com/Dappen24/swamp-herdr-desktop-app) | 0 | Lets Swamp workflows inspect Herdr panes and open new spaces. |
| [**EveGoodEvening/t3-herdr-bridge**](https://github.com/EveGoodEvening/t3-herdr-bridge) | 0 | Mirrors a T3 Code conversation in a read-only herdr-core terminal. |
| [**hong-yi/corgi**](https://github.com/hong-yi/corgi) | 0 | Gives herdr-core terminals a tmux-style interface for managing persistent sessions. |
| [**king0980692/herdr-tui**](https://github.com/king0980692/herdr-tui) | 0 | Provides a terminal workspace for viewing herdr-core sessions across machines. |
| [**Siriuskangkang/DSH**](https://github.com/Siriuskangkang/DSH) | 0 | Lets DeepSeek Harness control Herdr terminals and transfer attachments across machines. |
| [**irootkernel/airlock**](https://github.com/irootkernel/airlock) | 0 | Connects multiple Herdr Core sessions to the Gul dashboard on macOS. |
| [**le30r/codex-fast**](https://github.com/le30r/codex-fast) | 0 | Preserves long pasted prompts and Enter keystrokes from hc in Windows Codex sessions. |
| [**thongntit/herdr-core-tui**](https://github.com/thongntit/herdr-core-tui) | 0 | Synchronizes Herdr Core terminal spaces and tabs with the desktop app. |
| [**noahhhx/tool-leprechaun**](https://github.com/noahhhx/tool-leprechaun) | 0 | Runs interactive Pi sessions in a Herdr space from a RuneLite panel. |
| [**NubsCarson/vibemux**](https://github.com/NubsCarson/vibemux) | 0 | Inspects and steers external Herdr Core terminals through Vibemux commands. |
| [**qianh/you-brain**](https://github.com/qianh/you-brain) | 0 | Reconnects Alma users to their Herdr panes across desktop, web and Android. |
| [**yycholla/herdr-rex-bridge**](https://github.com/yycholla/herdr-rex-bridge) | 0 | Opens Rex sessions, windows, and terminals as Herdr spaces, tabs, and panes via a Rust bridge and 2 sidebar mods, preserving I/O and resize. |
| [**Phoobobo/grokbot-bridge-herdr**](https://github.com/Phoobobo/grokbot-bridge-herdr) | 0 | Lets Grok Bot drive, watch, and take over agent panes through the gbb CLI. Posts webhooks when managed agents finish or block. |
| [**jeffarese/rex-hc-agents**](https://github.com/jeffarese/rex-hc-agents) | 0 | Displays herdr-core (hc) coding agents as live tabs in the Rex terminal sidebar and Activity view. Automatically attaches to new agent terminals and mirrors their working, waiting, and done states. |
| [**4staying/dsh-herdr-workbench**](https://github.com/4staying/dsh-herdr-workbench) | 0 | Embeds a Herdr workbench inside DeepSeek Harness so users can reattach to local and remote herdr-core instances, manage multi-machine spaces and split panes, and track coding-agent statuses in real time. Supports full terminal input, CJK IME, file and image pasting, and hc-backed machine management. |
| [**accoutmissing/dsh-herdr**](https://github.com/accoutmissing/dsh-herdr) | 0 | Connects DeepSeek Harness to herdr-core over hc connect JSON-RPC, exposing seven herdr tools for models to list, read, prompt, launch, wait on, and kill terminals. Adds a live Herdr terminal tab to the DeepSeek Harness right sidebar. |
| [**andrebras/herdr-tmux**](https://github.com/andrebras/herdr-tmux) | 0 | Docks a Herdr app panel listing tmux sessions and coding agents running in tmux, Terminal, or iTerm2 on macOS and Linux. Lets you switch sessions, start new tmux sessions in the current folder, or jump straight to a detected agent pane. |
| [**trailboss-ai/trailboss-adapters**](https://github.com/trailboss-ai/trailboss-adapters) | 0 | Provides a Rust crate implementing Trailboss's Host trait for herdr-core (hc), tmux, and tuios alongside read-only transcript parsers for Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, and Pi. Lets tools list terminals, read screens, start background sessions, and send input programmatically. |
| [**Wolfloiz/plugin-janus**](https://github.com/Wolfloiz/plugin-janus) | 0 | Connects DeepSeek Harness and the Herdr app through a two-way bridge combining a DSH plugin and a Herdr sidebar and panel mod. Lets DSH agents inspect and control Herdr panes via hc and herdr-app while Herdr users monitor, steer, and spawn DSH sessions. |

### Agent status reporters and telemetry exporters

*51 projects. Report coding-agent lifecycle states via OSC 7501, plugins, or hooks and export live session feeds.*

| Project | Stars | What it does |
|---|--:|---|
| [**kortix-ai/CompanyOS**](https://github.com/kortix-ai/CompanyOS) | 20,987 | Reports Kortix session activity to Herdr’s Agents list, including blocked turns that need a reply. |
| [**linuztx/alter-zero**](https://github.com/linuztx/alter-zero) | 215 | Reports working, waiting and finished states for Alter Zero sessions in Herdr Core. |
| [**brave/bravebot**](https://github.com/brave/bravebot) | 42 | Reports when Brave Bot is working, idle or waiting for input in the Herdr agents panel. |
| [**agi-fans/oh-my-dsh**](https://github.com/agi-fans/oh-my-dsh) | 36 | Reports DeepSeek Harness activity and session titles to Herdr through OSC 7501, including requests for input. |
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 25 | Tails DeepSeek Harness v4 zstd JSONL journals read-only, emitting OSC 7501 to herdr-core and writing agents.json for herdr-app. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Provides the bub-herdr Python monorepo plugin to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 8 | Registers DSH Desktop and web sessions as hc terminals in herdr-core with live status updates and two-way approval prompt sync. |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 5 | Mounts in running dsh web processes to emit OSC 7501 root and child records and accept terminal steering, /approve, and /reject. |
| [**gillesdandrea/bob-shim**](https://github.com/gillesdandrea/bob-shim) | 4 | Wraps the IBM Bob binary with a shell shim and hooks to emit OSC 7501 states to herdr-core and Rex, plus Herdr launch and resume. |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo CLI and Rovo Dev CLI on macOS and Linux using event hooks and state scans, reporting via pane report-agent and OSC 7501. |
| [**oartemios/freehand-herdr**](https://github.com/oartemios/freehand-herdr) | 2 | Reports Freehand agent activity and resume commands directly to Herdr Core. |
| [**jakobbeyer/herdr-kharka**](https://github.com/jakobbeyer/herdr-kharka) | 2 | Syncs local herdr-core events via a Rust daemon into a kharka replica, enriching Claude Code with context_tokens and git branches. |
| [**essence-s/herdr-status-plugins**](https://github.com/essence-s/herdr-status-plugins) | 2 | Bundles Herdr app status-bridge mods for Kilo Code and Freebuff terminals using OSC 7501. Reports working, done, blocked, and idle lifecycle states to the Agents panel alongside setup scripts. |
| [**DmitriyGolub/wick**](https://github.com/DmitriyGolub/wick) | 1 | Reports Wick’s turn and approval states so hc wait can track completion. |
| [**SomeCodecat/multiclaude**](https://github.com/SomeCodecat/multiclaude) | 1 | Publishes live activity from Claude Code delegates to the Herdr mascots mod. |
| [**Maidang1/pylon**](https://github.com/Maidang1/pylon) | 1 | Reports Pylon activity to Herdr Core and distinguishes permission requests from questions. |
| [**weaming/zbot**](https://github.com/weaming/zbot) | 1 | Reports the assistant’s terminal activity to Herdr Core from a Bun-based chat interface. |
| [**AsafDafna/stint**](https://github.com/AsafDafna/stint) | 1 | Attributes macOS work time to projects using the active Herdr terminal’s directory. |
| [**jondlorenzo/herdr-freebuff**](https://github.com/jondlorenzo/herdr-freebuff) | 1 | Runs Freebuff inside a Herdr TUI pane on Linux, macOS, and Windows and reports live idle, working, and blocked states to the sidebar. Supports native notifications, agent wait commands, and conversation restore across restarts. |
| [**simensollie/aw-watcher-herdr**](https://github.com/simensollie/aw-watcher-herdr) | 1 | Records focused Herdr workspaces and concurrent agent activity in ActivityWatch on macOS, for both the Herdr app and Herdr TUI. |
| [**Delemangi/cowbell**](https://github.com/Delemangi/cowbell) | 0 | Shares the number and activity of your Herdr agents through Discord Rich Presence. |
| [**TheElysium/vibe-herdr**](https://github.com/TheElysium/vibe-herdr) | 0 | Reports Mistral Vibe session activity to the Herdr app through terminal status messages. |
| [**viiducc/vicrew**](https://github.com/viiducc/vicrew) | 0 | Reports each ticket worker’s status to Herdr so you can spot blocked agents in the office layout. |
| [**kazimshah39/pi-herdr-activity**](https://github.com/kazimshah39/pi-herdr-activity) | 0 | Keeps Pi marked as working in Herdr until background agents finish while still showing questions immediately. |
| [**GalaxNet-Ltd/novascale-agent**](https://github.com/GalaxNet-Ltd/novascale-agent) | 0 | Relays Herdr Core agent activity to NovaScale for mobile push notifications. |
| [**irootkernel/herdr-zcode**](https://github.com/irootkernel/herdr-zcode) | 0 | Reports ZCode session status to Herdr Core while you review proposed changes. |
| [**Lysanleo/aw-watcher-herdr**](https://github.com/Lysanleo/aw-watcher-herdr) | 0 | Records focused Herdr tabs and background agent activity in ActivityWatch. |
| [**sundy-li/evot-bridge**](https://github.com/sundy-li/evot-bridge) | 0 | Reports evot agent activity to the Herdr app from terminal sessions. |
| [**JMitnik/herdr-setup**](https://github.com/JMitnik/herdr-setup) | 0 | Reports coding agent tasks and run status to Herdr panels through Ranch. |
| [**nchapman/pi-extensions**](https://github.com/nchapman/pi-extensions) | 0 | Keeps Pi marked as working while background extensions finish their tasks. |
| [**tmszcncl/kiu_go**](https://github.com/tmszcncl/kiu_go) | 0 | Reports queued command status to Herdr Core through OSC 7501. |
| [**jamesla/gg**](https://github.com/jamesla/gg) | 0 | Reports development progress to Herdr while generating tests and code from numbered specifications. |
| [**saxeum/phlaude-code**](https://github.com/saxeum/phlaude-code) | 0 | Reports chat activity and session resume commands directly to the Herdr desktop app. |
| [**srnnkls/linea**](https://github.com/srnnkls/linea) | 0 | Displays the matching Herdr terminal in Claude Code’s status line. |
| [**ChrisKalahiki/manao**](https://github.com/ChrisKalahiki/manao) | 0 | Records Herdr agent state changes in SQLite alongside tasks and appointments. |
| [**timurproko/a1**](https://github.com/timurproko/a1) | 0 | Reports A1 session identity and heartbeats directly to local or remote Herdr Core. |
| [**krestomantsi/mimir**](https://github.com/krestomantsi/mimir) | 0 | Reports Mimir's working, idle, completed and error states to Herdr through OSC 7501. |
| [**ansidev/pi-ask-user-question**](https://github.com/ansidev/pi-ask-user-question) | 0 | Marks Pi as waiting for input in Herdr while question forms are open. |
| [**robgarrett/hermes-thin**](https://github.com/robgarrett/hermes-thin) | 0 | Reports Hermes gateway activity and sign-in waits to Herdr through OSC 7501. |
| [**lufox-digital/herdr-bg-activity**](https://github.com/lufox-digital/herdr-bg-activity) | 0 | Marks idle Claude Code agents that still run monitors or background shells. Includes Herdr app mods and a layout with service links. |
| [**shu-go/hcstatus**](https://github.com/shu-go/hcstatus) | 0 | Emits OSC 7501 working, blocked, idle, done, and error status sequences from the command line or a reusable Go package, including wrapping arbitrary commands with `hcstatus run`. Updates terminal window titles and optionally renames Herdr app tabs when running inside herdr-core. |
| [**Torbraw/opencode-herdr-app-bridge**](https://github.com/Torbraw/opencode-herdr-app-bridge) | 0 | Publishes OpenCode tab, session title, activity, and model details to the Herdr app so the sidebar shows them. Clicking a session focuses its OpenCode tab. |
| [**jspoynor/herdr-hermes-status**](https://github.com/jspoynor/herdr-hermes-status) | 0 | Makes classic Hermes Agent terminal sessions appear in the Herdr app as agents with Working, Idle, or Blocked status through OSC 7501, including over SSH. |
| [**ngyingkai/traecli-herdr**](https://github.com/ngyingkai/traecli-herdr) | 0 | Wraps TRAE CLI so Herdr panes report a real agent identity and live status through the pane report-agent API, and records a resume command per pane. |
| [**njs14/herdr-kiro-pulse**](https://github.com/njs14/herdr-kiro-pulse) | 0 | Reports Kiro CLI V3 sessions to the Herdr app and TUI as working, blocked, or done through OSC 7501 instead of showing idle. Distinguishes permission prompts and question panels. |
| [**sjennings/polytoken-herdr-core**](https://github.com/sjennings/polytoken-herdr-core) | 0 | Reports Polytoken session status to herdr-core through hooks and adds Polytoken to the Herdr app agent menu. Includes a pane mod to start or resume sessions and check the install. |
| [**oniricosistemas/herd-osc-reporter**](https://github.com/oniricosistemas/herd-osc-reporter) | 0 | Polls herdr-core panes on Linux, matches configurable screen regexes for unsupported coding agents, and injects OSC 7501 status sequences into their PTY so they appear in the Herdr app Agents panel. Also correlates pane activity with agent logs and databases to display conversation titles. |
| [**aravindhsampath/hax-herdr**](https://github.com/aravindhsampath/hax-herdr) | 0 | Wraps the hax coding agent to report live idle, working, and done states to Herdr via OSC 7501 by tailing its active session log without modifying hax. Registers a hax entry in the Herdr app programs menu for launching directly from the tab bar. |
| [**hoshinotsuyoshi/herdr-gh-inbox**](https://github.com/hoshinotsuyoshi/herdr-gh-inbox) | 0 | Runs a terminal inbox for unread GitHub participating notifications inside a Herdr app tab or hc terminal and reports Needs-you status via OSC 7501. Groups review requests and mentions first, previews notification bodies and comments, and lets users open or mark items read. |
| [**hoshinotsuyoshi/herdr-slack-inbox**](https://github.com/hoshinotsuyoshi/herdr-slack-inbox) | 0 | Runs a read-only terminal inbox for Slack DMs and mentions inside an hc terminal via Codex's Slack plugin without LLM turns and reports Needs-you status via OSC 7501. Polls channels incrementally and outputs interactive TUI views or JSON Lines. |
| [**sicruse/hermes-program-status**](https://github.com/sicruse/hermes-program-status) | 0 | Reports classic Hermes Agent CLI and gateway lifecycle states (idle, working, blocked, done, and error) to herdr-core and the Herdr desktop and mobile apps via OSC 7501. Uses documented Hermes plugin hooks without patching Hermes and ignores smart-approved prompts. |

### Chat bots, messaging bridges and webhook alerts

*20 projects. Push agent alerts to chat or webhook channels and relay two-way replies, approvals, and prompts back to Herdr.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**TMLlaboratory/cctag**](https://github.com/TMLlaboratory/cctag) | 4 | Connects Slack threads to Claude Code and Codex sessions in herdr-core terminals. |
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Bridges Telegram topics to Claude Code, Codex, or pi in Herdr, relaying replies, transcribed voice, files, and worktree/diff commands. |
| [**suinly/kodrik**](https://github.com/suinly/kodrik) | 2 | Lists Herdr panes in Kodrik chat and reads the screen of a selected agent. |
| [**yatping/herdr-push**](https://github.com/yatping/herdr-push) | 2 | Pushes Herdr blocked/idle/error alerts with 8-line output to Discord, Slack, ntfy, Bark, webhooks, and Telegram with choice buttons and /keys. |
| [**yunusemregul/herdr-telegram**](https://github.com/yunusemregul/herdr-telegram) | 1 | Routes messages from each Herdr space to its own Telegram topic through a coordinating agent. |
| [**azhonglee/feishu-bridge-herdr**](https://github.com/azhonglee/feishu-bridge-herdr) | 1 | Posts agent alerts to Feishu and routes replies back to Herdr terminals. |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Polls Herdr TUI panes to alert Telegram, Discord, and Slack in parallel, relaying menu/(y/n) buttons and editing alerts in place once selected. |
| [**THL-AI/herdr-link**](https://github.com/THL-AI/herdr-link) | 1 | Maps Herdr spaces to rooms and tabs to threads via Discord, Telegram, or JSON-RPC with approval/form buttons, tab control, and an app bar mod. |
| [**paper3300/herdr-slackbot**](https://github.com/paper3300/herdr-slackbot) | 1 | Connects Claude Code and Codex to Slack Socket Mode on Windows with one DM thread per agent, App Home, /herdr modals, and approval buttons. |
| [**shantamg/telegram-control**](https://github.com/shantamg/telegram-control) | 0 | Routes Telegram replies and voice notes to Claude Code or Codex sessions in Herdr. |
| [**spoj/tg-bot3**](https://github.com/spoj/tg-bot3) | 0 | Assigns each Telegram conversation its own interactive Herdr agent terminal. |
| [**ahjsrhj/herdr-notice**](https://github.com/ahjsrhj/herdr-notice) | 0 | Sends Herdr agent status changes to iPhones and Apple Watches through Bark. |
| [**tino926/herdr-app-telegram**](https://github.com/tino926/herdr-app-telegram) | 0 | Controls and monitors agents in the Herdr desktop app from Telegram. |
| [**Yaron9/feishu-terminal**](https://github.com/Yaron9/feishu-terminal) | 0 | Links each Feishu topic to a live Claude Code session in Herdr. |
| [**mmlvc/herdr-tg**](https://github.com/mmlvc/herdr-tg) | 0 | Routes private Telegram channel replies to live Herdr coding agents. |
| [**Blackrobe/foreman-telegram-relay**](https://github.com/Blackrobe/foreman-telegram-relay) | 0 | Relays instructions from a paired Telegram chat to a local Herdr agent. |
| [**atreya2011/herdr-connect**](https://github.com/atreya2011/herdr-connect) | 0 | Bridges local herdr-core coding-agent terminals to Discord and Slack with two-way chat threads and channels. Streams agent replies, activity, permission cards, and question prompts to chat and delivers owner responses back to the matching session. |
| [**e06/hc-notify**](https://github.com/e06/hc-notify) | 0 | Watches herdr-core (hc) terminals in the background and posts customizable completion or failure alerts with recent output to Zulip and Raft. Supports inline or file-based templates and direct one-off notifications. |
| [**derrick5335/telegram-herdr-pi**](https://github.com/derrick5335/telegram-herdr-pi) | 0 | Connects interactive Pi coding-agent sessions in Herdr TUI, the Herdr app, and Rex to Telegram forum topics with live draft streaming and inline question prompts. Syncs bidirectional steering, file attachments, and status reactions across local terminals and Telegram. |
| [**weskor/nudge**](https://github.com/weskor/nudge) | 0 | Sends a webhook event when agents finish or get blocked and delivers the reply into the agent's pane. Rate-limits, skips the focused pane, and redacts secrets. |

### Voice control, dictation and audio alerts

*24 projects. Steer agents by voice, dictate into panes, and play spoken updates or audio alerts on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 49 | Links a 340px Herdr panel and TestFlight iPhone app via a Go orchestrator to speak updates and steer Claude Code, Codex, or DeepSeek by voice. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 15 | Speaks offline Spanish TTS alerts on CPU via a Herdr TUI plugin, status-bar mod, Pi extension, and OpenCode plugin, plus remote audio over SSH. |
| [**PerIPan/OpenWhisperer**](https://github.com/PerIPan/OpenWhisperer) | 10 | Reads Claude Code replies aloud for hcGUI users with separate voices per agent. |
| [**felipefdl/noberro**](https://github.com/felipefdl/noberro) | 3 | Sends spoken instructions to Herdr agents from a Mac, iPhone or Apple Watch. |
| [**x-zh/herdr-voice**](https://github.com/x-zh/herdr-voice) | 1 | Transcribes speech offline into Herdr terminals while you hold Space. |
| [**shanev/herdr-voice**](https://github.com/shanev/herdr-voice) | 1 | Steers Herdr agents by voice via Hermes or Vux, spawns isolated git worktrees, and ships TUI/herdr-core skills plus a desk-alerts plugin. |
| [**yigitkonur/herdr-whistle**](https://github.com/yigitkonur/herdr-whistle) | 0 | Turns speech into editable prompts in the focused Herdr terminal and sends them on voice command. |
| [**globaljake/yolasso**](https://github.com/globaljake/yolasso) | 0 | Lets you talk to running Herdr agents from your Mac menu bar or iPhone. |
| [**kirinchen/voicetype-kit**](https://github.com/kirinchen/voicetype-kit) | 0 | Sends dictated prompts to selected local or remote Herdr terminals using a hotkey. |
| [**maztohir/walkie**](https://github.com/maztohir/walkie) | 0 | Lets you talk from your phone to Claude Code running in remote Herdr terminals. |
| [**xDelph/jarvis**](https://github.com/xDelph/jarvis) | 0 | Announces waiting Herdr agents aloud and runs background tasks in dedicated terminals. |
| [**c-nelson/parley**](https://github.com/c-nelson/parley) | 0 | Dictates prompts to Pi or Claude Code from macOS and reads replies aloud. |
| [**ikawaha/flapper**](https://github.com/ikawaha/flapper) | 0 | Returns you to the originating Herdr terminal from Claude Code notifications. |
| [**MackHalliday/herdr-layout-mack**](https://github.com/MackHalliday/herdr-layout-mack) | 0 | Reads the latest agent reply aloud with adjustable playback speed. |
| [**SeeThruHead/sth-dictate**](https://github.com/SeeThruHead/sth-dictate) | 0 | Sends speech transcribed by your Whisper server into the focused Herdr pane. |
| [**kichinosukey/voice-relay**](https://github.com/kichinosukey/voice-relay) | 0 | Dictates text into Claude Code or Antigravity terminals with a macOS shortcut. |
| [**TheRealHaoLiu/herdr-voice**](https://github.com/TheRealHaoLiu/herdr-voice) | 0 | Sends spoken instructions to Herdr agents and reads replies aloud on mobile devices. |
| [**human30/herdr-callbar**](https://github.com/human30/herdr-callbar) | 0 | Adds voice conversations with local and remote agents to Herdr. |
| [**AddisonGoolsbee/mouthpiece**](https://github.com/AddisonGoolsbee/mouthpiece) | 0 | Dictates into the focused Herdr pane using on-device speech recognition on macOS. |
| [**gamako/nrt**](https://github.com/gamako/nrt) | 0 | Sends browser dictation to Claude Code in the active Herdr Core pane. |
| [**aaronkaipf/relay**](https://github.com/aaronkaipf/relay) | 0 | Connects voice input and spoken replies to existing Herdr Core agents on macOS. |
| [**Powerscore/agents-assemble**](https://github.com/Powerscore/agents-assemble) | 0 | Opens Herdr spaces and delegates tasks to Claude Code sessions by voice. |
| [**danieluntiedt/herdr-mods**](https://github.com/danieluntiedt/herdr-mods) | 0 | Plays Age of Empires II Barracks and Siege Workshop sound effects when Herdr agents block or finish. Includes a panel to preview each sound and apply the audio paths to settings.json. |
| [**2Steaks/herdr-narrator**](https://github.com/2Steaks/herdr-narrator) | 0 | Speaks one-sentence audio summaries aloud via Kokoro or Qwen3-TTS when coding agents in Herdr TUI or Herdr app panes finish, block, or gain focus. Includes a Herdr app overlay mod for replaying lines, muting, and controlling the daemon. |

### Remote access and SSH helpers

*21 projects. Forward ports and OAuth logins over SSH, view remote files, bridge herdr-core via Dev Tunnels, and control remote Linux GUIs.*

| Project | Stars | What it does |
|---|--:|---|
| [**justn-hyeok/sshift**](https://github.com/justn-hyeok/sshift) | 1 | Previews typed input locally for remote coding agents in Herdr over SSH. |
| [**photojupi/herdvia**](https://github.com/photojupi/herdvia) | 1 | Connects remote Herdr machines over encrypted peer-to-peer links without requiring SSH. |
| [**Autsunset/herdr-porthole**](https://github.com/Autsunset/herdr-porthole) | 1 | Browses remote machines and previews files through SSH from Herdr on Windows. |
| [**jakub-tucek/herdr-pocket**](https://github.com/jakub-tucek/herdr-pocket) | 1 | Reopens desktop Herdr sessions through an SSH terminal interface sized for phones. |
| [**KaiWiehe/ssh_manager**](https://github.com/KaiWiehe/ssh_manager) | 1 | Opens multiple SSH connections as persistent tabs in the Herdr desktop app on Windows. |
| [**jeffarese/herdr-remote-open**](https://github.com/jeffarese/herdr-remote-open) | 1 | Forwards localhost ports and OAuth callbacks over SSH to a Mac browser and shows remote images, Markdown, and screenshots in a floating viewer. |
| [**Syndim/herdr-devtunnel**](https://github.com/Syndim/herdr-devtunnel) | 1 | Bridges remote hc sessions to loopback over owner-only Microsoft Dev Tunnels without SSH, registering and reconnecting Herdr client machines. |
| [**ovestokke/herdr-app-ssh-links**](https://github.com/ovestokke/herdr-app-ssh-links) | 1 | Opens remote localhost HTTP and HTTPS links in your local browser when Cmd-clicked on macOS or Ctrl-clicked on Linux in a remote Herdr app terminal, preserving path, query, and fragment over an SSH tunnel. Bundles a native Go tunnel helper and exposes active tunnels in the command palette. |
| [**ninehills/herdr-relay**](https://github.com/ninehills/herdr-relay) | 0 | Connects herdr-core controllers and remote hosts through an encrypted WebSocket relay using hc machine add. |
| [**bferg314/qissh**](https://github.com/bferg314/qissh) | 0 | Opens SSH connections from a host dashboard in new Herdr tabs. |
| [**alanhoff/herdrd**](https://github.com/alanhoff/herdrd) | 0 | Discovers trusted herdr-core machines and connects them over Iroh. |
| [**cskwork/naver-cloud-vpn-skill**](https://github.com/cskwork/naver-cloud-vpn-skill) | 0 | Checks whether a remote Mac is available for VPN sign-in through Herdr Core. |
| [**mvysny/horda-herdr**](https://github.com/mvysny/horda-herdr) | 0 | Connects Herdr Mobile to several virtual machines through one Horda gateway. |
| [**msharp9/herdr-link**](https://github.com/msharp9/herdr-link) | 0 | Links herdr-core instances over Tailscale without managing SSH keys. |
| [**phiendp/herdr-port-forward**](https://github.com/phiendp/herdr-port-forward) | 0 | Forwards remote development servers to localhost automatically from the Herdr app. |
| [**diamondT/remote-devbox**](https://github.com/diamondT/remote-devbox) | 0 | Exposes Herdr Core over Tailscale through a container with a private SSH server. |
| [**ive2go/agent-bridge**](https://github.com/ive2go/agent-bridge) | 0 | Relays messages from phones or cloud agents to Herdr terminals through hc. |
| [**AlexanderPV11/ssh-access**](https://github.com/AlexanderPV11/ssh-access) | 0 | Connects the Herdr phone app to Windows terminals over SSH and Tailscale. |
| [**chsotelo/devmesh**](https://github.com/chsotelo/devmesh) | 0 | Connects remote Herdr machines through WireGuard with automatic reverse SSH fallback. |
| [**tvup/ha-app-ssh-edge**](https://github.com/tvup/ha-app-ssh-edge) | 0 | Adds optional herdr-core support to Home Assistant for remote terminals over SSH. |
| [**TolemyW/bash-screen**](https://github.com/TolemyW/bash-screen) | 0 | Drives remote Ubuntu 22.04+ or Debian 12+ GUI apps over SSH via accessibility-tree refs, screenshot fallback, and a live Herdr preview pane. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
