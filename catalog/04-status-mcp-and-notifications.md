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

*8 projects. Expose Herdr panes, workspaces, and agent sessions to ChatGPT, Claude Desktop, and other MCP or ACP clients.*

| Project | Stars | What it does |
|---|--:|---|
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Adds a stable MCP and OAuth bridge for remote web planners to inspect and control local Herdr workspaces. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Adds Claude Code MCP tools for managing agents and terminals across Herdr TUI and herdr-core, including remote hosts and session history. |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 3 | Connects ChatGPT, Claude, or any MCP client to the coding agents running in Herdr through the PeerBand relay. Ships the peerband CLI and a Herdr plugin; the relay is a hosted service. |
| [**nytafar/herdr-spawn**](https://github.com/nytafar/herdr-spawn) | 1 | Exposes an MCP tool that starts coding agents on your machines from a chat prompt, with a Claude Code Remote Control link when available. |
| [**ArnoChenFx/rovloom**](https://github.com/ArnoChenFx/rovloom) | 1 | Exposes local Herdr, herdr-core, and Luvus sessions across multiple machines through a self-hosted MCP gateway and outbound device connectors. Provides explicit device, runtime, and session targeting with Bearer-token access controls and a browser management page. |
| [**yonatangross/herdr-desktop-bridge**](https://github.com/yonatangross/herdr-desktop-bridge) | 0 | Runs a stdio MCP server that lets Claude Desktop or any MCP client read a Herdr floor and leave messages for agents. Gives the client a mailbox and a doorbell without control of the panes. |
| [**BTL00/herdr-mcp**](https://github.com/BTL00/herdr-mcp) | 0 | Exposes herdr-core (hc) terminal inspection, background execution, waiting, key presses, and ephemeral sessions as an MCP server for Claude and other AI clients. Runs as a single zero-dependency Node.js script with an optional read-only mode. |
| [**polpo666/herdr-core-mcp**](https://github.com/polpo666/herdr-core-mcp) | 0 | Exposes local and federated herdr-core terminals to ChatGPT web as a remote MCP server over Streamable HTTP with OAuth 2.1 authentication. Supports listing, reading, waiting on, messaging, and interrupting terminals while logging all writes. |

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
| [**Phoobobo/grokbot-bridge-herdr**](https://github.com/Phoobobo/grokbot-bridge-herdr) | 0 | Lets Grok Bot drive, watch, and take over agent panes through the gbb CLI. Posts webhooks when managed agents finish or block. |
| [**jeffarese/rex-hc-agents**](https://github.com/jeffarese/rex-hc-agents) | 0 | Displays herdr-core (hc) coding agents as live tabs in the Rex terminal sidebar and Activity view. Automatically attaches to new agent terminals and mirrors their working, waiting, and done states. |
| [**4staying/dsh-herdr-workbench**](https://github.com/4staying/dsh-herdr-workbench) | 0 | Embeds a Herdr workbench inside DeepSeek Harness so users can reattach to local and remote herdr-core instances, manage multi-machine spaces and split panes, and track coding-agent statuses in real time. Supports full terminal input, CJK IME, file and image pasting, and hc-backed machine management. |
| [**accoutmissing/dsh-herdr**](https://github.com/accoutmissing/dsh-herdr) | 0 | Connects DeepSeek Harness to herdr-core over hc connect JSON-RPC, exposing seven herdr tools for models to list, read, prompt, launch, wait on, and kill terminals. Adds a live Herdr terminal tab to the DeepSeek Harness right sidebar. |
| [**andrebras/herdr-tmux**](https://github.com/andrebras/herdr-tmux) | 0 | Docks a Herdr app panel listing tmux sessions and coding agents running in tmux, Terminal, or iTerm2 on macOS and Linux. Lets you switch sessions, start new tmux sessions in the current folder, or jump straight to a detected agent pane. |
| [**FiliArrochada/Herdr.NET**](https://github.com/FiliArrochada/Herdr.NET) | 0 | Provides a strongly typed async .NET client library and NuGet package for herdr-core over Unix sockets, Windows named pipes, or hc connect. Supports framed JSON-RPC 2.0 calls, flow-controlled terminal streams, typed event subscriptions, a live TerminalMirror, and ConnectionSupervisor reconnects. |
| [**trailboss-ai/trailboss-adapters**](https://github.com/trailboss-ai/trailboss-adapters) | 0 | Provides a Rust crate implementing Trailboss's Host trait for herdr-core (hc), tmux, and tuios alongside read-only transcript parsers for Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, and Pi. Lets tools list terminals, read screens, start background sessions, and send input programmatically. |
| [**Wolfloiz/plugin-janus**](https://github.com/Wolfloiz/plugin-janus) | 0 | Connects DeepSeek Harness and the Herdr app through a two-way bridge combining a DSH plugin and a Herdr sidebar and panel mod. Lets DSH agents inspect and control Herdr panes via hc and herdr-app while Herdr users monitor, steer, and spawn DSH sessions. |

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
| [**essence-s/herdr-status-plugins**](https://github.com/essence-s/herdr-status-plugins) | 1 | Bundles Herdr app status-bridge mods for Kilo Code and Freebuff terminals using OSC 7501. Reports working, done, blocked, and idle lifecycle states to the Agents panel alongside setup scripts. |
| [**jond34/herdr-freebuff**](https://github.com/jond34/herdr-freebuff) | 1 | Runs Freebuff inside a Herdr TUI pane on Linux, macOS, and Windows and reports live idle, working, and blocked states to the sidebar. Supports native notifications, agent wait commands, and conversation restore across restarts. |
| [**netresearch/herdr-bg-activity**](https://github.com/netresearch/herdr-bg-activity) | 0 | Marks idle Claude Code agents that still run monitors or background shells. Includes Herdr app mods and a layout with service links. |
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

*9 projects. Send agent alerts over webhooks or push channels and run two-way prompt or approval threads in Slack, Discord, Telegram, Zulip, and Raft.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Sends Telegram alerts when agents finish or need input and routes replies back to Herdr TUI or herdr-core agents. |
| [**yatping/herdr-push**](https://github.com/yatping/herdr-push) | 2 | Sends Telegram, Discord, Slack, ntfy, Bark or webhook alerts when a Herdr app or Herdr TUI agent is blocked, done or in error. Lets you answer from Telegram with buttons for the agent's numbered choices or by replying. |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Sends Telegram, Discord, or Slack alerts when Herdr TUI agents become idle, blocked, or done, with per-status filters. |
| [**THL-AI/herdr-link**](https://github.com/THL-AI/herdr-link) | 1 | Mirrors Herdr spaces and tabs into Discord or Telegram threads so you can read agent replies, answer questions, and approve or deny permission prompts from your phone. Includes a Herdr app bar mod to toggle desk or away push modes and a JSON-RPC adapter protocol for other chat apps. |
| [**paper3300/herdr-slackbot**](https://github.com/paper3300/herdr-slackbot) | 0 | Sends Slack DMs when Claude Code or Codex agents in the Herdr app or Herdr TUI finish, with buttons to answer permission prompts. Lets you send prompts to agents from Slack. |
| [**atreya2011/herdr-connect**](https://github.com/atreya2011/herdr-connect) | 0 | Bridges local herdr-core coding-agent terminals to Discord and Slack with two-way chat threads and channels. Streams agent replies, activity, permission cards, and question prompts to chat and delivers owner responses back to the matching session. |
| [**e06/hc-notify**](https://github.com/e06/hc-notify) | 0 | Watches herdr-core (hc) terminals in the background and posts customizable completion or failure alerts with recent output to Zulip and Raft. Supports inline or file-based templates and direct one-off notifications. |
| [**derrick5335/telegram-herdr-pi**](https://github.com/derrick5335/telegram-herdr-pi) | 0 | Connects interactive Pi coding-agent sessions in Herdr TUI, the Herdr app, and Rex to Telegram forum topics with live draft streaming and inline question prompts. Syncs bidirectional steering, file attachments, and status reactions across local terminals and Telegram. |
| [**weskor/nudge**](https://github.com/weskor/nudge) | 0 | Sends a webhook event when agents finish or get blocked and delivers the reply into the agent's pane. Rate-limits, skips the focused pane, and redacts secrets. |

### Voice control, dictation and audio alerts

*5 projects. Steer agents by voice, dictate into panes, and play spoken summaries or sound effects on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Monitors and steers Herdr agents by voice from an iPhone app or a Herdr app layout and panel. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks Spanish status announcements on CPU using Kyutai Pocket TTS and Phonon when agents finish or wait for input, with both a Herdr TUI plugin and a Herdr app status-bar mod. Supports remote audio over SSH without reading message contents aloud. |
| [**shanev/herdr-voice**](https://github.com/shanev/herdr-voice) | 1 | Lets you start, ask about, and stop Herdr agents by voice through Hermes or the Vux agent. Ships skills for the Herdr TUI and herdr-core plus a desk-alerts plugin. |
| [**danieluntiedt/herdr-mods**](https://github.com/danieluntiedt/herdr-mods) | 0 | Plays Age of Empires II Barracks and Siege Workshop sound effects when Herdr agents block or finish. Includes a panel to preview each sound and apply the audio paths to settings.json. |
| [**2Steaks/herdr-narrator**](https://github.com/2Steaks/herdr-narrator) | 0 | Speaks one-sentence audio summaries aloud via Kokoro or Qwen3-TTS when coding agents in Herdr TUI or Herdr app panes finish, block, or gain focus. Includes a Herdr app overlay mod for replaying lines, muting, and controlling the daemon. |

### Remote access and SSH helpers

*4 projects. Share Herdr sessions across machines over SSH, Tailscale, and QUIC and forward remote links locally.*

| Project | Stars | What it does |
|---|--:|---|
| [**jeffarese/herdr-remote-open**](https://github.com/jeffarese/herdr-remote-open) | 1 | Forwards localhost ports and sign-in callbacks over SSH so links, dev servers, and OAuth logins triggered on remote Herdr machines open on your local Mac. Displays remote images, Markdown files, and terminal-printed screenshots in a floating Herdr app viewer. |
| [**Syndim/herdr-devtunnel**](https://github.com/Syndim/herdr-devtunnel) | 1 | Connects remote herdr-core instances over owner-only private Microsoft Dev Tunnels without SSH. Bridges a server hc session to loopback and registers it as a Herdr machine on the client. |
| [**TolemyW/bash-screen**](https://github.com/TolemyW/bash-screen) | 0 | Lets an agent operate GUI apps on a remote Linux host over SSH, with a live preview pane in Herdr. Reads the accessibility tree and falls back to screenshots. |
| [**ovestokke/herdr-app-ssh-links**](https://github.com/ovestokke/herdr-app-ssh-links) | 0 | Opens remote localhost HTTP and HTTPS links in your local browser when Cmd-clicked on macOS or Ctrl-clicked on Linux in a remote Herdr app terminal, preserving path, query, and fragment over an SSH tunnel. Bundles a native Go tunnel helper and exposes active tunnels in the command palette. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=4) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
