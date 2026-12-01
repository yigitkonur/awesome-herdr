# Awesome Herdr: Agent status, MCP and notifications

The full list for domain 4 of [Awesome Herdr](../README.md#4-agent-status-mcp-and-notifications), ordered by GitHub stars.

- [MCP and ACP bridges for AI clients (8)](#mcp-and-acp-bridges-for-ai-clients)
- [Bridges to other terminals and agent platforms (11)](#bridges-to-other-terminals-and-agent-platforms)
- [Agent status reporters and telemetry exporters (23)](#agent-status-reporters-and-telemetry-exporters)
- [Chat bots and messaging bridges for Slack, Discord and Telegram (7)](#chat-bots-and-messaging-bridges-for-slack-discord-and-telegram)
- [Desktop, phone and webhook notifications (4)](#desktop-phone-and-webhook-notifications)
- [Voice control, dictation and audio alerts (6)](#voice-control-dictation-and-audio-alerts)
- [Remote access and SSH helpers (5)](#remote-access-and-ssh-helpers)

---

## 4. Agent status, MCP and notifications

*64 projects. Status reporters, MCP servers, chat bridges and alerts that connect agents to herdr-core.*

### MCP and ACP bridges for AI clients

*8 projects. Expose Herdr panes, workspaces, and agent sessions to ChatGPT, Claude Desktop, and other MCP or ACP clients.*

| Project | Stars | What it does |
|---|--:|---|
| [**rmngl/herdr-mesh**](https://github.com/rmngl/herdr-mesh) | 15 | Exposes Herdr pane management, agent messaging, and contextual handoffs through an MCP server. |
| [**whshang/herdr-mcp**](https://github.com/whshang/herdr-mcp) | 11 | Adds a stable MCP and OAuth bridge for remote web planners to inspect and control local Herdr workspaces. |
| [**ryanthedev/herderp**](https://github.com/ryanthedev/herderp) | 7 | Adds Claude Code MCP tools for managing agents and terminals across Herdr TUI and herdr-core, including remote hosts and session history. |
| [**HowAreAllWell/gpt-agent-bridge**](https://github.com/HowAreAllWell/gpt-agent-bridge) | 6 | Connects ChatGPT Web to local agents in Herdr TUI to dispatch tasks and review returned results. |
| [**kshvidler/peerband-cli**](https://github.com/kshvidler/peerband-cli) | 3 | Connects ChatGPT, Claude, or any MCP client to the coding agents running in Herdr through the PeerBand relay. Ships the peerband CLI and a Herdr plugin; the relay is a hosted service. |
| [**frankjoshua/herdr-acp**](https://github.com/frankjoshua/herdr-acp) | 3 | Exposes a Herdr pane as an Agent Client Protocol (ACP) agent, so any ACP client can prompt Claude Code, Codex, Pi, or a plain shell running in that pane. Streams the pane back to the client as one shared session, including text typed directly at the pane, and reads agent transcripts on Linux without hooks. |
| [**nytafar/herdr-spawn**](https://github.com/nytafar/herdr-spawn) | 1 | Exposes an MCP tool that starts coding agents on your machines from a chat prompt, with a Claude Code Remote Control link when available. |
| [**yonatangross/herdr-desktop-bridge**](https://github.com/yonatangross/herdr-desktop-bridge) | 0 | Runs a stdio MCP server that lets Claude Desktop or any MCP client read a Herdr floor and leave messages for agents. Gives the client a mailbox and a doorbell without control of the panes. |

### Bridges to other terminals and agent platforms

*11 projects. Connect Herdr workspaces and agents with tmux, Rex, Tern, and external agent platforms.*

| Project | Stars | What it does |
|---|--:|---|
| [**27medkamal/tmux-agent-wizard**](https://github.com/27medkamal/tmux-agent-wizard) | 24 | Brings Herdr agent detection and compatible CLI-driven plugins to tmux. |
| [**decocms/chat**](https://github.com/decocms/chat) | 7 | Connects Herdr TUI workspaces to deco.chat collaborative agent rooms through a CLI runner and plugin. Opens a Claude Code or Codex workspace per enabled room and jumps to matching workspaces from room links. |
| [**DarkoKuzmanovic/tern-herd**](https://github.com/DarkoKuzmanovic/tern-herd) | 2 | Adds a Luau plugin for the Tern terminal to watch and steer herdr-core terminals and coding agents in a parent-child tree. Includes status filters, an activity inbox, read-only watch viewers, and confirmed send or interrupt actions. |
| [**yjsoon/herdrex-bridge**](https://github.com/yjsoon/herdrex-bridge) | 2 | Exposes live herdr-core (hc) terminals as windows inside a Rex session so Herdr agents can be watched and controlled from any Rex client. Includes observe-only mode, single-pass sync, and a systemd user service. |
| [**M1racleShih/herdr-agent-bridge**](https://github.com/M1racleShih/herdr-agent-bridge) | 1 | Bridges personal agents such as Hermes Agent and Grok Bot to Pi and Codex CLI sessions running inside `herdr-core` terminals. Dispatches follow-up rounds in the same session, verifies worktree diffs and test exit codes, and lets users take over the live TUI at any time. |
| [**zhaoyuheng200/tmux-agent-herd**](https://github.com/zhaoyuheng200/tmux-agent-herd) | 1 | Provides tmux plugin: detect coding-agent status (working/blocked/idle) per pane, notify on blocked, jump between agents. Detection ported from herdr. |
| [**yycholla/herdr-rex-bridge**](https://github.com/yycholla/herdr-rex-bridge) | 0 | Adds a Rex section to the Herdr app sidebar and a bridge that opens Rex sessions, windows and terminals as Herdr spaces, tabs and panes. Shows connection state per server and creates spaces from the sidebar. |
| [**Phoobobo/grokbot-bridge-herdr**](https://github.com/Phoobobo/grokbot-bridge-herdr) | 0 | Lets Grok Bot drive, watch, and take over agent panes through the gbb CLI. Posts webhooks when managed agents finish or block. |
| [**musingfox/herdr-osc7501**](https://github.com/musingfox/herdr-osc7501) | 0 | Reports the status of every Herdr TUI pane agent to the outer Rex terminal as OSC 7501 sequences. Works in every session including the default one. |
| [**jeffarese/rex-hc-agents**](https://github.com/jeffarese/rex-hc-agents) | 0 | Displays herdr-core (hc) coding agents as live tabs in the Rex terminal sidebar and Activity view. Automatically attaches to new agent terminals and mirrors their working, waiting, and done states. |
| [**ardubev16/tmux-herdr**](https://github.com/ardubev16/tmux-herdr) | 0 | Adds a Tmux plugin that uses Herdr to manage, aggregate and orchestrate AI Agents. |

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
| [**jakobbeyer/herdr-kharka**](https://github.com/jakobbeyer/herdr-kharka) | 2 | Writes what a machine's Herdr runs into kharka on every change by following Herdr's event stream. Lets any tool read agents from all machines through a local replica. |
| [**spi-ca/pi-herdr-presence**](https://github.com/spi-ca/pi-herdr-presence) | 1 | Extends Pi agent presence indicators and runtime status inside Herdr workspaces. |
| [**essence-s/herdr-status-plugins**](https://github.com/essence-s/herdr-status-plugins) | 1 | Bundles Herdr app status-bridge mods for Kilo Code and Freebuff terminals using OSC 7501. Reports working, done, blocked, and idle lifecycle states to the Agents panel alongside setup scripts. |
| [**jond34/herdr-freebuff**](https://github.com/jond34/herdr-freebuff) | 1 | Runs Freebuff inside a Herdr TUI pane on Linux, macOS, and Windows and reports live idle, working, and blocked states to the sidebar. Supports native notifications, agent wait commands, and conversation restore across restarts. |
| [**Dolliwyx/herdr-rpc**](https://github.com/Dolliwyx/herdr-rpc) | 1 | Publishes the focused Herdr workspace and agent counts to Discord Rich Presence from a Windows WSL2 setup. |
| [**brooswit-factory/drovr**](https://github.com/brooswit-factory/drovr) | 0 | Wraps a TypeScript Herdr TUI SDK to detect blocked agents and correct reported agent states. |
| [**netresearch/herdr-bg-activity**](https://github.com/netresearch/herdr-bg-activity) | 0 | Marks idle Claude Code agents that still run monitors or background shells. Includes Herdr app mods and a layout with service links. |
| [**shu-go/hcstatus**](https://github.com/shu-go/hcstatus) | 0 | Emits OSC 7501 working, blocked, idle, done, and error status sequences from the command line or a reusable Go package, including wrapping arbitrary commands with `hcstatus run`. Updates terminal window titles and optionally renames Herdr app tabs when running inside herdr-core. |
| [**Torbraw/opencode-herdr-app-bridge**](https://github.com/Torbraw/opencode-herdr-app-bridge) | 0 | Publishes OpenCode tab, session title, activity, and model details to the Herdr app so the sidebar shows them. Clicking a session focuses its OpenCode tab. |
| [**jspoynor/herdr-hermes-status**](https://github.com/jspoynor/herdr-hermes-status) | 0 | Makes classic Hermes Agent terminal sessions appear in the Herdr app as agents with Working, Idle, or Blocked status through OSC 7501, including over SSH. |
| [**thesimonharms/herdr-cmd-agent-plugin**](https://git.simonharms.com/thesimonharms/herdr-cmd-agent-plugin) | — | Adds CommandCode agent detection to Herdr TUI, including idle, working, and blocked state in the sidebar. |
| [**ngyingkai/traecli-herdr**](https://github.com/ngyingkai/traecli-herdr) | 0 | Wraps TRAE CLI so Herdr panes report a real agent identity and live status through the pane report-agent API, and records a resume command per pane. |
| [**njs14/herdr-kiro-pulse**](https://github.com/njs14/herdr-kiro-pulse) | 0 | Reports Kiro CLI V3 sessions to the Herdr app and TUI as working, blocked, or done through OSC 7501 instead of showing idle. Distinguishes permission prompts and question panels. |
| [**sjennings/polytoken-herdr-core**](https://github.com/sjennings/polytoken-herdr-core) | 0 | Reports Polytoken session status to herdr-core through hooks and adds Polytoken to the Herdr app agent menu. Includes a pane mod to start or resume sessions and check the install. |
| [**oniricosistemas/herd-osc-reporter**](https://github.com/oniricosistemas/herd-osc-reporter) | 0 | Polls herdr-core panes on Linux, matches configurable screen regexes for unsupported coding agents, and injects OSC 7501 status sequences into their PTY so they appear in the Herdr app Agents panel. Also correlates pane activity with agent logs and databases to display conversation titles. |
| [**simensollie/aw-watcher-herdr**](https://github.com/simensollie/aw-watcher-herdr) | 0 | Records focused Herdr workspaces and concurrent agent activity in ActivityWatch on macOS, for both the Herdr app and Herdr TUI. |

### Chat bots and messaging bridges for Slack, Discord and Telegram

*7 projects. Send agent alerts and run two-way prompt or approval threads in Slack, Discord, Telegram, Zulip, and Raft.*

| Project | Stars | What it does |
|---|--:|---|
| [**nhype/telegram-harness**](https://github.com/nhype/telegram-harness) | 4 | Runs Claude Code tasks from Telegram using Hermes Agent to manage Herdr TUI panes and status events. |
| [**naturalmoods/herdr-telegram-notify**](https://github.com/naturalmoods/herdr-telegram-notify) | 3 | Sends Telegram alerts when agents finish or need input and routes replies back to Herdr TUI or herdr-core agents. |
| [**barnuri/herdr-notifications**](https://github.com/barnuri/herdr-notifications) | 1 | Sends Telegram, Discord, or Slack alerts when Herdr TUI agents become idle, blocked, or done, with per-status filters. |
| [**paper3300/herdr-slackbot**](https://github.com/paper3300/herdr-slackbot) | 0 | Sends Slack DMs when Claude Code or Codex agents in the Herdr app or Herdr TUI finish, with buttons to answer permission prompts. Lets you send prompts to agents from Slack. |
| [**atreya2011/herdr-connect**](https://github.com/atreya2011/herdr-connect) | 0 | Bridges local herdr-core coding-agent terminals to Discord and Slack with two-way chat threads and channels. Streams agent replies, activity, permission cards, and question prompts to chat and delivers owner responses back to the matching session. |
| [**e06/hc-notify**](https://github.com/e06/hc-notify) | 0 | Watches herdr-core (hc) terminals in the background and posts customizable completion or failure alerts with recent output to Zulip and Raft. Supports inline or file-based templates and direct one-off notifications. |
| [**yatping/herdr-push**](https://github.com/yatping/herdr-push) | 0 | Sends Telegram, Discord, Slack, ntfy, Bark or webhook alerts when a Herdr app or Herdr TUI agent is blocked, done or in error. Lets you answer from Telegram with buttons for the agent's numbered choices or by replying. |

### Desktop, phone and webhook notifications

*4 projects. Deliver agent completion and blocked alerts to desktop trays, iPhone push, browsers, and webhooks.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**jaltez/agent-notify**](https://github.com/jaltez/agent-notify) | 0 | Monitors local and WSL Herdr sessions in a tray and sends popups, sounds, commands, or webhooks for agent events. |
| [**keinstn/drover-notify**](https://github.com/keinstn/drover-notify) | 0 | Sends a push alert to the Drover iOS app when a Herdr agent becomes blocked. It uses built-in Node.js features only and stores encrypted pairing information locally. |
| [**weskor/nudge**](https://github.com/weskor/nudge) | 0 | Sends a webhook event when agents finish or get blocked and delivers the reply into the agent's pane. Rate-limits, skips the focused pane, and redacts secrets. |
| [**znohat/ttyd**](https://github.com/znohat/ttyd) | 0 | Builds a ttyd fork with an --ably-notify option that shows Herdr agent done, idle and blocked events as browser notifications. Pairs with the herdr-ttyd-ably plugin that publishes the events to an Ably channel. |

### Voice control, dictation and audio alerts

*6 projects. Steer agents by voice, dictate into panes, and play spoken summaries or sound effects on status changes.*

> Herdr has an official [desktop app](https://herdr.dev/download/) for macOS, Windows, and Linux and an official [iPhone, iPad, and Android app](https://herdr.dev/mobile/); these community projects are alternatives or additions.

| Project | Stars | What it does |
|---|--:|---|
| [**T0mSIlver/localvoxtral**](https://github.com/T0mSIlver/localvoxtral) | 66 | Fully local, real-time dictation for Apple Silicon Macs. It streams speech into the coding-agent session under the cursor, including Claude Code inside a Herdr pane, and uses that session as context for optional text polishing. |
| [**kccarlos/herdr-sheepdog**](https://github.com/kccarlos/herdr-sheepdog) | 26 | Monitors and steers Herdr agents by voice from an iPhone app or a Herdr app layout and panel. |
| [**LCubero/tehablo**](https://github.com/LCubero/tehablo) | 11 | Speaks Spanish status announcements on CPU using Kyutai Pocket TTS and Phonon when agents finish or wait for input, with both a Herdr TUI plugin and a Herdr app status-bar mod. Supports remote audio over SSH without reading message contents aloud. |
| [**kvm404/Auren · src/auren/hands/herdr.py**](https://github.com/kvm404/Auren/blob/main/src/auren/hands/herdr.py) | 7 | Starts Herdr coding agents through the Auren voice assistant on Omarchy. |
| [**shanev/herdr-voice**](https://github.com/shanev/herdr-voice) | 1 | Lets you start, ask about, and stop Herdr agents by voice through Hermes or the Vux agent. Ships skills for the Herdr TUI and herdr-core plus a desk-alerts plugin. |
| [**danieluntiedt/herdr-mods**](https://github.com/danieluntiedt/herdr-mods) | 0 | Plays Age of Empires II Barracks and Siege Workshop sound effects when Herdr agents block or finish. Includes a panel to preview each sound and apply the audio paths to settings.json. |

### Remote access and SSH helpers

*5 projects. Share Herdr sessions across machines over SSH, Tailscale, and QUIC and forward remote links locally.*

| Project | Stars | What it does |
|---|--:|---|
| [**Mic92/herdr-eternal**](https://github.com/Mic92/herdr-eternal) | 13 | A roaming-friendly transport for `herdr --remote` using QUIC with a WebSocket fallback, exact byte-stream resumption, and OIDC authentication. |
| [**hackerchai/herdr-relay**](https://github.com/hackerchai/herdr-relay) | 6 | Shares Herdr TUI sessions with another computer using encrypted pairing over a LAN, tailnet, or relay. |
| [**skyisthelimit4me/herdr-remote-setup**](https://github.com/skyisthelimit4me/herdr-remote-setup) | 2 | Shares a Linux or macOS Herdr workspace with a Windows or macOS client over Tailscale and OpenSSH using a six-digit PIN pairing flow. Supports optional one-time guest join codes, an add-only tailnet ACL helper, and a client connection watchdog. |
| [**TolemyW/bash-screen**](https://github.com/TolemyW/bash-screen) | 0 | Lets an agent operate GUI apps on a remote Linux host over SSH, with a live preview pane in Herdr. Reads the accessibility tree and falls back to screenshots. |
| [**ovestokke/herdr-app-ssh-links**](https://github.com/ovestokke/herdr-app-ssh-links) | 0 | Opens remote localhost HTTP and HTTPS links in your local browser when Cmd-clicked on macOS or Ctrl-clicked on Linux in a remote Herdr app terminal, preserving path, query, and fragment over an SSH tunnel. Bundles a native Go tunnel helper and exposes active tunnels in the command palette. |

---

Looking for Herdr v1 (TUI) plugins? They are kept separately in [catalog/v1/](v1/) and listed at the bottom of the [README](../README.md#herdr-v1-tui-plugins).
