# Awesome Herdr: Run and orchestrate agents

The full list for domain 1 of [Awesome Herdr](../README.md#1-run-and-orchestrate-agents), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1).

- [Official Herdr projects and skill (3)](#official-herdr-projects-and-skill)
- [Skills that teach agents to operate Herdr (9)](#skills-that-teach-agents-to-operate-herdr)
- [Orchestration skills for lead agents (16)](#orchestration-skills-for-lead-agents)
- [Lead-agent coordinators with worker tabs (8)](#lead-agent-coordinators-with-worker-tabs)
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

---

## 1. Run and orchestrate agents

*116 projects. Supervisors, delegation tools, coding loops, queues, and reusable workflow packs for running one or many agents.*

### Official Herdr projects and skill

*3 projects. Official Herdr tools run persistent desktop workspaces, manage headless hc terminals, and supply starter layouts and mods.*

| Project | Stars | What it does |
|---|--:|---|
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,746 | Runs the Rust desktop app with per-machine spaces, a sidebar for agent states and worker peeks, and herdr-core persistence across window closes. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,019 | Manages headless persistent terminals via the Rust hc CLI (run --bg, --keep, ls, attach, read, server) that survive disconnects and hc update. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 35 | Provides seven layouts (Board, Call, Chat, Code, Mission, Pasture, Threads), a Ctrl+B tmux-prefix mod, and keys.json for ~/.config/herdr-app. |

### Skills that teach agents to operate Herdr

*9 projects. Installable skills and rule sets teaching coding agents to control Herdr sessions, peers, layouts, and mods.*

| Project | Stars | What it does |
|---|--:|---|
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches agents to run background jobs via hc run --bg and hc wait, message peers with hc send/read/keys, and use hc exec/file across machines. |
| [**bext1998/herdr-core-skills**](https://github.com/bext1998/herdr-core-skills) | 9 | Ships SKILL.md and rules/herdr-core.md teaching hc schema/error codes, herdr-app layout/mod/shot ops, and macOS/Linux/Windows/WSL quirks. |
| [**yangyang0507/herdr-skill**](https://github.com/yangyang0507/herdr-skill) | 3 | Replaces polling with hc send and herdr pane run delivery, adding herdr-runtime detection and Bash helper herdr-msg with reply-to/task headers. |
| [**promovaweb/herdrfy**](https://github.com/promovaweb/herdrfy) | 3 | Guides agents to detect TUI/Desktop positions, reuse tabs while panes fit, and run full commands without aliases, with Portuguese guides/tests. |
| [**ksachdeva/agent-skills**](https://github.com/ksachdeva/agent-skills) | 1 | Searches GitHub for Herdr mods, downloads RECIPE.md without cloning, evaluates candidates via herdr-mod-search, and matches/saves in Python. |
| [**cheahhl814/herdr-lab**](https://github.com/cheahhl814/herdr-lab) | 0 | Teaches coding agents safe Herdr delegation, including verified completion and provider preflight. |
| [**BIGPPWONG/herdr-app-skills**](https://github.com/BIGPPWONG/herdr-app-skills) | 0 | Provides a community Agent Skill that directs coding agents to use installed herdr-app and herdr-core (hc) manuals for layouts, settings, and agent coordination while avoiding Herdr TUI commands. Prompts for confirmation before modifying config or dispatching work outside a herdr-core terminal. |
| [**Kkoder-Cyclone/Herdr-skill-setup**](https://github.com/Kkoder-Cyclone/Herdr-skill-setup) | 0 | Guides AI coding agents through installing and configuring Herdr TUI, herdr-core, and the Herdr app alongside CLI agents, layouts, mods, and verification checks. Includes an install-root manifest spec, Star Wars Squad role presets, and architecture docs in Russian and English. |
| [**miyabi-satoh/yorozuya**](https://github.com/miyabi-satoh/yorozuya) | 0 | Collects reusable Claude Code skills for restarting sessions across Herdr and herdr-core (hc) with conversation handoffs, estimating Claude and Codex weekly quota pace, and running heavy commands in separate tabs. Includes cross-session machine locks and focus-takeover guards; docs are in Japanese. |

### Orchestration skills for lead agents

*16 projects. Agent skills and runbooks that let a lead session spawn, steer, and verify worker agents via Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Spawns, monitors, and closes split workers from a root Herdr app or TUI pane via hc-agent and herdr-agent with .claude-plugin skills. |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 23 | Dispatches 3-8 worker swarms across 8 CLIs via Python stdlib with --worktree isolation, decision logs, merge arbitration, and hidden evals. |
| [**robertodf99/fde-toolkit**](https://github.com/robertodf99/fde-toolkit) | 14 | Coordinates planner, implementer, and reviewer roles via herdr-core and agent-workflow, bundling Hook Me Up for macOS notification replies. |
| [**digitaltracer/agent-skills**](https://github.com/digitaltracer/agent-skills) | 6 | Leads a 2-4 Herdr tab council without writing code, adding --worktree runs, code-checked --autofix reviews, plus commit, PR, and CI skills. |
| [**xphiwork-dot/herdr-skills**](https://github.com/xphiwork-dot/herdr-skills) | 4 | Pairs orchestrator and worker skills for herdr-core and Herdr TUI with scoped worktrees, handoff specs, inbox watchers, and diff/PR checks. |
| [**conscientiousness/herdr-rex-pstack-orchestrator**](https://github.com/conscientiousness/herdr-rex-pstack-orchestrator) | 2 | Runs pstack review loops in Herdr, Rex, or herdr-core, verifying diffs via independent reviewers and routing accepted findings to fix workers. |
| [**Hariketsu/herdr-orch**](https://github.com/Hariketsu/herdr-orch) | 1 | Teaches coordinator agents to orchestrate external Codex and Antigravity CLI workers through herdr-core (hc) with bounded delegation, worktree isolation, and independent verification. Includes modular model-profile reference cards. |
| [**Slone123c/herdr-improve-skill**](https://github.com/Slone123c/herdr-improve-skill) | 1 | Provides the improve-hc Agent Skill for running multi-agent codebase audits, self-contained plans, parallel Git worktree execution, and code review through persistent herdr-core (hc) terminals. Adapts shadcn/improve so an advisor agent dispatches executors and verification subagents while supporting human takeover via hc attach. |
| [**abhishek944/astack · skills/pi-herdr-skills**](https://github.com/abhishek944/astack/tree/main/skills/pi-herdr-skills) | 0 | Installs reusable Pi skills for planning, implementation, and Herdr-hosted agent workflows. |
| [**ceragon/matt-loop**](https://github.com/ceragon/matt-loop) | 0 | Provides a dispatch-loop skill and Python relay that send approved prompts to named herdr-core and Herdr app sessions ticket by ticket. Waits for turns to settle, strips command echoes, and returns verbatim agent replies. |
| [**drillan/herdr-hub**](https://github.com/drillan/herdr-hub) | 0 | Distributes hub-and-spoke runbook skills and a bundled Python CLI for coordinating mixed Claude Code, Codex, and Devin worker lanes across herdr-core and Herdr TUI. Also includes companion skills to record and restore agent sessions across restarts. |
| [**infiquetra/infiquetra-agent-plugins**](https://github.com/infiquetra/infiquetra-agent-plugins) | 0 | Provides portable agent workflow plugins, role prompts, and a session launcher built on herdr-core (hc) and the Herdr app. Supports Claude Code, Codex, OpenCode, and Hermes across planning, investigation, code review, and headless sandboxed review workflows. |
| [**komputa-io/komputa-practice**](https://github.com/komputa-io/komputa-practice) | 0 | Provides an agent engineering practice with rules, PreToolUse guards, and a Herdr worker skill for running visible owner, implementer, fixer, and reviewer roles via herdr-core (hc). Built for Antigravity, Pi, and Claude Code with stall-watching and report contracts. |
| [**GaetanoPiazzolla/duo-agent**](https://github.com/GaetanoPiazzolla/duo-agent) | 0 | Installs /duo-plan and /duo-ask skills for Claude Code and Antigravity that launch competing planner sessions in Herdr tabs over hc. Both agents draft independently, critique each other point by point across two rounds, and merge one plan with remaining disagreements highlighted. |
| [**Postmodum37/laima**](https://github.com/Postmodum37/laima) | 0 | Provides a Markdown role, workflow, and skill framework with a dedicated herdr-core and Herdr app adapter that turns a Claude Code, Codex CLI, or Antigravity session into a coordinator. Briefs worker tabs, tracks deliveries through review, and surfaces only decisions. |
| [**vmpartner/agent-router**](https://github.com/vmpartner/agent-router) | 0 | Equips Claude Code, Codex, and Antigravity agents with a model-tiered orchestration skill that splits long tasks across parallel subagents with subscription budgets and bubblewrap sandboxes. Launches and inspects visible worker sessions in herdr-core (hc) and the Herdr app. |

### Lead-agent coordinators with worker tabs

*8 projects. Coordinators where a lead session dispatches parallel workers into Herdr tabs, Git worktrees, or guarded lanes.*

| Project | Stars | What it does |
|---|--:|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,242 | Spawns Claude Code, Pi, Codex, and OpenCode agents into Herdr/tmux tabs and treehouse/Orca worktrees via shell skills and ship/scout contracts. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Drives oh-my-openagent lanes in Herdr tabs or headless hc sessions on Bun TypeScript with Slack/Discord/Telegram UI and 5-min verification. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Manages up to 3 Claude Code delegates in Git worktrees and Herdr tabs via /coordinator, fleet_watch.py (Python), gh CLI, and Markdown notes. |
| [**vib-z/stampede**](https://github.com/vib-z/stampede) | 14 | Hands one plain-language task to a Claude Code or Codex lead that plans it, opens Codex, Cursor, or Claude Code workers in Herdr panes or herdr-core (hc) terminals when parallel work helps, and has a reviewer check the result. Asks before a merge, a push to main, a deploy, or spending, and takes the start and the answers from a Herdr chat, Grok Bot, or Moshi. |
| [**selimdizer/lonca**](https://github.com/selimdizer/lonca) | 6 | Routes Claude Code, Codex, OpenCode, Copilot, and omp into Git worktrees and Herdr tabs with shims, git hooks, and cross-model/human PR gates. |
| [**Kvmyk/herdr-foreman**](https://github.com/Kvmyk/herdr-foreman) | 6 | Splits one plain-language task across your installed coding agents, with a lead agent that picks the agent and model for each part and runs each worker in its own Herdr pane and git worktree. Workers only propose changes until you approve a numbered list. |
| [**alexjpower74-create/rig**](https://github.com/alexjpower74-create/rig) | 0 | Orchestrates parallel Claude Code slices from a PLAN.md file-ownership contract in separate Herdr tabs or herdr-core (hc) tabs and isolated Git worktrees. Enforces slice boundaries with pre-commit guards and gates completion on fresh-eyes diff reviews and clean-worktree QA checks. |
| [**Tonours/fleet**](https://github.com/Tonours/fleet) | 0 | Runs proactive Claude Code, Codex, and Pi task threads in isolated Git worktrees through a macOS launchd daemon over herdr-core (hc) or Herdr TUI. Coordinates parallel worker PRs through a chief-of-staff session with PR-aware sleep and wake, optional Linear and Slack intake, and a Herdr app mod. |

### Fleet control planes and CLI harnesses

*10 projects. Control planes and CLI harnesses for launching, routing, and supervising multi-agent fleets.*

| Project | Stars | What it does |
|---|--:|---|
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 23 | Tracks live Herdr, terminal, T3 Code, and Hermes sessions in a Python/QML Omarchy bar with one-click Hyprland focus and API-key redaction. |
| [**mupt-ai/context-drop**](https://github.com/mupt-ai/context-drop) | 20 | Discovers herdr, tmux, Rex, and desktop sessions in a Go CLI/TUI to route prompts and files and start or stop agents across an org mesh. |
| [**ShenghaiWang/helm**](https://github.com/ShenghaiWang/helm) | 2 | Enforces human-confirmed gates before launching multi-role agents in isolated git worktrees via Python CLI with Herdr panes and a cost ledger. |
| [**fabriciof807/Tchelvis-Supervisor**](https://github.com/fabriciof807/Tchelvis-Supervisor) | 1 | Supervises parallel hc sessions via a Rust FSM daemon, SQLite WAL, Ratatui TUI queue, shell pruning, and deterministic or local-LLM triage. |
| [**jeffarese/herdr-pool**](https://github.com/jeffarese/herdr-pool) | 1 | Launches agents and sharded tests across local and SSH hc hosts by CPU/RAM load via a daemonless Rust CLI with worktree sync and pull --apply. |
| [**cineraria01/herdr-tools-public**](https://github.com/cineraria01/herdr-tools-public) | 0 | Provides a Go operational toolkit for running parallel Claude Code agent lanes across multiple macOS machines with herdr-core (hc). Includes worktree lane lifecycles, queue filling, pane balancing, safety hooks, and cross-machine binary and config sync. |
| [**shakefu/herdr-swarm**](https://github.com/shakefu/herdr-swarm) | 0 | Runs Claude Code, Codex, Antigravity CLI, OpenCode, MiMo Code, OpenClaw, Hermes Agent, and Kimi Code CLI under ACP adapters in herdr-core terminals with MCP interlink tools and an A2A gateway. Includes shepherd supervision modes and Herdr app mods for agent transcripts, spawning, and swarm boards. |
| [**Yttehs-HDX/agentctl**](https://github.com/Yttehs-HDX/agentctl) | 0 | Provides a Python CLI and bundled leader skill over herdr-core for managing a workspace-scoped pool of named worker agents in SQLite. Tracks leader bindings, launches shared or worktree workers, forwards prompts and keys, waits on worker groups, and recovers lost sessions. |
| [**bangedorrunt/flywheel**](https://github.com/bangedorrunt/flywheel) | 0 | Orchestrates multi-agent coding swarms and durable loops for OpenCode, Pi, and Grok on top of herdr-core (hc) or Rex pane backends with Beads task tracking. Runs built-in or composed YAML workflows across open, loop, and wave-swarm topologies with guarded verification gates. |
| [**trailboss-ai/trailboss**](https://github.com/trailboss-ai/trailboss) | 0 | Supervises coding-agent fleets across Claude Code, Codex, OpenCode, Pi, Gemini CLI, and Copilot CLI on Linux with live status, worktree tasks, teams, checkpoints, and session search. Integrates with Herdr via herdr-core (hc) and tracks token costs, subscription quotas, and PR delivery metrics. |

### Role-based agent teams and crew profiles

*13 projects. Multi-agent workflows and role-profile kits split tasks across planners, managers, workers, and reviewers.*

| Project | Stars | What it does |
|---|--:|---|
| [**zanuartri/herdr-rig**](https://github.com/zanuartri/herdr-rig) | 11 | Dispatches tickets to rig/T-n worktrees across repos, merging passing reviews via self-reports, idle watchers, and an optional desktop board. |
| [**sodam-ai/SoDam-Herdr-Orchestration-Kit**](https://github.com/sodam-ai/SoDam-Herdr-Orchestration-Kit) | 5 | Generates role tables, role cards, and Windows Herdr tab plans via PowerShell sync with auto-backups, cross-PC bundles, and an optional panel. |
| [**rarce/herdr-crew**](https://github.com/rarce/herdr-crew) | 4 | Spawns schema-checked Herdr TUI tabs per role, scales via add/close, and tracks blockers on a .herdr/status.json board with optional worktrees. |
| [**GenaroSalomone/foreman**](https://github.com/GenaroSalomone/foreman) | 3 | Dispatches ~/brain briefs via hw from a read-only brainer to worktree executors with non-polling callbacks, secret guards, and a cockpit mod. |
| [**Taimoorkhan1122/herdr-crew**](https://github.com/Taimoorkhan1122/herdr-crew) | 3 | Coordinates role-based coding agent teams in Herdr app tabs using a Lead agent, a Manager agent, isolated Git worktrees, and a shared tsk board. Supports Claude Code, OpenCode, and Command Code with declarative agent profiles and review-gated workflows. |
| [**WeightForge/herdr-agent-org**](https://github.com/WeightForge/herdr-agent-org) | 2 | Runs a Python-CLI PM, reviewer, and worker loop in per-worker git worktrees, waking the PM on escalations and resuming teams via .ai/ state. |
| [**contursofran/contr-core**](https://github.com/contursofran/contr-core) | 0 | Runs planner, builder, and reviewer coding-agent teams on herdr-core with a Rust session feed helper, profile-driven orchestration CLI, and Claude Code plugin. Also embeds a web view for monitoring sessions from a phone. |
| [**followcat/backlot**](https://github.com/followcat/backlot) | 0 | Runs a multi-agent film-studio orchestrator over herdr-core (hc) and a forked hc-tui terminal client where producer, writer, director, and actor roles collaborate in separate worktrees. Tracks deliveries, checks, and reviews in a ledger while surfacing permission prompts in a Call Sheet. |
| [**RichardstGG/rw-ai-workflow**](https://github.com/RichardstGG/rw-ai-workflow) | 0 | Orchestrates a three-agent GitHub issue workflow in herdr-core terminals through a Claude Code plugin, keeping all state and logs outside the project repository. Claude plans, verifies, and opens draft pull requests while Antigravity or Codex implements in per-issue worktrees and Antigravity reviews each pull request. |
| [**blake-ai-slop/crewline**](https://github.com/blake-ai-slop/crewline) | 0 | Runs a planner, parallel Git-worktree workers, and a reviewer agent for Claude Code and Codex inside herdr-app and herdr-core (hc). Keeps shared project context in Git and targets Windows with experimental Linux and macOS support. |
| [**gdtknight/herdr-agy-workflow**](https://github.com/gdtknight/herdr-agy-workflow) | 0 | Orchestrates a seven-tab Shift-Left engineering team over herdr-core (hc), the Herdr app, or Herdr TUI using Antigravity CLI (agy) across research, design, verification, coding, and parallel review roles. Streams live worker output, gates phases on automated review verdicts and human approval, and retries failed steps automatically. |
| [**k-dang/fleet**](https://github.com/k-dang/fleet) | 0 | Coordinates a hierarchy of Claude Code orchestrators and project leads over herdr-core (hc) templates to dispatch implement and investigate worker agents in git worktrees. Tracks task briefs, reviews pull requests or investigation reports, and ships a digest view. |
| [**smkamranqadri/herdr-brigade**](https://github.com/smkamranqadri/herdr-brigade) | 0 | Coordinates multi-project coding work in Herdr using a Coordinator agent, per-project Captain agents, and per-task worker agents on Claude Code, Codex, or Pi in isolated Git worktrees. Includes a live Brigade panel mod for the Herdr app and opens pull requests through gh. |

### Subagent spawning, routing and task delegation

*6 projects. Route tasks, spawn or mirror subagent panes, and return worker results to a parent coding session.*

| Project | Stars | What it does |
|---|--:|---|
| [**sorrellabs/brgr**](https://github.com/sorrellabs/brgr) | 5 | Spawns eight worker CLIs from Codex or Claude Code in Herdr split-pane git worktrees, auto-answering prompts and sealing accept/reject reports. |
| [**arvkonstantin/herdr-codex-subagents**](https://github.com/arvkonstantin/herdr-codex-subagents) | 4 | Opens a temporary read-only Herdr pane for each parallel Codex subagent via hook scripts and closes each pane when its work finishes. |
| [**sirkirby/routr**](https://github.com/sirkirby/routr) | 4 | Evaluates briefs with Jev, Clef, Ollama, or GPT-6 Luna to route five CLIs into Herdr panes, tabs, or headless git worktrees with hc/wait/check. |
| [**moonquddus/lookout**](https://github.com/moonquddus/lookout) | 1 | Mirrors Claude Code subagents and background shells via hooks into live herdr-core peek or tab panes showing prompts, tool calls, and replies. |
| [**buurzx/hc-a**](https://github.com/buurzx/hc-a) | 0 | Provides an agent-friendly CLI wrapper over herdr-core (hc) that prints compact TOON status tables and delegates tasks to child agents with report-back lines. Supports Claude Code, Codex, OpenCode, Pi, and omp without polling. |
| [**yuriti/herdr-delegate**](https://github.com/yuriti/herdr-delegate) | 0 | Lets a Claude Code or Codex session in Herdr delegate subtasks to cheaper or faster helper sessions through hc-delegate, hc-tell, and a delegate skill. Enforces concurrency and model-rank limits, supports interactive question sessions, and logs helper token costs in a journal. |

### Peer messaging, mailboxes and context handoffs

*8 projects. Peer relays, durable mailboxes, and context bridges connect coding agents for messaging and session handovers.*

| Project | Stars | What it does |
|---|--:|---|
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 631 | Links Pi sessions via an IPC broker for 1:1 messaging, Pi history entries, turn auto-triggers, guided handovers, and Herdr pane launches. |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 40 | Addresses tmux and Herdr sessions by garden id via entwurf_v2 with delivery receipts, reopening dormant siblings without sharing auth or tools. |
| [**alepar/herdr-threads**](https://github.com/alepar/herdr-threads) | 6 | Persists threads and seat IDs across harness switches and SSH hosts without a relay server, adding channels, ACK deadlines, and p0 idle wakes. |
| [**quangdang46/herdr_cross_session_messaging**](https://github.com/quangdang46/herdr_cross_session_messaging) | 2 | Runs herdr-routerd and a per-project SQLite pool for peer discovery, 1:1 threads, backoff retries, dead-lettering, and herdr-pool inbox pulls. |
| [**shentry/herdr-context-bridge**](https://github.com/shentry/herdr-context-bridge) | 1 | Transfers the active branch's effective Pi session context, including compaction summaries and native images, into another Pi, Claude Code, or Antigravity session inside the same Herdr workspace without LLM summarization. Ships as a Herdr app mod, Pi extension, and optional receiver hooks. |
| [**avery20024/herdr-async-message-relay**](https://github.com/avery20024/herdr-async-message-relay) | 1 | Queues messages between Herdr agents in SQLite and delivers each one when the recipient role is idle. Routes by stable role name and includes a terminal UI for message history. |
| [**mrsono0/gjc-herdr**](https://github.com/mrsono0/gjc-herdr) | 0 | Adds a Gajae Code (GJC) plugin for herdr-core (hc) terminals that provides /herdr-send prompt forwarding, /herdr-call local agent invocation, and file-based mailbox tools. Includes optional team-setup hooks for coordinating Claude Code, Antigravity CLI, and Codex panes. |
| [**Lu7h0r/herdr-mention**](https://github.com/Lu7h0r/herdr-mention) | 0 | Adds a Herdr app popup for @-mentioning panes in the current space or @@-mentioning agents across every space and machine. Inserts an hc send reference into your prompt or delivers a message directly to the target pane via hc. |

### Fleet monitoring dashboards and human-decision queues

*4 projects. Dashboards and attention queues that surface live agent states, blocked workers, and pending human decisions.*

| Project | Stars | What it does |
|---|--:|---|
| [**zyrre/corgi**](https://github.com/zyrre/corgi) | 1 | Runs Git worktree supervisors for Claude Code and Codex with a Herdr sidebar card, Omarchy widget, context and plan usage, and click-to-merge. |
| [**orascope/herdr-tower**](https://github.com/orascope/herdr-tower) | 0 | Groups Claude Code, Codex, Gemini, and opencode sessions by machine, workspace, tab, and pane in Herdr TUI with a resizable output preview. |
| [**timjonez/herd-orchestrator-cli**](https://github.com/timjonez/herd-orchestrator-cli) | 0 | Watches Herdr TUI and hc Claude Code sessions without an LLM, queues decisions in queue.json for ack/dismiss, and sends desktop or Herdr toasts. |
| [**simlf/captain-cards**](https://github.com/simlf/captain-cards) | 0 | Splits long firstmate replies into answerable decision cards, TL;DR summaries, and user-run shell commands inside a Herdr TUI or Herdr app popup before sending consolidated answers back. Also includes an interactive Herdr shortcut cheat sheet and flashcard trainer. |

### Task pipelines, code review and approval gates

*10 projects. Run structured coding pipelines, cross-model reviews, and approval gates that guide tasks from spec to pull request.*

| Project | Stars | What it does |
|---|--:|---|
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Coordinates Claude Code, Codex, and Pi via herdr-core (hc) using CodeGraph context, typed guard hooks, and PR acceptance checks. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Installs 39 phase skills across Claude Code, Codex, Droid, Pi, and OpenCode with brief and receipt validation and a Herdr socket lead loop. |
| [**captjt/rex-reviewer**](https://github.com/captjt/rex-reviewer) | 11 | Runs parallel blind Codex and Claude Code PR reviews in worktrees on herdr-core or Rex, plus a checker agent and macOS menu bar queue. |
| [**robi42/factory**](https://github.com/robi42/factory) | 4 | Pairs Claude Code planning and building with Codex in Herdr TUI panes, enforcing dual approval, Beads tasks, and test and branch guardrails. |
| [**DanielFGray/foreman**](https://github.com/DanielFGray/foreman) | 2 | Routes backlog tasks through user-drawn block pipelines with on/ask/off gates, model-ladder Reviewer escalation, and a Herdr app pane. |
| [**schemaitat/herdr-aven-plugin**](https://github.com/schemaitat/herdr-aven-plugin) | 1 | Dispatches Aven tasks to OpenCode agents in Git worktrees through herdr-core and supervises them from your terminal. Adds optional Herdr app mods with a task panel and a kanban board. |
| [**Gn0m0-dei/the-forgerdr**](https://github.com/Gn0m0-dei/the-forgerdr) | 1 | Provides a Claude Code workflow plugin and Herdr app layout, theme, and mod for spec-to-plan-to-build development across isolated git worktrees and Herdr tabs. Coordinates design approvals, PR reviews, memory via engram, and persistent terminal sessions through herdr-core (hc). |
| [**amoniacou/agent-skills**](https://github.com/amoniacou/agent-skills) | 0 | Provides a Claude Code and Codex plugin whose /amoniac:review workflow runs multi-round diff and plan debates between Claude and Codex in herdr-core panes. Also includes session-spawning, planning, and Go or Helm skills alongside PreToolUse guard hooks. |
| [**laboberken/cross-review**](https://github.com/laboberken/cross-review) | 0 | Runs cross-model adversarial code reviews across Claude Code, Codex, and OpenCode in parallel herdr-core panes within one tab. Dispatches independent reviewers with bundled hc templates, rules on P0-P3 findings, and re-reviews fixes. |
| [**ZanzyTHEbar/ocq**](https://github.com/ZanzyTHEbar/ocq) | 0 | Runs a local-first SQLite execution queue and project control plane on Linux for idempotent commands, OpenCode agent jobs in Workmux worktrees, and an optional Herdr app panel. Separates execution, validation, review, and integration lanes under admission limits and explicit user confirmation. |

### Issue, PR and tracker-driven agent launchers

*6 projects. Issue browsers, PR managers, and poll daemons that launch coding agents in Git worktrees from GitHub, Linear, or trackers.*

| Project | Stars | What it does |
|---|--:|---|
| [**mrolafsson/herdr-linear**](https://github.com/mrolafsson/herdr-linear) | 10 | Lists Linear issues by workflow status in Go; one key assigns you, sets In Progress, creates an origin/main worktree, and prompts Claude Code. |
| [**mrolafsson/herdr-github**](https://github.com/mrolafsson/herdr-github) | 8 | Manages GitHub PRs in Go across Mine/Review/repo tabs, toggling draft/ready, updating/merging, and running Claude Code in PR or fork worktrees. |
| [**tomoasleep/herdr-symphony**](https://github.com/tomoasleep/herdr-symphony) | 3 | Polls GitHub Projects, file, or schedule trackers in a headless TypeScript daemon, running OpenCode or Claude Code in per-issue gwq worktrees. |
| [**juanakajuan/dispatch**](https://github.com/juanakajuan/dispatch) | 1 | Tracks GitHub issues/PRs & sessions in a Rust TUI, running Claude, Codex, OpenCode, Antigravity, or Pi in .claude/worktrees/ via Herdr or tmux. |
| [**elboletaire/octopilot**](https://github.com/elboletaire/octopilot) | 0 | Polls GitHub issues and pull requests, spawns Claude Code workers in isolated git worktrees inside Herdr TUI or Herdr app spaces, and runs review-fix loops until merge. Ships a Rich terminal dashboard, Claude plugin, Herdr TUI plugin, and three Herdr app mods. |
| [**alexjmiller5/agent-dispatch**](https://github.com/alexjmiller5/agent-dispatch) | 0 | Launches Claude Code and Codex sessions in herdr-core (hc) or Herdr TUI tabs whenever Soma task rows are marked for dispatch or reach an opt-in due schedule. Long-polls the Soma hub from launchd on macOS and updates task status and notes as sessions start or fail. |

### Kanban and shared task boards for agents

*4 projects. Shared Kanban boards and mission ledgers track agent claims, dependencies, progress, and blocked work.*

| Project | Stars | What it does |
|---|--:|---|
| [**philals/mission-control-capcom**](https://github.com/philals/mission-control-capcom) | 1 | Splits Jira stories into PR-sized tasks and tracks dependencies, draft PRs, and GitHub CI across a Rust TUI, Web UI, and Herdr plugin. |
| [**jellespijker/herdr-kanban**](https://github.com/jellespijker/herdr-kanban) | 1 | Runs GitHub Projects v2 Kanban in a Herdr GPUI mod and TUI with per-ticket Git worktrees, dependency waves, and file-overlap alerts. |
| [**GumbyEnder/herdr-devboards**](https://github.com/GumbyEnder/herdr-devboards) | 0 | Connects Dev Boards to a five-lane curses Herdr pane, dispatching briefs to idle panes and claiming, delivering, or escalating missions. |
| [**calvinp0/herdr-htask**](https://github.com/calvinp0/herdr-htask) | 0 | Shows a Herdr side panel of what coding agents have done, are doing, and have blocked, from a shared SQLite task store. Agents add tasks with the htask command. |

### Scheduled routines, prompt queues and event triggers

*10 projects. Schedulers, heartbeats, workflow runners, and event watchers that launch or prompt Herdr agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules YAML cron prompts for Claude, Codex, and opencode in fresh git worktrees with per-task models, wake catch-up, and overlap skipping. |
| [**bon5co/bermuda**](https://github.com/bon5co/bermuda) | 13 | Runs Claude Code cron jobs and multi-step flows in Herdr splits with overwatch retries, leased resource claims, and human-input parking. |
| [**mikedclarke/herdr-shepherd**](https://github.com/mikedclarke/herdr-shepherd) | 8 | Executes cron routines, working-hours heartbeats, and timed headless scripts, opening agent runs in workspace tabs with native state detection. |
| [**kimsuhan/herdr-scheduler**](https://github.com/kimsuhan/herdr-scheduler) | 5 | Adds an in-app JS mod for recurring prompts and polling watchers, running agents in peeks, tabs, or hc worktrees with a timeline and history. |
| [**cantona/herdr-triggers**](https://github.com/cantona/herdr-triggers) | 3 | Polls TUI panes and app terminals every 200 ms with triggers.toml regex rules, firing send_text, notify, run, coprocess, or tab_mark actions. |
| [**salmonumbrella/herdr-kata**](https://github.com/salmonumbrella/herdr-kata) | 2 | Runs Kata cron jobs and workflows as agents and commands on herdr-core and reports each run back to Kata. Works as a headless worker with no UI of its own. |
| [**Wormav/herdr-queue**](https://github.com/Wormav/herdr-queue) | 1 | Lets you draft, reorder and queue prompts in a dedicated terminal panel beside an agent in Herdr TUI, then send the one you want. |
| [**myxaluch/herdr-agent-watch**](https://github.com/myxaluch/herdr-agent-watch) | 1 | Polls user-defined shell rules from a Herdr app mod and starts Claude Code or Codex agents in isolated Git worktrees when events occur. Ships with GitHub pull-request rules for requested reviews, PR comments, merges, and conflicts, displaying active runs in a bottom strip. |
| [**rianvdm/herdr-scheduled-jobs**](https://github.com/rianvdm/herdr-scheduled-jobs) | 0 | Schedules unattended recurring Claude Code runs on macOS via launchd from a Claude Code skill, sending clickable completion notifications or optional Postmark emails. Includes an optional Schedules tab mod for the Herdr app with next-run, pause, log, and run-now controls. |
| [**tiagokriok/herdr-triggers**](https://github.com/tiagokriok/herdr-triggers) | 0 | Schedules cron, one-off, and webhook triggers that open new Herdr spaces or workspaces running Claude Code, Codex, Pi, or OpenCode. Ships as a Go background service with a TUI editor, agent skill, and Herdr app panel. |

### Pi subagents and Herdr control extensions

*5 projects. Pi extensions that spawn subagents in Herdr panes or terminals and expose pane, terminal, or worktree controls.*

| Project | Stars | What it does |
|---|--:|---|
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs parallel Pi subagents in legacy Herdr panes or Herdr Core terminals with a live turn widget, single-turn interrupt, and /worktree handoff. |
| [**July24/pier**](https://github.com/July24/pier) | 9 | Adds todo_write, subagent, terminal, and ask_user_question plus /todos to Pi, using herdr-core terminal.run and pipe-channel sockets. |
| [**andrewfung729/pi-herdr-subagents**](https://github.com/andrewfung729/pi-herdr-subagents) | 0 | Spawns parallel Pi subagents in right-hand herdr-app/hc or herdr TUI splits, renaming each pane, keeping main focus, and steering results back. |
| [**asantos00/pi-herdr-fork-tab**](https://github.com/asantos00/pi-herdr-fork-tab) | 0 | Forks a running Pi conversation from any earlier prompt into a new focused Herdr tab in the same space using hc and herdr-app, even while the current agent is still working. Preserves a linked session branch and automatically submits the selected prompt in the new tab. |
| [**podkovyrin/pi-herdr-side**](https://github.com/podkovyrin/pi-herdr-side) | 0 | Extends Pi with a /side command that forks the active session into a resumable side chat in a new Herdr app or Herdr TUI pane and merges the transcript or summary back. |

### Pi foremen and crews that coordinate workers

*4 projects. Pi foremen and supervisors that dispatch, isolate, and monitor multi-agent worker crews in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**tobi/pi-herdr-workers**](https://github.com/tobi/pi-herdr-workers) | 17 | Coordinates Pi workers in neighboring Herdr panes using /team, CreateAgentPanel, /split-handoff, and /split-fork with XDG inboxes. |
| [**MikkelKappelPersson/shepherd**](https://github.com/MikkelKappelPersson/shepherd) | 9 | Spawns specialized Pi and OpenCode agents in visible Herdr or hc panes with narrow prompts, granular context, and durable session fieldnotes. |
| [**zzjcool/pi-legion**](https://github.com/zzjcool/pi-legion) | 2 | Supervises recursive centurion, worker, and scout Pi squads with worktree hc terminals, legion_mail, legion_phase, and SQLite WAL state. |
| [**nekomorph-woo/hapilon**](https://github.com/nekomorph-woo/hapilon) | 0 | Runs a Pi-based terminal coding agent with model tiers, project rules, safety gates, and Herdr worker and reviewer role panes. Reports semantic agent status to Herdr TUI and herdr-core via OSC 7501, auto-names session tabs, and registers a launcher in the Herdr app. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
