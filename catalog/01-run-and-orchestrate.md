# Awesome Herdr: Run and orchestrate agents

The full list for domain 1 of [Awesome Herdr](../README.md#1-run-and-orchestrate-agents), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1).

- [Official Herdr projects and skill (3)](#official-herdr-projects-and-skill)
- [Skills that teach agents to operate Herdr (9)](#skills-that-teach-agents-to-operate-herdr)
- [Orchestration skills for lead agents (16)](#orchestration-skills-for-lead-agents)
- [Lead-agent coordinators with worker tabs (7)](#lead-agent-coordinators-with-worker-tabs)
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

*115 projects. Supervisors, delegation tools, coding loops, queues, and reusable workflow packs for running one or many agents.*

### Official Herdr projects and skill

*3 projects. Core runtimes, desktop and terminal interfaces, official layouts, and installation packages maintained by the Herdr team.*

| Project | Stars | What it does |
|---|--:|---|
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 3,746 | Runs the official Herdr desktop app for terminals and coding agents on macOS, Windows, and Linux. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,019 | Runs persistent terminals and coding agents through the herdr-core runtime, with commands to start, message and wait for work on local or remote machines. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 35 | Shows a collection of Herdr app window layouts including Board, Chat, Mission, Pasture and Threads, plus a tmux-style prefix mod. |

### Skills that teach agents to operate Herdr

*9 projects. Installable agent skills and rule sets that teach coding agents how to control panes, tabs, and herdr-core sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 42 | Teaches coding agents to run background work, communicate with peers and operate across machines using herdr-core. |
| [**bext1998/herdr-core-skills**](https://github.com/bext1998/herdr-core-skills) | 9 | Provides an Agent Skill, specification, and drop-in rule set teaching coding agents how to run persistent terminals and manage layouts with hc and herdr-app across macOS, Linux, Windows, and WSL. |
| [**yangyang0507/herdr-skill**](https://github.com/yangyang0507/herdr-skill) | 3 | Refines Herdr agent coordination by replacing vague status polling with output markers and structured messages. Messages include sender, reply target, and task type, and a dependency-free `herdr-msg` Bash helper is included. |
| [**promovaweb/herdrfy**](https://github.com/promovaweb/herdrfy) | 3 | Teaches Claude Code, Codex, and OpenCode agents to detect their active surface and orchestrate panes, tabs, and sibling agents across both Herdr TUI and the Herdr app via hc. Includes reference guides, installation prompts, and automated skill tests in Portuguese. |
| [**ksachdeva/agent-skills**](https://github.com/ksachdeva/agent-skills) | 1 | Provides an Agent Skill (`herdr-mod-search`) that searches GitHub for Herdr app mods, downloads their `RECIPE.md` files without cloning, and evaluates candidates against user criteria. Includes a Python helper script for matching and saving mod recipes alongside other reusable skills. |
| [**cheahhl814/herdr-lab**](https://github.com/cheahhl814/herdr-lab) | 0 | Teaches coding agents safe Herdr delegation, including verified completion and provider preflight. |
| [**BIGPPWONG/herdr-app-skills**](https://github.com/BIGPPWONG/herdr-app-skills) | 0 | Provides a community Agent Skill that directs coding agents to use installed herdr-app and herdr-core (hc) manuals for layouts, settings, and agent coordination while avoiding Herdr TUI commands. Prompts for confirmation before modifying config or dispatching work outside a herdr-core terminal. |
| [**Kkoder-Cyclone/Herdr-skill-setup**](https://github.com/Kkoder-Cyclone/Herdr-skill-setup) | 0 | Guides AI coding agents through installing and configuring Herdr TUI, herdr-core, and the Herdr app alongside CLI agents, layouts, mods, and verification checks. Includes an install-root manifest spec, Star Wars Squad role presets, and architecture docs in Russian and English. |
| [**miyabi-satoh/yorozuya**](https://github.com/miyabi-satoh/yorozuya) | 0 | Collects reusable Claude Code skills for restarting sessions across Herdr and herdr-core (hc) with conversation handoffs, estimating Claude and Codex weekly quota pace, and running heavy commands in separate tabs. Includes cross-session machine locks and focus-takeover guards; docs are in Japanese. |

### Orchestration skills for lead agents

*16 projects. Agent skills and runbooks that let a coordinator session spawn, steer, and verify worker agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 149 | Provides reusable Agent Skills including hc-agent and herdr-agent for managing AI coding-agent worker fleets in the Herdr app and Herdr TUI. Keeps a root orchestrator pane while spawning, prompting, monitoring, and tearing down split workers. |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 23 | Coordinates Herdr coding agents with dispatch, handoff, result collection, and swarm skills. |
| [**robertodf99/fde-toolkit**](https://github.com/robertodf99/fde-toolkit) | 14 | Provides the agent-workflow skill for orchestrating Claude Code and Codex planner, implementer, and reviewer roles through herdr-core (hc) and the Herdr app. Bundles Hook Me Up for answering Claude Code and Codex prompts from native macOS notifications. |
| [**digitaltracer/agent-skills**](https://github.com/digitaltracer/agent-skills) | 6 | Provides Claude Code skills including council, which coordinates planning, implementation, and cross-review across Claude, Codex, and OpenCode tabs in Herdr or herdr-core. Also includes skills for commits, pull requests, review triage, and CI failure diagnosis. |
| [**xphiwork-dot/herdr-skills**](https://github.com/xphiwork-dot/herdr-skills) | 4 | Provides orchestrator and worker skills for both herdr-core/herdr-app and Herdr TUI across Claude Code, Oh My Pi, Codex, and Antigravity CLI. Scopes worktrees, writes handoff specs, spawns and steers workers, and verifies diffs and pull requests. |
| [**conscientiousness/herdr-rex-pstack-orchestrator**](https://github.com/conscientiousness/herdr-rex-pstack-orchestrator) | 2 | Adds Agent Skills for running visible multi-model coding teams across Pi, Codex and Claude Code in Herdr panes. Adds pstack review loops with a controller and workers. |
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

*7 projects. Coordinators where a lead session dispatches parallel workers into separate tabs and isolated Git worktrees.*

| Project | Stars | What it does |
|---|--:|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,242 | Supervises coding agents in separate Herdr TUI tabs, herdr-core (hc) terminals, and isolated Git worktrees. Supports Claude Code, Pi, Codex, OpenCode, and other agent harnesses. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 276 | Runs a lead agent and parallel coding lanes in Herdr TUI tabs, with resource guards and a gated merge workflow. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 55 | Turns one Claude Code session into a coordinator that dispatches, monitors, and cleans up up to three parallel worker sessions in separate Git worktrees and Herdr app tabs. Includes a background fleet watcher, backlog tracking, a cleanup skill, and a companion Herdr layout. |
| [**selimdizer/lonca**](https://github.com/selimdizer/lonca) | 6 | Runs a lead-and-lane multi-agent workflow where one planner dispatches Claude Code, Codex, OpenCode, and other agents into visible Herdr tabs and isolated Git worktrees. Enforces command shims, cross-model reviews, security checks, and risk-tiered pull-request merge gates with optional night mode. |
| [**Kvmyk/herdr-foreman**](https://github.com/Kvmyk/herdr-foreman) | 6 | Splits one plain-language task across your installed coding agents, with a lead agent that picks the agent and model for each part and runs each worker in its own Herdr pane and git worktree. Workers only propose changes until you approve a numbered list. |
| [**alexjpower74-create/rig**](https://github.com/alexjpower74-create/rig) | 0 | Orchestrates parallel Claude Code slices from a PLAN.md file-ownership contract in separate Herdr tabs or herdr-core (hc) tabs and isolated Git worktrees. Enforces slice boundaries with pre-commit guards and gates completion on fresh-eyes diff reviews and clean-worktree QA checks. |
| [**Tonours/fleet**](https://github.com/Tonours/fleet) | 0 | Runs proactive Claude Code, Codex, and Pi task threads in isolated Git worktrees through a macOS launchd daemon over herdr-core (hc) or Herdr TUI. Coordinates parallel worker PRs through a chief-of-staff session with PR-aware sleep and wake, optional Linear and Slack intake, and a Herdr app mod. |

### Fleet control planes and CLI harnesses

*10 projects. Command-line control planes and harnesses for launching, supervising, and recovering multi-agent fleets.*

| Project | Stars | What it does |
|---|--:|---|
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 23 | Monitors live agent output and orchestrates multi-agent workspaces across Herdr, OpenCode, and Claude sessions. |
| [**mupt-ai/context-drop**](https://github.com/mupt-ai/context-drop) | 20 | Provides a Herdr-backed meta-harness for orchestrating autonomous coding agents. |
| [**ShenghaiWang/helm**](https://github.com/ShenghaiWang/helm) | 2 | Provides an agent harness on top of Herdr for coordinating coding workflows. |
| [**fabriciof807/Tchelvis-Supervisor**](https://github.com/fabriciof807/Tchelvis-Supervisor) | 1 | Supervises parallel coding agents in herdr-core (hc) through a Rust daemon, Ratatui TUI, and companion Herdr app layout and mods. Triages blocked Claude Code, Codex, OpenCode, and Pi sessions with an on-demand containerized local LLM, whitelisted auto-replies, and gated action cards. |
| [**jeffarese/herdr-pool**](https://github.com/jeffarese/herdr-pool) | 1 | Dispatches coding agents and sharded test suites across a pool of local and SSH-connected machines on top of herdr-core (hc). Syncs uncommitted working-tree snapshots into remote git worktrees, selects machines by live CPU and memory load, and applies finished work back locally. |
| [**cineraria01/herdr-tools-public**](https://github.com/cineraria01/herdr-tools-public) | 0 | Provides a Go operational toolkit for running parallel Claude Code agent lanes across multiple macOS machines with herdr-core (hc). Includes worktree lane lifecycles, queue filling, pane balancing, safety hooks, and cross-machine binary and config sync. |
| [**shakefu/herdr-swarm**](https://github.com/shakefu/herdr-swarm) | 0 | Runs Claude Code, Codex, Antigravity CLI, OpenCode, MiMo Code, OpenClaw, Hermes Agent, and Kimi Code CLI under ACP adapters in herdr-core terminals with MCP interlink tools and an A2A gateway. Includes shepherd supervision modes and Herdr app mods for agent transcripts, spawning, and swarm boards. |
| [**Yttehs-HDX/agentctl**](https://github.com/Yttehs-HDX/agentctl) | 0 | Provides a Python CLI and bundled leader skill over herdr-core for managing a workspace-scoped pool of named worker agents in SQLite. Tracks leader bindings, launches shared or worktree workers, forwards prompts and keys, waits on worker groups, and recovers lost sessions. |
| [**bangedorrunt/flywheel**](https://github.com/bangedorrunt/flywheel) | 0 | Orchestrates multi-agent coding swarms and durable loops for OpenCode, Pi, and Grok on top of herdr-core (hc) or Rex pane backends with Beads task tracking. Runs built-in or composed YAML workflows across open, loop, and wave-swarm topologies with guarded verification gates. |
| [**trailboss-ai/trailboss**](https://github.com/trailboss-ai/trailboss) | 0 | Supervises coding-agent fleets across Claude Code, Codex, OpenCode, Pi, Gemini CLI, and Copilot CLI on Linux with live status, worktree tasks, teams, checkpoints, and session search. Integrates with Herdr via herdr-core (hc) and tracks token costs, subscription quotas, and PR delivery metrics. |

### Role-based agent teams and crew profiles

*13 projects. Multi-agent workflows and declarative role-profile kits that split work across planners, builders, captains, and reviewers.*

| Project | Stars | What it does |
|---|--:|---|
| [**zanuartri/herdr-rig**](https://github.com/zanuartri/herdr-rig) | 11 | Uses a manager agent to dispatch tickets to workers and reviewers in Herdr TUI or the Herdr app, with an optional desktop board. |
| [**sodam-ai/SoDam-Herdr-Orchestration-Kit**](https://github.com/sodam-ai/SoDam-Herdr-Orchestration-Kit) | 5 | Manages Markdown role definitions for multiple Claude Code windows in Herdr on Windows, generating role cards, tab plans, and portable export bundles with automatic backups. Includes a PowerShell management tool and an optional Herdr app panel. |
| [**rarce/herdr-crew**](https://github.com/rarce/herdr-crew) | 4 | Starts Claude Code, Codex and Pi roles in Herdr TUI tabs from a versioned crew file and shows a status board. |
| [**GenaroSalomone/foreman**](https://github.com/GenaroSalomone/foreman) | 3 | Runs coding agents in two separated roles on Herdr TUI or the Herdr app: a read-only planner that writes task briefs and isolated worktree executors that build and report back without polling. Supports Claude Code, Pi, and Antigravity with automated reviews, secret guards, and a cockpit mod. |
| [**Taimoorkhan1122/herdr-crew**](https://github.com/Taimoorkhan1122/herdr-crew) | 3 | Coordinates role-based coding agent teams in Herdr app tabs using a Lead agent, a Manager agent, isolated Git worktrees, and a shared tsk board. Supports Claude Code, OpenCode, and Command Code with declarative agent profiles and review-gated workflows. |
| [**WeightForge/herdr-agent-org**](https://github.com/WeightForge/herdr-agent-org) | 2 | Runs a PM, reviewer, and worker engineering team in Herdr App and herdr-core terminals across Claude Code, Codex, Antigravity, and OpenCode. Uses a Python CLI and agent skills to isolate workers in Git worktrees, track state under .ai/, and resume teams after restarts. |
| [**contursofran/contr-core**](https://github.com/contursofran/contr-core) | 0 | Runs planner, builder, and reviewer coding-agent teams on herdr-core with a Rust session feed helper, profile-driven orchestration CLI, and Claude Code plugin. Also embeds a web view for monitoring sessions from a phone. |
| [**followcat/backlot**](https://github.com/followcat/backlot) | 0 | Runs a multi-agent film-studio orchestrator over herdr-core (hc) and a forked hc-tui terminal client where producer, writer, director, and actor roles collaborate in separate worktrees. Tracks deliveries, checks, and reviews in a ledger while surfacing permission prompts in a Call Sheet. |
| [**RichardstGG/rw-ai-workflow**](https://github.com/RichardstGG/rw-ai-workflow) | 0 | Orchestrates a three-agent GitHub issue workflow in herdr-core terminals through a Claude Code plugin, keeping all state and logs outside the project repository. Claude plans, verifies, and opens draft pull requests while Antigravity or Codex implements in per-issue worktrees and Antigravity reviews each pull request. |
| [**blake-ai-slop/crewline**](https://github.com/blake-ai-slop/crewline) | 0 | Runs a planner, parallel Git-worktree workers, and a reviewer agent for Claude Code and Codex inside herdr-app and herdr-core (hc). Keeps shared project context in Git and targets Windows with experimental Linux and macOS support. |
| [**gdtknight/herdr-agy-workflow**](https://github.com/gdtknight/herdr-agy-workflow) | 0 | Orchestrates a seven-tab Shift-Left engineering team over herdr-core (hc), the Herdr app, or Herdr TUI using Antigravity CLI (agy) across research, design, verification, coding, and parallel review roles. Streams live worker output, gates phases on automated review verdicts and human approval, and retries failed steps automatically. |
| [**k-dang/fleet**](https://github.com/k-dang/fleet) | 0 | Coordinates a hierarchy of Claude Code orchestrators and project leads over herdr-core (hc) templates to dispatch implement and investigate worker agents in git worktrees. Tracks task briefs, reviews pull requests or investigation reports, and ships a digest view. |
| [**smkamranqadri/herdr-brigade**](https://github.com/smkamranqadri/herdr-brigade) | 0 | Coordinates multi-project coding work in Herdr using a Coordinator agent, per-project Captain agents, and per-task worker agents on Claude Code, Codex, or Pi in isolated Git worktrees. Includes a live Brigade panel mod for the Herdr app and opens pull requests through gh. |

### Subagent spawning, routing and task delegation

*6 projects. Tools that route tasks, spawn subagent panes, and return results to a parent coding session.*

| Project | Stars | What it does |
|---|--:|---|
| [**sorrellabs/brgr**](https://github.com/sorrellabs/brgr) | 5 | Lets a Codex or Claude Code session hand tasks to Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, Pi, and other workers in split Herdr panes, answering their trust and update prompts. Each result comes back sealed for the lead agent to accept or reject; deciding closes the pane and removes the worktree when nothing would be lost. |
| [**arvkonstantin/herdr-codex-subagents**](https://github.com/arvkonstantin/herdr-codex-subagents) | 4 | Opens temporary read-only Herdr panes for Codex subagents and closes them when their work finishes. |
| [**sirkirby/routr**](https://github.com/sirkirby/routr) | 4 | Routes coding tasks to Claude Code, Codex, Cursor, Antigravity and Kiro workers in Herdr TUI panes or Herdr app tabs. |
| [**moonquddus/lookout**](https://github.com/moonquddus/lookout) | 1 | Shows each Claude Code subagent and background shell in its own pane with prompt, tool calls, and live output. Closes panes shortly after the work stops. |
| [**buurzx/hc-a**](https://github.com/buurzx/hc-a) | 0 | Provides an agent-friendly CLI wrapper over herdr-core (hc) that prints compact TOON status tables and delegates tasks to child agents with report-back lines. Supports Claude Code, Codex, OpenCode, Pi, and omp without polling. |
| [**yuriti/herdr-delegate**](https://github.com/yuriti/herdr-delegate) | 0 | Lets a Claude Code or Codex session in Herdr delegate subtasks to cheaper or faster helper sessions through hc-delegate, hc-tell, and a delegate skill. Enforces concurrency and model-rank limits, supports interactive question sessions, and logs helper token costs in a journal. |

### Peer messaging, mailboxes and context handoffs

*8 projects. Mailboxes, relays, and context bridges for direct agent-to-agent messaging and session handovers.*

| Project | Stars | What it does |
|---|--:|---|
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 631 | Connects Pi coding-agent sessions with direct 1:1 messaging, live status, and guided session handovers. Resolves live Herdr TUI and Herdr app locations and opens missing peer sessions in new Herdr project panes. |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 40 | Connects Pi, Claude Code, Codex, Copilot, OMP, and Antigravity sessions in Herdr or tmux so they can address, message, and open visible siblings without sharing auth, tools, or transcripts. Includes a Herdr integration for pi and Claude Code. |
| [**alepar/herdr-threads**](https://github.com/alepar/herdr-threads) | 6 | Sends durable messages between Claude Code, Codex, Antigravity and Hermes agents across Herdr TUI sessions and machines. |
| [**quangdang46/herdr_cross_session_messaging**](https://github.com/quangdang46/herdr_cross_session_messaging) | 2 | Gives coding agents in the same Herdr project a SQLite-backed message pool for peer discovery, threaded messages, and automatic delivery retries via a local router daemon. Ships as a Rust CLI, Unix-socket client, Herdr TUI plugin, and agent skill. |
| [**shentry/herdr-context-bridge**](https://github.com/shentry/herdr-context-bridge) | 1 | Transfers the active branch's effective Pi session context, including compaction summaries and native images, into another Pi, Claude Code, or Antigravity session inside the same Herdr workspace without LLM summarization. Ships as a Herdr app mod, Pi extension, and optional receiver hooks. |
| [**avery20024/herdr-async-message-relay**](https://github.com/avery20024/herdr-async-message-relay) | 1 | Queues messages between Herdr agents in SQLite and delivers each one when the recipient role is idle. Routes by stable role name and includes a terminal UI for message history. |
| [**mrsono0/gjc-herdr**](https://github.com/mrsono0/gjc-herdr) | 0 | Adds a Gajae Code (GJC) plugin for herdr-core (hc) terminals that provides /herdr-send prompt forwarding, /herdr-call local agent invocation, and file-based mailbox tools. Includes optional team-setup hooks for coordinating Claude Code, Antigravity CLI, and Codex panes. |
| [**Lu7h0r/herdr-mention**](https://github.com/Lu7h0r/herdr-mention) | 0 | Adds a Herdr app popup for @-mentioning panes in the current space or @@-mentioning agents across every space and machine. Inserts an hc send reference into your prompt or delivers a message directly to the target pane via hc. |

### Fleet monitoring dashboards and human-decision queues

*4 projects. Live status boards and attention queues that surface blocked agents and pending human decisions.*

| Project | Stars | What it does |
|---|--:|---|
| [**zyrre/corgi**](https://github.com/zyrre/corgi) | 1 | Shows a dashboard card per project in Herdr with its supervisor's latest message and worker states, naming every blocked worker. Adds a supervisor that runs them and an Omarchy bar widget. |
| [**orascope/herdr-tower**](https://github.com/orascope/herdr-tower) | 0 | Shows on one screen which Claude Code, Codex, Gemini, and opencode agents in Herdr TUI are working, waiting for you, or finished. Requires Herdr TUI 0.9.0 or newer. |
| [**timjonez/herd-orchestrator-cli**](https://github.com/timjonez/herd-orchestrator-cli) | 0 | Watches Herdr TUI agents, queues attention events, and notifies you when a human decision is needed. Launches Claude in a new workspace and submits an initial prompt. |
| [**simlf/captain-cards**](https://github.com/simlf/captain-cards) | 0 | Splits long firstmate replies into answerable decision cards, TL;DR summaries, and user-run shell commands inside a Herdr TUI or Herdr app popup before sending consolidated answers back. Also includes an interactive Herdr shortcut cheat sheet and flashcard trainer. |

### Task pipelines, code review and approval gates

*10 projects. Structured coding pipelines, cross-model code reviews, and approval gates that move tasks from plan to pull request.*

| Project | Stars | What it does |
|---|--:|---|
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 435 | Wraps repositories with a file-backed workflow harness, typed guard hooks, and CodeGraph context for long-running Claude Code, Codex, and Pi tasks. Uses herdr-core (hc) as its peer-terminal runtime for agent dispatch, collaboration, and acceptance reviews. |
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Enforces an evidence-gated engineering workflow across Claude Code, Codex, Droid, Pi, and OpenCode with phase skills, task briefs, and a contract validator. Includes a Herdr socket adapter with guarded prompt delivery and a turn-based lead loop. |
| [**captjt/rex-reviewer**](https://github.com/captjt/rex-reviewer) | 11 | Automates multi-agent GitHub pull-request reviews on top of herdr-core or Rex when a review is requested. Checks out each PR into isolated worktrees for parallel Codex or Claude Code reviewers, verifies findings with a checker agent, and queues checked reviews via a macOS menu bar app. |
| [**robi42/factory**](https://github.com/robi42/factory) | 4 | Runs Claude Code planning and building alongside Codex reviews in Herdr TUI, with Beads tracking tasks. |
| [**DanielFGray/foreman**](https://github.com/DanielFGray/foreman) | 2 | Dispatches coding agents across a task backlog through a pipeline you draw: author, review, and land, with approval gates. Includes a Herdr app pane that shows the pipeline and tasks. |
| [**schemaitat/herdr-aven-plugin**](https://github.com/schemaitat/herdr-aven-plugin) | 1 | Dispatches Aven tasks to OpenCode agents in Git worktrees through herdr-core and supervises them from your terminal. Adds optional Herdr app mods with a task panel and a kanban board. |
| [**Gn0m0-dei/the-forgerdr**](https://github.com/Gn0m0-dei/the-forgerdr) | 1 | Provides a Claude Code workflow plugin and Herdr app layout, theme, and mod for spec-to-plan-to-build development across isolated git worktrees and Herdr tabs. Coordinates design approvals, PR reviews, memory via engram, and persistent terminal sessions through herdr-core (hc). |
| [**amoniacou/agent-skills**](https://github.com/amoniacou/agent-skills) | 0 | Provides a Claude Code and Codex plugin whose /amoniac:review workflow runs multi-round diff and plan debates between Claude and Codex in herdr-core panes. Also includes session-spawning, planning, and Go or Helm skills alongside PreToolUse guard hooks. |
| [**laboberken/cross-review**](https://github.com/laboberken/cross-review) | 0 | Runs cross-model adversarial code reviews across Claude Code, Codex, and OpenCode in parallel herdr-core panes within one tab. Dispatches independent reviewers with bundled hc templates, rules on P0-P3 findings, and re-reviews fixes. |
| [**ZanzyTHEbar/ocq**](https://github.com/ZanzyTHEbar/ocq) | 0 | Runs a local-first SQLite execution queue and project control plane on Linux for idempotent commands, OpenCode agent jobs in Workmux worktrees, and an optional Herdr app panel. Separates execution, validation, review, and integration lanes under admission limits and explicit user confirmation. |

### Issue, PR and tracker-driven agent launchers

*6 projects. Trackers, issue browsers, and automated dispatchers that launch agent worktrees from GitHub, Linear, and Soma tasks.*

| Project | Stars | What it does |
|---|--:|---|
| [**mrolafsson/herdr-linear**](https://github.com/mrolafsson/herdr-linear) | 10 | Browses Linear issues and starts agents in issue worktrees from the Herdr app or a Herdr TUI popup. |
| [**mrolafsson/herdr-github**](https://github.com/mrolafsson/herdr-github) | 8 | Reviews and manages GitHub pull requests and starts agents in PR worktrees from the Herdr app or a Herdr TUI popup. |
| [**tomoasleep/herdr-symphony**](https://github.com/tomoasleep/herdr-symphony) | 3 | Reads issues from GitHub Projects, creates `gwq` worktrees, and runs one OpenCode agent per issue inside Herdr workspaces. |
| [**juanakajuan/dispatch**](https://github.com/juanakajuan/dispatch) | 1 | Browses a repository's open GitHub issues, pull requests, and running sessions in a Rust terminal UI and launches Claude Code, Codex, OpenCode, Antigravity, or Pi in per-issue Git worktrees. Supports Herdr TUI, herdr-app (hc), and tmux backends with live agent status detection. |
| [**elboletaire/octopilot**](https://github.com/elboletaire/octopilot) | 0 | Polls GitHub issues and pull requests, spawns Claude Code workers in isolated git worktrees inside Herdr TUI or Herdr app spaces, and runs review-fix loops until merge. Ships a Rich terminal dashboard, Claude plugin, Herdr TUI plugin, and three Herdr app mods. |
| [**alexjmiller5/agent-dispatch**](https://github.com/alexjmiller5/agent-dispatch) | 0 | Launches Claude Code and Codex sessions in herdr-core (hc) or Herdr TUI tabs whenever Soma task rows are marked for dispatch or reach an opt-in due schedule. Long-polls the Soma hub from launchd on macOS and updates task status and notes as sessions start or fail. |

### Kanban and shared task boards for agents

*4 projects. Shared task boards and ledgers that track agent claims, progress, and blocked work.*

| Project | Stars | What it does |
|---|--:|---|
| [**philals/mission-control-capcom**](https://github.com/philals/mission-control-capcom) | 1 | Breaks a Jira story into PR-sized tasks and shows tasks, draft PRs and CI stages on a terminal board. An optional Herdr plugin opens the board by key and launches agents in Herdr panes. |
| [**jellespijker/herdr-kanban**](https://github.com/jellespijker/herdr-kanban) | 1 | Coordinates multi-colleague and multi-agent work on a shared GitHub branch through a GitHub Projects v2 Kanban board in both the Herdr desktop app and Herdr TUI. Creates per-ticket worktrees, enforces conflict-free issue claims, warns on overlapping file edits, and supports Claude Code, Codex, OpenCode, Gemini CLI, Copilot CLI, and Antigravity. |
| [**GumbyEnder/herdr-devboards**](https://github.com/GumbyEnder/herdr-devboards) | 0 | Shows Dev Boards missions in a Herdr pane across all lanes and binds running missions to agent panes. Claims, delivers, escalates, and dispatches missions to idle agents. |
| [**calvinp0/herdr-htask**](https://github.com/calvinp0/herdr-htask) | 0 | Shows a Herdr side panel of what coding agents have done, are doing, and have blocked, from a shared SQLite task store. Agents add tasks with the htask command. |

### Scheduled routines, prompt queues and event triggers

*10 projects. Schedulers, prompt queues, and event watchers that launch or prompt agents on cron timers, webhooks, or pane rules.*

| Project | Stars | What it does |
|---|--:|---|
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 46 | Schedules recurring prompts and cron jobs that run agents in fresh Herdr worktrees. It supports task-specific MCP settings, collision protection, persistent run history, and a live monitoring board. |
| [**bon5co/bermuda**](https://github.com/bon5co/bermuda) | 13 | Schedules jobs as interactive agents in dedicated Herdr splits. It supports multi-step workflows, shared append-only discussion logs, and exclusive resource claims that remain valid across temporary sessions. |
| [**mikedclarke/herdr-shepherd**](https://github.com/mikedclarke/herdr-shepherd) | 8 | Runs cron routines, heartbeats, and recurring automation scripts in visible Herdr workspaces so background maintenance remains easy to inspect. |
| [**kimsuhan/herdr-scheduler**](https://github.com/kimsuhan/herdr-scheduler) | 5 | Schedules recurring agent prompts and JS watcher scripts directly inside a Herdr app panel without an external daemon, cron job, or CLI. Displays a past-and-upcoming timeline, per-day run history, and runs agents in the background, a space tab, or a dedicated Git worktree. |
| [**cantona/herdr-triggers**](https://github.com/cantona/herdr-triggers) | 3 | Watches Herdr TUI panes and Herdr app terminals for regular expressions you configure and acts on a match: types into the pane, posts a notification, runs a script, or marks the tab. One triggers.toml serves both, with secrets kept in a mode-0600 file. |
| [**salmonumbrella/herdr-kata**](https://github.com/salmonumbrella/herdr-kata) | 2 | Runs Kata cron jobs and workflows as agents and commands on herdr-core and reports each run back to Kata. Works as a headless worker with no UI of its own. |
| [**Wormav/herdr-queue**](https://github.com/Wormav/herdr-queue) | 1 | Lets you draft, reorder and queue prompts in a dedicated terminal panel beside an agent in Herdr TUI, then send the one you want. |
| [**myxaluch/herdr-agent-watch**](https://github.com/myxaluch/herdr-agent-watch) | 1 | Polls user-defined shell rules from a Herdr app mod and starts Claude Code or Codex agents in isolated Git worktrees when events occur. Ships with GitHub pull-request rules for requested reviews, PR comments, merges, and conflicts, displaying active runs in a bottom strip. |
| [**rianvdm/herdr-scheduled-jobs**](https://github.com/rianvdm/herdr-scheduled-jobs) | 0 | Schedules unattended recurring Claude Code runs on macOS via launchd from a Claude Code skill, sending clickable completion notifications or optional Postmark emails. Includes an optional Schedules tab mod for the Herdr app with next-run, pause, log, and run-now controls. |
| [**tiagokriok/herdr-triggers**](https://github.com/tiagokriok/herdr-triggers) | 0 | Schedules cron, one-off, and webhook triggers that open new Herdr spaces or workspaces running Claude Code, Codex, Pi, or OpenCode. Ships as a Go background service with a TUI editor, agent skill, and Herdr app panel. |

### Pi subagents and Herdr control extensions

*5 projects. Pi extensions that spawn subagents in Herdr panes and expose pane controls as slash commands or tools.*

| Project | Stars | What it does |
|---|--:|---|
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 86 | Runs asynchronous Pi subagents and approval-based review workflows entirely inside Herdr. |
| [**July24/pier**](https://github.com/July24/pier) | 9 | Adds a todo loop and interactive Pi subagents backed by herdr-core terminals, optionally displayed in the Herdr app. |
| [**andrewfung729/pi-herdr-subagents**](https://github.com/andrewfung729/pi-herdr-subagents) | 0 | Spawns asynchronous Pi subagents in Herdr TUI panes and steers completed results back to the parent session. |
| [**asantos00/pi-herdr-fork-tab**](https://github.com/asantos00/pi-herdr-fork-tab) | 0 | Forks a running Pi conversation from any earlier prompt into a new focused Herdr tab in the same space using hc and herdr-app, even while the current agent is still working. Preserves a linked session branch and automatically submits the selected prompt in the new tab. |
| [**podkovyrin/pi-herdr-side**](https://github.com/podkovyrin/pi-herdr-side) | 0 | Extends Pi with a /side command that forks the active session into a resumable side chat in a new Herdr app or Herdr TUI pane and merges the transcript or summary back. |

### Pi foremen and crews that coordinate workers

*4 projects. Multi-agent Pi supervisors that launch, coordinate, and monitor worker crews in Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**tobi/pi-herdr-workers**](https://github.com/tobi/pi-herdr-workers) | 17 | Opens Pi worker agents in neighboring Herdr TUI panes with `/team`, loop wakeups, and monitor tools. |
| [**MikkelKappelPersson/shepherd**](https://github.com/MikkelKappelPersson/shepherd) | 9 | Launches and coordinates specialized Pi agents in visible Herdr TUI panes, with shared fieldnotes for context. |
| [**zzjcool/pi-legion**](https://github.com/zzjcool/pi-legion) | 2 | Orchestrates recursive centurion, worker, and scout Pi agent squads backed by a shared SQLite ledger, inter-agent mail, and declarative phase gates. Hosts worktree-owning centurions inside live herdr-core (hc) terminals when available so users can watch and attach from the Herdr app. |
| [**nekomorph-woo/hapilon**](https://github.com/nekomorph-woo/hapilon) | 0 | Runs a Pi-based terminal coding agent with model tiers, project rules, safety gates, and Herdr worker and reviewer role panes. Reports semantic agent status to Herdr TUI and herdr-core via OSC 7501, auto-names session tabs, and registers a launcher in the Herdr app. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
