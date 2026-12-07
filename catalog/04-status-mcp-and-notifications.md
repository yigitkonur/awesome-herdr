# Awesome Herdr: Agent status, MCP and notifications

The full list for domain 4 of [Awesome Herdr](../README.md#4-agent-status-mcp-and-notifications), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4).

- [MCP and ACP bridges for AI clients (8)](#mcp-and-acp-bridges-for-ai-clients)
- [Bridges to other terminals and agent platforms (14)](#bridges-to-other-terminals-and-agent-platforms)
- [Agent status reporters and telemetry exporters (22)](#agent-status-reporters-and-telemetry-exporters)
- [Chat bots, messaging bridges and webhook alerts (9)](#chat-bots-messaging-bridges-and-webhook-alerts)
- [Voice control, dictation and audio alerts (5)](#voice-control-dictation-and-audio-alerts)
- [Remote access and SSH helpers (4)](#remote-access-and-ssh-helpers)

---

## 4. Agent status, MCP and notifications

*62 projects. Status reporters, MCP servers, chat bridges and alerts that connect agents to herdr-core.*

### MCP and ACP bridges for AI clients

*8 projects. Expose local or remote Herdr panes, workspaces, and coding agents to ChatGPT, Claude, Grok, and other MCP clients.*

| Project | Stars | What it does |
|---|--:|---|
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Exposes 18 FS, patch, Git, and test tools over an OAuth Cloudflare Worker endpoint to manage local Herdr workspaces and dispatch coding agents. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Wraps ~35 herdr CLI commands in 7 stdio tools to manage local or remote herdr TUI and hc agents, plus 5 read-only transcript search tools. |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 3 | Connects MCP clients to Herdr and hc agents via a hosted outbound WebSocket relay with zero inbound ports to stream status and message them. |
| [**nytafar/herdr-spawn**](https://github.com/nytafar/herdr-spawn) | 1 | Starts coding agents in hc spaces or herdr panes via MCP with an optional web UI, returning Claude Code Remote Control links or live terminals. |
| [**ArnoChenFx/rovloom**](https://github.com/ArnoChenFx/rovloom) | 1 | Exposes local Herdr, herdr-core, and Luvus sessions across multiple machines through a self-hosted MCP gateway and outbound device connectors. Provides explicit device, runtime, and session targeting with Bearer-token access controls and a browser management page. |
| [**yonatangross/herdr-desktop-bridge**](https://github.com/yonatangross/herdr-desktop-bridge) | 0 | Runs a stdio MCP server that lets Claude Desktop or any MCP client read a Herdr floor and leave messages for agents. Gives the client a mailbox and a doorbell without control of the panes. |
| [**BTL00/herdr-mcp**](https://github.com/BTL00/herdr-mcp) | 0 | Exposes herdr-core (hc) terminal inspection, background execution, waiting, key presses, and ephemeral sessions as an MCP server for Claude and other AI clients. Runs as a single zero-dependency Node.js script with an optional read-only mode. |
| [**polpo666/herdr-core-mcp**](https://github.com/polpo666/herdr-core-mcp) | 0 | Exposes local and federated herdr-core terminals to ChatGPT web as a remote MCP server over Streamable HTTP with OAuth 2.1 authentication. Supports listing, reading, waiting on, messaging, and interrupting terminals while logging all writes. |

### Bridges to other terminals and agent platforms

*14 projects. Connect Herdr workspaces and herdr-core terminals to Tern, Rex, deco.chat, Mux-Swarm, and external agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**decocms/chat**](https://github.com/decocms/chat) | 16 | Pairs Herdr workspaces with deco.chat rooms via TypeScript CLI and MCP, opening Claude Code or Codex per room and polling unread messages. |
| [**DarkoKuzmanovic/tern-herd**](https://github.com/DarkoKuzmanovic/tern-herd) | 2 | Displays and steers a herdr-core tree of Claude Code and Codex terminals in Tern via a Luau plugin with 4 status filters and an Activity inbox. |
| [**yjsoon/herdrex-bridge**](https://github.com/yjsoon/herdrex-bridge) | 2 | Maps live herdr-core terminals into titled Rex windows via Python, syncing two-way I/O and resizes with --observe, --once, and --dry-run. |
| [**M1racleShih/herdr-agent-bridge**](https://github.com/M1racleShih/herdr-agent-bridge) | 1 | Routes Hermes Agent and Grok Bot to Pi and Codex CLI in herdr-core via Python, keeping threads while verifying git diffs and test exit codes. |
| [**jnotsknab/muxswarm-herdr-integrations**](https://github.com/jnotsknab/muxswarm-herdr-integrations) | 1 | Streams Mux-Swarm status and subagents to Herdr via Python hooks, /herdr commands, and herdr_* tools with 5 layouts, 3 mods, and 2 hc templates. |
| [**yycholla/herdr-rex-bridge**](https://github.com/yycholla/herdr-rex-bridge) | 0 | Opens Rex sessions, windows, and terminals as Herdr spaces, tabs, and panes via a Rust bridge and 2 sidebar mods, preserving I/O and resize. |
| [**Phoobobo/grokbot-bridge-herdr**](https://github.com/Phoobobo/grokbot-bridge-herdr) | 0 | Lets Grok Bot drive, watch, and take over agent panes through the gbb CLI. Posts webhooks when managed agents finish or block. |
| [**jeffarese/rex-hc-agents**](https://github.com/jeffarese/rex-hc-agents) | 0 | Displays herdr-core (hc) coding agents as live tabs in the Rex terminal sidebar and Activity view. Automatically attaches to new agent terminals and mirrors their working, waiting, and done states. |
| [**4staying/dsh-herdr-workbench**](https://github.com/4staying/dsh-herdr-workbench) | 0 | Embeds a Herdr workbench inside DeepSeek Harness so users can reattach to local and remote herdr-core instances, manage multi-machine spaces and split panes, and track coding-agent statuses in real time. Supports full terminal input, CJK IME, file and image pasting, and hc-backed machine management. |
| [**accoutmissing/dsh-herdr**](https://github.com/accoutmissing/dsh-herdr) | 0 | Connects DeepSeek Harness to herdr-core over hc connect JSON-RPC, exposing seven herdr tools for models to list, read, prompt, launch, wait on, and kill terminals. Adds a live Herdr terminal tab to the DeepSeek Harness right sidebar. |
| [**andrebras/herdr-tmux**](https://github.com/andrebras/herdr-tmux) | 0 | Docks a Herdr app panel listing tmux sessions and coding agents running in tmux, Terminal, or iTerm2 on macOS and Linux. Lets you switch sessions, start new tmux sessions in the current folder, or jump straight to a detected agent pane. |
| [**FiliArrochada/Herdr.NET**](https://github.com/FiliArrochada/Herdr.NET) | 0 | Provides a strongly typed async .NET client library and NuGet package for herdr-core over Unix sockets, Windows named pipes, or hc connect. Supports framed JSON-RPC 2.0 calls, flow-controlled terminal streams, typed event subscriptions, a live TerminalMirror, and ConnectionSupervisor reconnects. |
| [**trailboss-ai/trailboss-adapters**](https://github.com/trailboss-ai/trailboss-adapters) | 0 | Provides a Rust crate implementing Trailboss's Host trait for herdr-core (hc), tmux, and tuios alongside read-only transcript parsers for Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, and Pi. Lets tools list terminals, read screens, start background sessions, and send input programmatically. |
| [**Wolfloiz/plugin-janus**](https://github.com/Wolfloiz/plugin-janus) | 0 | Connects DeepSeek Harness and the Herdr app through a two-way bridge combining a DSH plugin and a Herdr sidebar and panel mod. Lets DSH agents inspect and control Herdr panes via hc and herdr-app while Herdr users monitor, steer, and spawn DSH sessions. |

### Agent status reporters and telemetry exporters

*22 projects. Report coding-agent lifecycle states via OSC 7501, plugins, or hooks and export live session feeds.*

| Project | Stars | What it does |
|---|--:|---|
| [**mitkox/dsh-herdr**](https://github.com/mitkox/dsh-herdr) | 24 | Tails DeepSeek Harness v4 zstd JSONL journals read-only, emitting OSC 7501 to herdr-core and writing agents.json for herdr-app. |
| [**bubbuild/bub-contrib**](https://github.com/bubbuild/bub-contrib) | 19 | Provides the bub-herdr Python monorepo plugin to report bub chat working, idle, done, and error states to herdr-core via OSC 7501. |
| [**Hariketsu/dsh-herdr-bridge**](https://github.com/Hariketsu/dsh-herdr-bridge) | 7 | Registers DSH Desktop and web sessions as hc terminals in herdr-core with live status updates and two-way approval prompt sync. |
| [**btspoony/dsh-supervision**](https://github.com/btspoony/dsh-supervision) | 4 | Mounts in running dsh web processes to emit OSC 7501 root and child records and accept terminal steering, /approve, and /reject. |
| [**usrivastava92/herdr-rovo-dev**](https://github.com/usrivastava92/herdr-rovo-dev) | 3 | Detects Rovo CLI and Rovo Dev CLI on macOS and Linux using event hooks and state scans, reporting via pane report-agent and OSC 7501. |
| [**gillesdandrea/bob-shim**](https://github.com/gillesdandrea/bob-shim) | 3 | Wraps the IBM Bob binary with a shell shim and hooks to emit OSC 7501 states to herdr-core and Rex, plus Herdr launch and resume. |
| [**jakobbeyer/herdr-kharka**](https://github.com/jakobbeyer/herdr-kharka) | 2 | Syncs local herdr-core events via a Rust daemon into a kharka replica, enriching Claude Code with context_tokens and git branches. |
| [**essence-s/herdr-status-plugins**](https://github.com/essence-s/herdr-status-plugins) | 2 | Bundles Herdr app status-bridge mods for Kilo Code and Freebuff terminals using OSC 7501. Reports working, done, blocked, and idle lifecycle states to the Agents panel alongside setup scripts. |
| [**jond34/herdr-freebuff**](https://github.com/jond34/herdr-freebuff) | 1 | Runs Freebuff inside a Herdr TUI pane on Linux, macOS, and Windows and reports live idle, working, and blocked states to the sidebar. Supports native notifications, agent wait commands, and conversation restore across restarts. |
| [**lufox-digital/herdr-bg-activity**](https://github.com/lufox-digital/herdr-bg-activity) | 0 | Marks idle Claude Code agents that still run monitors or background shells. Includes Herdr app mods and a layout with service links. |
| [**shu-go/hcstatus**](https://github.com/shu-go/hcstatus) | 0 | Emits OSC 7501 working, blocked, idle, done, and error status sequences from the command line or a reusable Go package, including wrapping arbitrary commands with `hcstatus run`. Updates terminal window titles and optionally renames Herdr app tabs when running inside herdr-core. |
| [**Torbraw/opencode-herdr-app-bridge**](https://github.com/Torbraw/opencode-herdr-app-bridge) | 0 | Publishes OpenCode tab, session title, activity, and model details to the Herdr app so the sidebar shows them. Clicking a session focuses its OpenCode tab. |
| [**jspoynor/herdr-hermes-status**](https://github.com/jspoynor/herdr-hermes-status) | 0 | Makes classic Hermes Agent terminal sessions appear in the Herdr app as agents with Working, Idle, or Blocked status through OSC 7501, including over SSH. |
| [**ngyingkai/traecli-herdr**](https://github.com/ngyingkai/traecli-herdr) | 0 | Wraps TRAE CLI so Herdr panes report a real agent identity and live status through the pane report-agent API, and records a resume command per pane. |
| [**njs14/herdr-kiro-pulse**](https://github.com/njs14/herdr-kiro-pulse) | 0 | Reports Kiro CLI V3 sessions to the Herdr app and TUI as working, blocked, or done through OSC 7501 instead of showing idle. Distinguishes permission prompts and question panels. |
| [**sjennings/polytoken-herdr-core**](https://github.com/sjennings/polytoken-herdr-core) | 0 | Reports Polytoken session status to herdr-core through hooks and adds Polytoken to the Herdr app agent menu. Includes a pane mod to start or resume sessions and check the install. |
| [**oniricosistemas/herd-osc-reporter**](https://github.com/oniricosistemas/herd-osc-reporter) | 0 | Polls herdr-core panes on Linux, matches configurable screen regexes for unsupported coding agents, and injects OSC 7501 status sequences into their PTY so they appear in the Herdr app Agents panel. Also correlates pane activity with agent logs and databases to display conversation titles. |
| [**simensollie/aw-watcher-herdr**](https://github.com/simensollie/aw-watcher-herdr) | 0 | Records focused Herdr workspaces and concurrent agent activity in ActivityWatch on macOS, for both the Herdr app and Herdr TUI. |
| [**aravindhsampath/hax-herdr**](https://github.com/aravindhsampath/hax-herdr) | 0 | Wraps the hax coding agent to report live idle, working, and done states to Herdr via OSC 7501 by tailing its active session log without modifying hax. Registers a hax entry in the Herdr app programs menu for launching directly from the tab bar. |
| [**hoshinotsuyoshi/herdr-gh-inbox**](https://github.com/hoshinotsuyoshi/herdr-gh-inbox) | 0 | Runs a terminal inbox for unread GitHub participating notifications inside a Herdr app tab or hc terminal and reports Needs-you status via OSC 7501. Groups review requests and mentions first, previews notification bodies and comments, and lets users open or mark items read. |
| [**hoshinotsuyoshi/herdr-slack-inbox**](https://github.com/hoshinotsuyoshi/herdr-slack-inbox) | 0 | Runs a read-only terminal inbox for Slack DMs and mentions inside an hc terminal via Codex's Slack plugin without LLM turns and reports Needs-you status via OSC 7501. Polls channels incrementally and outputs interactive TUI views or JSON Lines. |
| [**sicruse/hermes-program-status**](https://github.com/sicruse/hermes-program-status) | 0 | Reports classic Hermes Agent CLI and gateway lifecycle states (idle, working, blocked, done, and error) to herdr-core and the Herdr desktop and mobile apps via OSC 7501. Uses documented Hermes plugin hooks without patching Hermes and ignores smart-approved prompts. |

### Chat bots, messaging bridges and webhook alerts

*9 projects. Push agent alerts to chat or webhook channels and relay two-way replies, approvals, and prompts back to Herdr.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Bridges Telegram topics to Claude Code, Codex, or pi in Herdr, relaying replies, transcribed voice, files, and worktree/diff commands. |
| [**yatping/herdr-push**](https://github.com/yatping/herdr-push) | 2 | Pushes Herdr blocked/idle/error alerts with 8-line output to Discord, Slack, ntfy, Bark, webhooks, and Telegram with choice buttons and /keys. |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Polls Herdr TUI panes to alert Telegram, Discord, and Slack in parallel, relaying menu/(y/n) buttons and editing alerts in place once selected. |
| [**THL-AI/herdr-link**](https://github.com/THL-AI/herdr-link) | 1 | Maps Herdr spaces to rooms and tabs to threads via Discord, Telegram, or JSON-RPC with approval/form buttons, tab control, and an app bar mod. |
| [**paper3300/herdr-slackbot**](https://github.com/paper3300/herdr-slackbot) | 0 | Connects Claude Code and Codex to Slack Socket Mode on Windows with one DM thread per agent, App Home, /herdr modals, and approval buttons. |
| [**atreya2011/herdr-connect**](https://github.com/atreya2011/herdr-connect) | 0 | Bridges local herdr-core coding-agent terminals to Discord and Slack with two-way chat threads and channels. Streams agent replies, activity, permission cards, and question prompts to chat and delivers owner responses back to the matching session. |
| [**e06/hc-notify**](https://github.com/e06/hc-notify) | 0 | Watches herdr-core (hc) terminals in the background and posts customizable completion or failure alerts with recent output to Zulip and Raft. Supports inline or file-based templates and direct one-off notifications. |
| [**derrick5335/telegram-herdr-pi**](https://github.com/derrick5335/telegram-herdr-pi) | 0 | Connects interactive Pi coding-agent sessions in Herdr TUI, the Herdr app, and Rex to Telegram forum topics with live draft streaming and inline question prompts. Syncs bidirectional steering, file attachments, and status reactions across local terminals and Telegram. |
| [**weskor/nudge**](https://github.com/weskor/nudge) | 0 | Sends a webhook event when agents finish or get blocked and delivers the reply into the agent's pane. Rate-limits, skips the focused pane, and redacts secrets. |

### Voice control, dictation and audio alerts

*5 projects. Steer agents by voice, dictate into panes, and play spoken updates or audio alerts on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 27 | Links a 340px Herdr panel and TestFlight iPhone app via a Go orchestrator to speak updates and steer Claude Code, Codex, or DeepSeek by voice. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 15 | Speaks offline Spanish TTS alerts on CPU via a Herdr TUI plugin, status-bar mod, Pi extension, and OpenCode plugin, plus remote audio over SSH. |
| [**shanev/herdr-voice**](https://github.com/shanev/herdr-voice) | 1 | Steers Herdr agents by voice via Hermes or Vux, spawns isolated git worktrees, and ships TUI/herdr-core skills plus a desk-alerts plugin. |
| [**danieluntiedt/herdr-mods**](https://github.com/danieluntiedt/herdr-mods) | 0 | Plays Age of Empires II Barracks and Siege Workshop sound effects when Herdr agents block or finish. Includes a panel to preview each sound and apply the audio paths to settings.json. |
| [**2Steaks/herdr-narrator**](https://github.com/2Steaks/herdr-narrator) | 0 | Speaks one-sentence audio summaries aloud via Kokoro or Qwen3-TTS when coding agents in Herdr TUI or Herdr app panes finish, block, or gain focus. Includes a Herdr app overlay mod for replaying lines, muting, and controlling the daemon. |

### Remote access and SSH helpers

*4 projects. Forward ports and OAuth logins over SSH, view remote files, bridge herdr-core via Dev Tunnels, and control remote Linux GUIs.*

| Project | Stars | What it does |
|---|--:|---|
| [**jeffarese/herdr-remote-open**](https://github.com/jeffarese/herdr-remote-open) | 1 | Forwards localhost ports and OAuth callbacks over SSH to a Mac browser and shows remote images, Markdown, and screenshots in a floating viewer. |
| [**Syndim/herdr-devtunnel**](https://github.com/Syndim/herdr-devtunnel) | 1 | Bridges remote hc sessions to loopback over owner-only Microsoft Dev Tunnels without SSH, registering and reconnecting Herdr client machines. |
| [**TolemyW/bash-screen**](https://github.com/TolemyW/bash-screen) | 0 | Drives remote Ubuntu 22.04+ or Debian 12+ GUI apps over SSH via accessibility-tree refs, screenshot fallback, and a live Herdr preview pane. |
| [**ovestokke/herdr-app-ssh-links**](https://github.com/ovestokke/herdr-app-ssh-links) | 0 | Opens remote localhost HTTP and HTTPS links in your local browser when Cmd-clicked on macOS or Ctrl-clicked on Linux in a remote Herdr app terminal, preserving path, query, and fragment over an SSH tunnel. Bundles a native Go tunnel helper and exposes active tunnels in the command palette. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
