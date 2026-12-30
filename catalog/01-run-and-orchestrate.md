# Awesome Herdr: Run and orchestrate agents

The full list for domain 1 of [Awesome Herdr](../README.md#1-run-and-orchestrate-agents), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1).

- [Official Herdr projects and skill (3)](#official-herdr-projects-and-skill)
- [Skills that teach agents to operate Herdr (35)](#skills-that-teach-agents-to-operate-herdr)
- [Orchestration skills for lead agents (50)](#orchestration-skills-for-lead-agents)
- [Orchestration skills for parallel code reviews (22)](#orchestration-skills-for-parallel-code-reviews)
- [Lead-agent coordinators with worker tabs (47)](#lead-agent-coordinators-with-worker-tabs)
- [Fleet control planes and CLI harnesses (49)](#fleet-control-planes-and-cli-harnesses)
- [Role-based agent teams and crew profiles (58)](#role-based-agent-teams-and-crew-profiles)
- [Subagent spawning, routing and task delegation (41)](#subagent-spawning-routing-and-task-delegation)
- [Peer messaging, mailboxes and context handoffs (45)](#peer-messaging-mailboxes-and-context-handoffs)
- [Fleet monitoring dashboards and human-decision queues (26)](#fleet-monitoring-dashboards-and-human-decision-queues)
- [Task pipelines, code review and approval gates (18)](#task-pipelines-code-review-and-approval-gates)
- [Automated review and verification pipelines (48)](#automated-review-and-verification-pipelines)
- [Issue, PR and tracker-driven agent launchers (27)](#issue-pr-and-tracker-driven-agent-launchers)
- [Kanban and shared task boards for agents (14)](#kanban-and-shared-task-boards-for-agents)
- [Scheduled routines, prompt queues and event triggers (20)](#scheduled-routines-prompt-queues-and-event-triggers)
- [Pi subagents and Herdr control extensions (49)](#pi-subagents-and-herdr-control-extensions)
- [Pi foremen and crews that coordinate workers (28)](#pi-foremen-and-crews-that-coordinate-workers)

---

## 1. Run and orchestrate agents

*580 projects. Supervisors, delegation tools, coding loops, queues, and reusable workflow packs for running one or many agents.*

### Official Herdr projects and skill

*3 projects. Official Herdr tools run persistent desktop workspaces, manage headless hc terminals, and supply starter layouts and mods.*

| Project | Stars | What it does |
|---|--:|---|
| [**herdrdev/herdr-app**](https://github.com/herdrdev/herdr-app) | 4,452 | Runs the Rust desktop app with per-machine spaces, a sidebar for agent states and worker peeks, and herdr-core persistence across window closes. |
| [**herdrdev/herdr-core**](https://github.com/herdrdev/herdr-core) | 1,468 | Manages headless persistent terminals via the Rust hc CLI (run --bg, --keep, ls, attach, read, server) that survive disconnects and hc update. |
| [**herdrdev/herdr-layout-examples**](https://github.com/herdrdev/herdr-layout-examples) | 51 | Provides seven layouts (Board, Call, Chat, Code, Mission, Pasture, Threads), a Ctrl+B tmux-prefix mod, and keys.json for ~/.config/herdr-app. |

### Skills that teach agents to operate Herdr

*35 projects. Installable skills and rule sets teaching coding agents to control Herdr sessions, peers, layouts, and mods.*

| Project | Stars | What it does |
|---|--:|---|
| [**DeevsDeevs/agent-system · skills/hc**](https://github.com/DeevsDeevs/agent-system/tree/main/skills/hc) | 44 | Teaches agents to run background jobs via hc run --bg and hc wait, message peers with hc send/read/keys, and use hc exec/file across machines. |
| [**flurdy/agent-skills**](https://github.com/flurdy/agent-skills) | 11 | Teaches agents to manage Herdr terminals and windows through a dedicated skill. |
| [**bext1998/herdr-core-skills**](https://github.com/bext1998/herdr-core-skills) | 9 | Ships SKILL.md and rules/herdr-core.md teaching hc schema/error codes, herdr-app layout/mod/shot ops, and macOS/Linux/Windows/WSL quirks. |
| [**promovaweb/herdrfy**](https://github.com/promovaweb/herdrfy) | 5 | Guides agents to detect TUI/Desktop positions, reuse tabs while panes fit, and run full commands without aliases, with Portuguese guides/tests. |
| [**wyattjoh/skills**](https://github.com/wyattjoh/skills) | 3 | Teaches agents to operate herdr-core terminals and arrange desktop layouts. |
| [**yangyang0507/herdr-skill**](https://github.com/yangyang0507/herdr-skill) | 3 | Replaces polling with hc send and herdr pane run delivery, adding herdr-runtime detection and Bash helper herdr-msg with reply-to/task headers. |
| [**specsnl/agent-skills**](https://github.com/specsnl/agent-skills) | 2 | Teaches Claude Code to operate the Herdr desktop app and Core CLI. |
| [**YosukeIida/personal-agent-skills**](https://github.com/YosukeIida/personal-agent-skills) | 1 | Teaches agents to open worktree spaces and delegate through visible Herdr terminals. |
| [**NAMEWTA/skills-hub**](https://github.com/NAMEWTA/skills-hub) | 1 | Teaches agents in Chinese to launch Herdr Core workers and collect results. |
| [**tiagoornelas/ai-skills**](https://github.com/tiagoornelas/ai-skills) | 1 | Teaches agents to check which Herdr sessions use a worktree before cleanup. |
| [**giofornari/skills**](https://github.com/giofornari/skills) | 1 | Teaches Claude to arrange Herdr panes and customize layouts through the desktop CLI. |
| [**seonggukchoi/skills**](https://github.com/seonggukchoi/skills) | 1 | Teaches coding agents to target panes and arrange Herdr desktop windows. |
| [**ksachdeva/agent-skills**](https://github.com/ksachdeva/agent-skills) | 1 | Searches GitHub for Herdr mods, downloads RECIPE.md without cloning, evaluates candidates via herdr-mod-search, and matches/saves in Python. |
| [**cheahhl814/herdr-lab**](https://github.com/cheahhl814/herdr-lab) | 1 | Teaches coding agents safe Herdr delegation, including verified completion and provider preflight. |
| [**st-all-one/ai-guides**](https://github.com/st-all-one/ai-guides) | 0 | Teaches agents to configure Herdr layouts, manage terminals with hc and troubleshoot remote connections. |
| [**wiraperdana/herdr-shepherd-skill**](https://github.com/wiraperdana/herdr-shepherd-skill) | 0 | Teaches coding agents to operate Herdr, customize desktop layouts and test their own GPUI mods. |
| [**ccwq/hc-tookits**](https://github.com/ccwq/hc-tookits) | 0 | Teaches agents to select, create and validate Herdr Core launch templates. |
| [**KusatakeDotDev/Herdr-Claude-Plugins**](https://github.com/KusatakeDotDev/Herdr-Claude-Plugins) | 0 | Loads current Herdr app and Core manuals for Claude Code inside Herdr terminals. |
| [**mballstaedt/herdr-session-manager**](https://github.com/mballstaedt/herdr-session-manager) | 0 | Teaches Claude Code and Codex to organize and recover Herdr agent sessions. |
| [**bblaszkow06/skills**](https://github.com/bblaszkow06/skills) | 0 | Loads the current hc manual and session details into Claude Code. |
| [**dameleon/skills**](https://github.com/dameleon/skills) | 0 | Teaches agents to consult current Herdr v2 commands before managing terminals and panes. |
| [**HSoo-Kim/tern-kit**](https://github.com/HSoo-Kim/tern-kit) | 0 | Teaches Tern agents to launch remote Herdr jobs and wait for completion. |
| [**binbandit/bin-stack**](https://github.com/binbandit/bin-stack) | 0 | Teaches agents to launch helpers through hc and collect their reports. |
| [**FunnyQ/cc-plugins**](https://github.com/FunnyQ/cc-plugins) | 0 | Teaches coding agents to control desktop spaces and terminals through hc. |
| [**oskarwkarlsson/herdr-tui**](https://github.com/oskarwkarlsson/herdr-tui) | 0 | Teaches agents to open interactive data displays in Herdr splits or tabs. |
| [**lvyangyan12q/my-skill**](https://github.com/lvyangyan12q/my-skill) | 0 | Teaches agents to verify their Herdr Core environment before managing persistent terminals. |
| [**Daniel-Bretzke/agent-skills**](https://github.com/Daniel-Bretzke/agent-skills) | 0 | Teaches agents to control persistent Herdr terminals through hc and herdr-app. |
| [**colindomoney/skills**](https://github.com/colindomoney/skills) | 0 | Teaches agents to diagnose Herdr session ownership and repair desktop or core installations. |
| [**fert-feet/setup-skills**](https://github.com/fert-feet/setup-skills) | 0 | Teaches agents to back up and restore Herdr layouts and core settings. |
| [**chao243/skills**](https://github.com/chao243/skills) | 0 | Teaches OMP to launch and manage background sessions with the Herdr CLI. |
| [**master-g/skills**](https://github.com/master-g/skills) | 0 | Teaches agents to find, read and control other Herdr desktop terminals. |
| [**J3m5/skills**](https://github.com/J3m5/skills) | 0 | Provides separate skills for monitoring remote terminals and arranging Herdr desktop panes. |
| [**BIGPPWONG/herdr-app-skills**](https://github.com/BIGPPWONG/herdr-app-skills) | 0 | Provides a community Agent Skill that directs coding agents to use installed herdr-app and herdr-core (hc) manuals for layouts, settings, and agent coordination while avoiding Herdr TUI commands. Prompts for confirmation before modifying config or dispatching work outside a herdr-core terminal. |
| [**Kkoder-Cyclone/Herdr-skill-setup**](https://github.com/Kkoder-Cyclone/Herdr-skill-setup) | 0 | Guides AI coding agents through installing and configuring Herdr TUI, herdr-core, and the Herdr app alongside CLI agents, layouts, mods, and verification checks. Includes an install-root manifest spec, Star Wars Squad role presets, and architecture docs in Russian and English. |
| [**miyabi-satoh/yorozuya**](https://github.com/miyabi-satoh/yorozuya) | 0 | Collects reusable Claude Code skills for restarting sessions across Herdr and herdr-core (hc) with conversation handoffs, estimating Claude and Codex weekly quota pace, and running heavy commands in separate tabs. Includes cross-session machine locks and focus-takeover guards; docs are in Japanese. |

### Orchestration skills for lead agents

*50 projects. Agent skills and runbooks that let a lead session spawn, steer, and verify worker agents via Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**luongnv89/skills**](https://github.com/luongnv89/skills) | 154 | Spawns, monitors, and closes split workers from a root Herdr app or TUI pane via hc-agent and herdr-agent with .claude-plugin skills. |
| [**arronKler/herdr-skills**](https://github.com/arronKler/herdr-skills) | 24 | Dispatches 3-8 worker swarms across 8 CLIs via Python stdlib with --worktree isolation, decision logs, merge arbitration, and hidden evals. |
| [**victor-falcon/skills**](https://github.com/victor-falcon/skills) | 17 | Delegates tasks to fresh agents in separate Herdr tabs and Git worktrees. |
| [**RZfive/fangyang-le**](https://github.com/RZfive/fangyang-le) | 12 | Splits one assignment among parallel workers in a separate tiled Herdr tab. |
| [**Hariketsu/herdr-orch**](https://github.com/Hariketsu/herdr-orch) | 12 | Teaches coordinator agents to orchestrate external Codex and Antigravity CLI workers through herdr-core (hc) with bounded delegation, worktree isolation, and independent verification. Includes modular model-profile reference cards. |
| [**jefrykurniaone/grill-to-waves**](https://github.com/jefrykurniaone/grill-to-waves) | 9 | Coordinates ordered agent runs across repositories in Herdr and relays decisions to you. |
| [**Dimabytes/herdr-fleet**](https://github.com/Dimabytes/herdr-fleet) | 4 | Teaches a lead agent to launch parallel Herdr workers from JSON and collect reports. |
| [**dlebech/skills**](https://github.com/dlebech/skills) | 4 | Teaches lead agents to supervise concurrent Herdr runs across local and remote machines. |
| [**telepath-computer/team-skills**](https://github.com/telepath-computer/team-skills) | 4 | Teaches agents to supervise workers in herdr-core terminals with supervisr. |
| [**xphiwork-dot/herdr-skills**](https://github.com/xphiwork-dot/herdr-skills) | 4 | Pairs orchestrator and worker skills for herdr-core and Herdr TUI with scoped worktrees, handoff specs, inbox watchers, and diff/PR checks. |
| [**deluxesande/t3-herdr**](https://github.com/deluxesande/t3-herdr) | 3 | Teaches T3 Code to split Herdr tabs and check that workers are ready before sending tasks. |
| [**ainova-systems/intelligence-dev-packs**](https://github.com/ainova-systems/intelligence-dev-packs) | 3 | Routes changes to the responsible local or remote Herdr agent and tracks verification. |
| [**0xhaic/herdr-swarm**](https://github.com/0xhaic/herdr-swarm) | 2 | Coordinates Claude Code teams through shared Herdr boards and role templates. |
| [**andreaserradev-gbj/dev-workflow**](https://github.com/andreaserradev-gbj/dev-workflow) | 2 | Teaches Claude Code to monitor a Herdr worker without sending input. |
| [**skrrt-sh/skills**](https://github.com/skrrt-sh/skills) | 2 | Runs named Herdr agents in separate Git worktrees and integrates the resulting changes. |
| [**abhishek944/astack · skills/pi-herdr-skills**](https://github.com/abhishek944/astack/tree/main/skills/pi-herdr-skills) | 2 | Installs reusable Pi skills for planning, implementation, and Herdr-hosted agent workflows. |
| [**gagharutyunyan1993/ghorc**](https://github.com/gagharutyunyan1993/ghorc) | 1 | Teaches Claude Code to hand leadership to a fresh Herdr tab using a saved project state file. |
| [**guotree/herdr-ensemble**](https://github.com/guotree/herdr-ensemble) | 1 | Teaches a lead agent on Windows to delegate work through hc and verify each worker’s changes. |
| [**ptrandev/agent-skills**](https://github.com/ptrandev/agent-skills) | 1 | Teaches a lead agent to assign Claude Code and Codex workers separate Git worktrees through Herdr. |
| [**hhoikoo/agent-marketplace**](https://github.com/hhoikoo/agent-marketplace) | 1 | Starts Herdr workers from prompt files and coordinates them through a lead session. |
| [**Khazhinov/herdr-gsd-template**](https://github.com/Khazhinov/herdr-gsd-template) | 1 | Coordinates GSD development through persistent Herdr terminals and a Mission Control dashboard. |
| [**pallav10/herdr-orchestrator**](https://github.com/pallav10/herdr-orchestrator) | 1 | Plans task dependencies and delegates work to sibling panes from one Herdr controller. |
| [**tcuni24/tc-skills**](https://github.com/tcuni24/tc-skills) | 1 | Pairs planner and executor terminals using Herdr events to signal completed work. |
| [**venables/skills**](https://github.com/venables/skills) | 1 | Assigns each feature to a Claude worker with a dedicated Herdr terminal and worktree. |
| [**Nigel-wei-zhe/skills**](https://github.com/Nigel-wei-zhe/skills) | 0 | Teaches a lead agent to choose between local subagents and visible Herdr workers for a second opinion. |
| [**odinfree/antigravity-neon-herdr**](https://github.com/odinfree/antigravity-neon-herdr) | 0 | Teaches agents to keep an Antigravity worker running in Herdr and coordinate tasks across providers. |
| [**hongbietcode/agent-crew**](https://github.com/hongbietcode/agent-crew) | 0 | Teaches a planner to choose models by task cost and launch workers in a dedicated Herdr space. |
| [**XLF66666/herdr-hc-team**](https://github.com/XLF66666/herdr-hc-team) | 0 | Teaches a lead agent to assign each Herdr worker a role, branch and independent worktree. |
| [**DengNaichen/pstack-herdr**](https://github.com/DengNaichen/pstack-herdr) | 0 | Coordinates Claude Code and Codex from Antigravity through a shared Herdr Core message board. |
| [**sergio-farfan/herdr-team**](https://github.com/sergio-farfan/herdr-team) | 0 | Teaches Claude Code to assemble visible Herdr teams with role-specific helpers. |
| [**BEYONDEE-DEV/common-skills**](https://github.com/BEYONDEE-DEV/common-skills) | 0 | Delegates tasks from a coordinator workspace to workers in separate Herdr tabs. |
| [**guppyKoo/Guppy-Stack**](https://github.com/guppyKoo/Guppy-Stack) | 0 | Guides Claude Code through staged playbooks with workers in separate Herdr terminals. |
| [**nobudev7/ai-orchestration**](https://github.com/nobudev7/ai-orchestration) | 0 | Teaches a lead agent to delegate tasks through interactive Herdr worker sessions. |
| [**silver0416/claude-herdr-team**](https://github.com/silver0416/claude-herdr-team) | 0 | Lets Claude Code delegate to available teammates or launch three worker terminals. |
| [**fmarzuki/agent-skills**](https://github.com/fmarzuki/agent-skills) | 0 | Teaches agents to coordinate workers across multiple machines through Herdr Core. |
| [**sendelufa/herdr-orch**](https://github.com/sendelufa/herdr-orch) | 0 | Teaches Codex and Claude Code to dispatch workers and collect replies through Herdr. |
| [**smdsbz/herdr-super-agent**](https://github.com/smdsbz/herdr-super-agent) | 0 | Teaches a lead agent to route implementation tasks to Herdr Core workers. |
| [**parmenide-ai/harma**](https://github.com/parmenide-ai/harma) | 0 | Routes Claude Code and Codex tasks by model capability, credits and cost. |
| [**theroymind/claude-skills**](https://github.com/theroymind/claude-skills) | 0 | Guides Claude Code and Codex through a shared Herdr worker dispatch workflow. |
| [**jesus-mata/my-agent-skills**](https://github.com/jesus-mata/my-agent-skills) | 0 | Provides Herdr worker templates and skills for implementing tickets and specifications. |
| [**icchankun/skills**](https://github.com/icchankun/skills) | 0 | Teaches agents to coordinate background work through Herdr terminal addresses and replies. |
| [**Horef/claude-plugins**](https://github.com/Horef/claude-plugins) | 0 | Guides Claude Code through selecting and briefing helpers in herdr-core terminals. |
| [**beincy/my-skills-market**](https://github.com/beincy/my-skills-market) | 0 | Distributes tasks by worker load and collects results through Herdr callbacks. |
| [**antonnv22/SoftwareFactory**](https://github.com/antonnv22/SoftwareFactory) | 0 | Guides agents through building a herdr-core worker fleet with a live task dashboard. |
| [**kzger/three-agent-workflow**](https://github.com/kzger/three-agent-workflow) | 0 | Splits Linux project work among Codex, Claude Code and OpenCode through herdr-core. |
| [**victorhsb/skills**](https://github.com/victorhsb/skills) | 0 | Teaches Claude Code and Codex to coordinate agents across connected Herdr machines. |
| [**bencmorrison/skills**](https://github.com/bencmorrison/skills) | 0 | Teaches coordinators to divide work among separate Herdr terminals and track results. |
| [**ceragon/matt-loop**](https://github.com/ceragon/matt-loop) | 0 | Provides a dispatch-loop skill and Python relay that send approved prompts to named herdr-core and Herdr app sessions ticket by ticket. Waits for turns to settle, strips command echoes, and returns verbatim agent replies. |
| [**drillan/herdr-hub**](https://github.com/drillan/herdr-hub) | 0 | Distributes hub-and-spoke runbook skills and a bundled Python CLI for coordinating mixed Claude Code, Codex, and Devin worker lanes across herdr-core and Herdr TUI. Also includes companion skills to record and restore agent sessions across restarts. |
| [**vmpartner/agent-router**](https://github.com/vmpartner/agent-router) | 0 | Equips Claude Code, Codex, and Antigravity agents with a model-tiered orchestration skill that splits long tasks across parallel subagents with subscription budgets and bubblewrap sandboxes. Launches and inspects visible worker sessions in herdr-core (hc) and the Herdr app. |

### Orchestration skills for parallel code reviews

*22 projects. Skills that ask agents to review patches, compare findings or check changes independently.*

| Project | Stars | What it does |
|---|--:|---|
| [**robertodf99/fde-toolkit**](https://github.com/robertodf99/fde-toolkit) | 23 | Coordinates planner, implementer, and reviewer roles via herdr-core and agent-workflow, bundling Hook Me Up for macOS notification replies. |
| [**digitaltracer/agent-skills**](https://github.com/digitaltracer/agent-skills) | 6 | Leads a 2-4 Herdr tab council without writing code, adding --worktree runs, code-checked --autofix reviews, plus commit, PR, and CI skills. |
| [**c0mbateRxd/claude-conductor**](https://github.com/c0mbateRxd/claude-conductor) | 4 | Teaches Claude Code to split a plan among visible Herdr workers for coding and review. |
| [**conscientiousness/herdr-rex-pstack-orchestrator**](https://github.com/conscientiousness/herdr-rex-pstack-orchestrator) | 4 | Runs pstack review loops in Herdr, Rex, or herdr-core, verifying diffs via independent reviewers and routing accepted findings to fix workers. |
| [**maxanstey-meridian/workflow-skills**](https://github.com/maxanstey-meridian/workflow-skills) | 2 | Sends review requests to a separate Herdr terminal and wakes the requester on reply. |
| [**caronyan/cc-dispatcher**](https://github.com/caronyan/cc-dispatcher) | 1 | Teaches Claude Code to delegate reviews and tests to visible Herdr child terminals. |
| [**minfengyuan/harness-knowledge-base**](https://github.com/minfengyuan/harness-knowledge-base) | 1 | Routes tasks to Herdr Core role templates for repeated review and repair cycles. |
| [**fr3akX/pair-with**](https://github.com/fr3akX/pair-with) | 1 | Pairs Claude Code and Codex in Herdr to share a backlog and review changes. |
| [**minhtri2710/skills**](https://github.com/minhtri2710/skills) | 1 | Guides agents through scoped delivery and review tasks using herdr-core terminals. |
| [**Slone123c/herdr-improve-skill**](https://github.com/Slone123c/herdr-improve-skill) | 1 | Provides the improve-hc Agent Skill for running multi-agent codebase audits, self-contained plans, parallel Git worktree execution, and code review through persistent herdr-core (hc) terminals. Adapts shadcn/improve so an advisor agent dispatches executors and verification subagents while supporting human takeover via hc attach. |
| [**hwd6190128/agent-home**](https://github.com/hwd6190128/agent-home) | 0 | Teaches agents to combine built-in helpers with parallel Herdr workers for code reviews. |
| [**wlsdn020416/herchestra**](https://github.com/wlsdn020416/herchestra) | 0 | Divides work across Git worktrees and assigns independent reviewers before merging branches. |
| [**chuckjewell/herdr-agents**](https://github.com/chuckjewell/herdr-agents) | 0 | Organizes agents into named roles with structured handoffs and two independent reviews. |
| [**chux0519/pfstack**](https://github.com/chux0519/pfstack) | 0 | Teaches Herdr workers to report progress and hand worktrees to independent reviewers. |
| [**revsystem/claude-code-skills**](https://github.com/revsystem/claude-code-skills) | 0 | Teaches Claude Code to delegate research and reviews to herdr-core workers. |
| [**zk33/mgr**](https://github.com/zk33/mgr) | 0 | Delegates GitHub implementation and review tasks to Claude Code and Codex through hc. |
| [**Shouyupedia/spellbook**](https://github.com/Shouyupedia/spellbook) | 0 | Separates planning, implementation and independent reviews across Herdr Core agents. |
| [**kelvinz/cobb**](https://github.com/kelvinz/cobb) | 0 | Coordinates planning, implementation and review agents in separate terminals under one Herdr tab. |
| [**infiquetra/infiquetra-agent-plugins**](https://github.com/infiquetra/infiquetra-agent-plugins) | 0 | Provides portable agent workflow plugins, role prompts, and a session launcher built on herdr-core (hc) and the Herdr app. Supports Claude Code, Codex, OpenCode, and Hermes across planning, investigation, code review, and headless sandboxed review workflows. |
| [**komputa-io/komputa-practice**](https://github.com/komputa-io/komputa-practice) | 0 | Provides an agent engineering practice with rules, PreToolUse guards, and a Herdr worker skill for running visible owner, implementer, fixer, and reviewer roles via herdr-core (hc). Built for Antigravity, Pi, and Claude Code with stall-watching and report contracts. |
| [**GaetanoPiazzolla/duo-agent**](https://github.com/GaetanoPiazzolla/duo-agent) | 0 | Installs /duo-plan and /duo-ask skills for Claude Code and Antigravity that launch competing planner sessions in Herdr tabs over hc. Both agents draft independently, critique each other point by point across two rounds, and merge one plan with remaining disagreements highlighted. |
| [**Postmodum37/laima**](https://github.com/Postmodum37/laima) | 0 | Provides a Markdown role, workflow, and skill framework with a dedicated herdr-core and Herdr app adapter that turns a Claude Code, Codex CLI, or Antigravity session into a coordinator. Briefs worker tabs, tracks deliveries through review, and surfaces only decisions. |

### Lead-agent coordinators with worker tabs

*47 projects. Coordinators where a lead session dispatches parallel workers into Herdr tabs, Git worktrees, or guarded lanes.*

| Project | Stars | What it does |
|---|--:|---|
| [**kunchenguid/firstmate**](https://github.com/kunchenguid/firstmate) | 9,841 | Spawns Claude Code, Pi, Codex, and OpenCode agents into Herdr/tmux tabs and treehouse/Orca worktrees via shell skills and ship/scout contracts. |
| [**sisyphuslabs/dori-superagent**](https://github.com/sisyphuslabs/dori-superagent) | 308 | Drives oh-my-openagent lanes in Herdr tabs or headless hc sessions on Bun TypeScript with Slack/Discord/Telegram UI and 5-min verification. |
| [**petekp/coordinator**](https://github.com/petekp/coordinator) | 62 | Manages up to 3 Claude Code delegates in Git worktrees and Herdr tabs via /coordinator, fleet_watch.py (Python), gh CLI, and Markdown notes. |
| [**vib-z/stampede**](https://github.com/vib-z/stampede) | 15 | Starts a lead agent in Herdr Core to split a job among workers and arrange an independent review. |
| [**Kvmyk/herdr-foreman**](https://github.com/Kvmyk/herdr-foreman) | 8 | Splits one plain-language task across your installed coding agents, with a lead agent that picks the agent and model for each part and runs each worker in its own Herdr pane and git worktree. Workers only propose changes until you approve a numbered list. |
| [**arafathusayn/herdsman**](https://github.com/arafathusayn/herdsman) | 6 | Starts paired coding agents and their coordinators on herdr-core with a private inbox and an initial brief. |
| [**selimdizer/lonca**](https://github.com/selimdizer/lonca) | 6 | Routes Claude Code, Codex, OpenCode, Copilot, and omp into Git worktrees and Herdr tabs with shims, git hooks, and cross-model/human PR gates. |
| [**andyjjrt/oh-my-herdr**](https://github.com/andyjjrt/oh-my-herdr) | 4 | Launches parallel Herdr workers after you approve the lead agent’s plan. |
| [**pkieltyka/factory**](https://github.com/pkieltyka/factory) | 3 | Assigns work to Herdr Core agents and integrates approved changes through an operator. |
| [**takealook97/orch**](https://github.com/takealook97/orch) | 2 | Lets a lead session hand subtasks to workers in Herdr app panes. |
| [**tortoise10h/buddy**](https://github.com/tortoise10h/buddy) | 2 | Coordinates persistent Herdr workers across projects and tracks progress through terminal status reports. |
| [**samuelj1519/bridge**](https://github.com/samuelj1519/bridge) | 1 | Lets Codex Desktop or DeepSeek Harness coordinate workers in Herdr Core terminals and check their results. |
| [**hwh950105/herdr-agent-team**](https://github.com/hwh950105/herdr-agent-team) | 1 | Lets Claude Code assign work to Codex and Antigravity and require passing tests before closing tasks. |
| [**Xhelliom/herdwise**](https://github.com/Xhelliom/herdwise) | 1 | Turns spoken or typed requests into batches of work for an orchestrator to assign to Herdr agents. |
| [**jijia-Huang/HerdrCommander**](https://github.com/jijia-Huang/HerdrCommander) | 1 | Routes jobs between Claude Code and Codex workers through a shared Herdr bridge. |
| [**Tonours/fleet**](https://github.com/Tonours/fleet) | 1 | Runs proactive Claude Code, Codex, and Pi task threads in isolated Git worktrees through a macOS launchd daemon over herdr-core (hc) or Herdr TUI. Coordinates parallel worker PRs through a chief-of-staff session with PR-aware sleep and wake, optional Linear and Slack intake, and a Herdr app mod. |
| [**douglasjarquin/sum**](https://github.com/douglasjarquin/sum) | 0 | Sends approved tasks to isolated Herdr workers and asks a separate reviewer to check their work. |
| [**IrfanFared/herdr-agent-harness**](https://github.com/IrfanFared/herdr-agent-harness) | 0 | Coordinates Command Code workers in Herdr and puts their tasks and replies on a board and inbox. |
| [**thapr0digy/flowryn**](https://github.com/thapr0digy/flowryn) | 0 | Lets a Claude Code or Pi lead dispatch Herdr Core workers into separate Git worktrees. |
| [**TolemyW/agent-prism**](https://github.com/TolemyW/agent-prism) | 0 | Coordinates multiple Herdr workers from one Claude Code conversation and lists them on a companion board. |
| [**si618/heelr**](https://github.com/si618/heelr) | 0 | Assigns a lead agent to each Herdr space and publishes progress reports for its workers. |
| [**bjoernellens1/herdr-opencode-supervised**](https://github.com/bjoernellens1/herdr-opencode-supervised) | 0 | Lets Claude Code or Codex supervise local Pi workers in separate Herdr terminals for implementation and review. |
| [**hbjydev/herdr-tower**](https://github.com/hbjydev/herdr-tower) | 0 | Opens a Herdr workspace for directing a lead agent and monitoring workers. |
| [**faza13/jongos**](https://github.com/faza13/jongos) | 0 | Splits requests from a coordinator tab among Codex workers in Herdr. |
| [**mohamedessambarakat/mate**](https://github.com/mohamedessambarakat/mate) | 0 | Assigns each worker a Herdr tab and a separate worktree for code changes. |
| [**tstickler/herdr-kit**](https://github.com/tstickler/herdr-kit) | 0 | Routes Claude Code and Codex tasks to workers with role-specific models and review steps. |
| [**kendaroo/halvard**](https://github.com/kendaroo/halvard) | 0 | Coordinates implementation and review in separate Herdr panes from a lead session. |
| [**NDP4/falcon-harness**](https://github.com/NDP4/falcon-harness) | 0 | Coordinates Antigravity and OpenCode workers from a single lead terminal. |
| [**koriebruh/JCC**](https://github.com/koriebruh/JCC) | 0 | Gives a Claude Code lead its own Herdr tab to coordinate workers. |
| [**ElliotCLawrence/Cletus-Orchestration-Suite**](https://github.com/ElliotCLawrence/Cletus-Orchestration-Suite) | 0 | Coordinates Herdr workers through a lead agent and tracks progress on the desktop. |
| [**isvoboda/team**](https://github.com/isvoboda/team) | 0 | Launches a Codex or Antigravity administrator in a Herdr Core terminal. |
| [**timurproko/crew**](https://github.com/timurproko/crew) | 0 | Delegates tasks from one coordinator to workers in separate terminals and worktrees. |
| [**wolzey/chartroom**](https://github.com/wolzey/chartroom) | 0 | Dispatches workers from one lead session into separate worktrees using an experimental hc runner. |
| [**maxxheth/herdr-team**](https://github.com/maxxheth/herdr-team) | 0 | Coordinates Codex and Claude Code workers across worktrees with recoverable task records. |
| [**oargatamas/herdr-claude**](https://github.com/oargatamas/herdr-claude) | 0 | Coordinates independent Claude workers through herdr-core and supports separate Claude accounts. |
| [**tripleelectric/suburi**](https://github.com/tripleelectric/suburi) | 0 | Routes project requests to persistent Claude Code workers in Herdr terminals. |
| [**lubit/herder-bot**](https://github.com/lubit/herder-bot) | 0 | Coordinates sandboxed Herdr Core workers through a persistent local chat daemon. |
| [**salumguilherme/coordinator-herdr**](https://github.com/salumguilherme/coordinator-herdr) | 0 | Turns Claude Code into a coordinator that launches, monitors and closes Herdr workers. |
| [**kei-s/banto-cli**](https://github.com/kei-s/banto-cli) | 0 | Routes assignments between Herdr Core agents through commands issued by a lead agent. |
| [**alsonlu/firstmate**](https://github.com/alsonlu/firstmate) | 0 | Extends Firstmate with in-place worker restarts and structured decision rounds for Herdr teams. |
| [**TastyTom13/firstmate**](https://github.com/TastyTom13/firstmate) | 0 | Runs individual crew members in herdr-core terminals through an experimental session backend. |
| [**duylongpro99/head-chief**](https://github.com/duylongpro99/head-chief) | 0 | Starts Claude Code workers in herdr-core terminals under one coordinating session. |
| [**jackzhouse/AI-Agent-Harness-tukangkode**](https://github.com/jackzhouse/AI-Agent-Harness-tukangkode) | 0 | Coordinates Claude Code workers through a Herdr board with per-worker history. |
| [**jerridan/crew**](https://github.com/jerridan/crew) | 0 | Coordinates Claude Code workers in Herdr terminals to produce draft pull requests. |
| [**bangedorrunt/toron**](https://github.com/bangedorrunt/toron) | 0 | Coordinates agent crews in visible Herdr Core panes under a lead agent. |
| [**august-agent/firstmate**](https://github.com/august-agent/firstmate) | 0 | Separates read-only investigations from implementation tasks in an experimental herdr-core worker backend. |
| [**s0undt3ch/shepherds-crook**](https://github.com/s0undt3ch/shepherds-crook) | 0 | Coordinates Claude Code workers through individual briefs and result files in Herdr. |

### Fleet control planes and CLI harnesses

*49 projects. Control planes and CLI harnesses for launching, routing, and supervising multi-agent fleets.*

| Project | Stars | What it does |
|---|--:|---|
| [**vanillagreencom/kendex**](https://github.com/vanillagreencom/kendex) | 99 | Lets orchestration skills control Herdr terminals through a shared runtime that also supports tmux. |
| [**meviusisback/agent-orchestr**](https://github.com/meviusisback/agent-orchestr) | 26 | Tracks live Herdr, terminal, T3 Code, and Hermes sessions in a Python/QML Omarchy bar with one-click Hyprland focus and API-key redaction. |
| [**mupt-ai/context-drop**](https://github.com/mupt-ai/context-drop) | 22 | Discovers herdr, tmux, Rex, and desktop sessions in a Go CLI/TUI to route prompts and files and start or stop agents across an org mesh. |
| [**vibest-dev/vibest**](https://github.com/vibest-dev/vibest) | 16 | Hands a running Herdr Core task to a different coding agent while keeping its working directory and queued messages. |
| [**EvgeniiRay/software-factory**](https://github.com/EvgeniiRay/software-factory) | 16 | Provides a working Herdr Core fleet that alerts the lead when agents stall. |
| [**AjaxZhan/Muho**](https://github.com/AjaxZhan/Muho) | 10 | Maps delegations between local and remote Herdr agents in a live tree and queues messages while recipients work. |
| [**damian87x/oh-my-copilot**](https://github.com/damian87x/oh-my-copilot) | 6 | Runs GitHub Copilot CLI teams in background Herdr Core terminals. |
| [**cego/collie**](https://github.com/cego/collie) | 5 | Opens agent tabs for selected workflows and surfaces decisions after review. |
| [**carteakey/orcherd**](https://github.com/carteakey/orcherd) | 3 | Coordinates persistent agents across dependent tasks and separate Git worktrees. |
| [**Dawnvael/orchestrator**](https://github.com/Dawnvael/orchestrator) | 2 | Tracks delegated goals and feedback in SQLite across independent Herdr Core terminals. |
| [**insightflo/dgate**](https://github.com/insightflo/dgate) | 2 | Routes coding tasks through agents and exposes each repository’s lead terminal. |
| [**bond-labs-hq/bond**](https://github.com/bond-labs-hq/bond) | 2 | Coordinates multiple coding tools in Herdr Core terminals through Bond’s app mode. |
| [**ShenghaiWang/helm**](https://github.com/ShenghaiWang/helm) | 2 | Enforces human-confirmed gates before launching multi-role agents in isolated git worktrees via Python CLI with Herdr panes and a cost ledger. |
| [**corekraft/kore**](https://github.com/corekraft/kore) | 1 | Runs Kore agent sessions through Herdr Core and tracks terminal events for the command-line harness. |
| [**CorvidLabs/tob**](https://github.com/CorvidLabs/tob) | 1 | Runs local model agents in Herdr terminals to work on shared quests. |
| [**danyow/herdr-bevy**](https://github.com/danyow/herdr-bevy) | 1 | Starts and resumes agents across multiple machines using persistent Herdr Core terminals. |
| [**pierrelissope/kiros**](https://github.com/pierrelissope/kiros) | 1 | Launches coding agents through Herdr Core for parallel implementation and automated reviews. |
| [**lmuehleisen/xo**](https://github.com/lmuehleisen/xo) | 1 | Runs crew members in separate terminals through an experimental herdr-core backend. |
| [**fabriciof807/Tchelvis-Supervisor**](https://github.com/fabriciof807/Tchelvis-Supervisor) | 1 | Supervises parallel hc sessions via a Rust FSM daemon, SQLite WAL, Ratatui TUI queue, shell pruning, and deterministic or local-LLM triage. |
| [**jeffarese/herdr-pool**](https://github.com/jeffarese/herdr-pool) | 1 | Launches agents and sharded tests across local and SSH hc hosts by CPU/RAM load via a daemonless Rust CLI with worktree sync and pull --apply. |
| [**shakefu/herdr-swarm**](https://github.com/shakefu/herdr-swarm) | 1 | Runs Claude Code, Codex, Antigravity CLI, OpenCode, MiMo Code, OpenClaw, Hermes Agent, and Kimi Code CLI under ACP adapters in herdr-core terminals with MCP interlink tools and an A2A gateway. Includes shepherd supervision modes and Herdr app mods for agent transcripts, spawning, and swarm boards. |
| [**Yttehs-HDX/agentctl**](https://github.com/Yttehs-HDX/agentctl) | 1 | Provides a Python CLI and bundled leader skill over herdr-core for managing a workspace-scoped pool of named worker agents in SQLite. Tracks leader bindings, launches shared or worktree workers, forwards prompts and keys, waits on worker groups, and recovers lost sessions. |
| [**fitzzz/fleet**](https://github.com/fitzzz/fleet) | 0 | Runs Claude Code, Codex and other agents in parallel through a shared workflow on Herdr Core. |
| [**GunP4ng/lane-control**](https://github.com/GunP4ng/lane-control) | 0 | Controls Codex and Antigravity sessions across Herdr terminals through shared commands. |
| [**okou-ai/kantutani**](https://github.com/okou-ai/kantutani) | 0 | Drives Codex, Claude Code and Antigravity in persistent Herdr Core terminals. |
| [**vibed-coded/gantry**](https://github.com/vibed-coded/gantry) | 0 | Supervises remote coding agents in separate worktrees through Herdr terminals. |
| [**supersonic-hq/supersonic-cli**](https://github.com/supersonic-hq/supersonic-cli) | 0 | Connects Supersonic’s automated task queue to Herdr through a mod and Core adapter. |
| [**Khazhinov/herdr-agent-kit**](https://github.com/Khazhinov/herdr-agent-kit) | 0 | Organizes MCP services, linked projects and worker calls for agents running under herdr-core. |
| [**ukyi-app/olive**](https://github.com/ukyi-app/olive) | 0 | Launches workers in isolated herdr-core sessions under budget and concurrency limits. |
| [**DamChan0/dbot**](https://github.com/DamChan0/dbot) | 0 | Hosts parallel coding workers in herdr-core and tracks their missions in Dbot. |
| [**luis-ota/sheeps**](https://github.com/luis-ota/sheeps) | 0 | Controls autonomous agent teams from a terminal interface built on herdr-core. |
| [**YangHungTW/atrium**](https://github.com/YangHungTW/atrium) | 0 | Plans, assigns and checks work across interactive agents in separate Herdr terminals. |
| [**aurimasniekis/go-spaceman**](https://github.com/aurimasniekis/go-spaceman) | 0 | Queues Claude Code and Codex jobs in herdr-core terminals with a shared inbox. |
| [**musutrade/crewmoor**](https://github.com/musutrade/crewmoor) | 0 | Assigns requirements to Herdr agents and records feedback and delivery status. |
| [**vimkim/hc-commander**](https://github.com/vimkim/hc-commander) | 0 | Supervises groups of Herdr agents and shows pending decisions in a web dashboard. |
| [**jaim3r0jas/myflow**](https://github.com/jaim3r0jas/myflow) | 0 | Starts and tracks a separate Claude Code session for each Herdr task. |
| [**kennywam/agent-setup**](https://github.com/kennywam/agent-setup) | 0 | Coordinates Claude Code and Codex across two machines using a shared task registry. |
| [**maybe-kefka/herdr-bots**](https://github.com/maybe-kefka/herdr-bots) | 0 | Manages teams and asynchronous handoffs across Pi, Antigravity and Codex terminals. |
| [**Thoughtformer/jackalope**](https://github.com/Thoughtformer/jackalope) | 0 | Runs interactive Herdr Core terminals alongside coding agents in a Windows control panel. |
| [**Joaquinvesapa/vesapa-galaxy**](https://github.com/Joaquinvesapa/vesapa-galaxy) | 0 | Maps live Herdr workers to separate worktrees controlled from one conversation. |
| [**mjozefiak/agent-harness**](https://github.com/mjozefiak/agent-harness) | 0 | Checks subscription limits before launching workers and tracks Herdr runs in a ledger. |
| [**matthewmc1/darkfactory**](https://github.com/matthewmc1/darkfactory) | 0 | Manages persistent remote agent sessions and task state through a Herdr Core gateway. |
| [**hay-kot/ktrlr**](https://github.com/hay-kot/ktrlr) | 0 | Manages herdr-core sessions and tasks across machines from a desktop window or CLI. |
| [**CollaalloC/Tarla**](https://github.com/CollaalloC/Tarla) | 0 | Coordinates workspace supervisors and remote coding agents running on herdr-core execution hosts. |
| [**whelp99-code/autoloop**](https://github.com/whelp99-code/autoloop) | 0 | Tracks herdr-core terminals alongside Hide and Ovis sessions in a shared status report. |
| [**dissonantP/meatspace**](https://github.com/dissonantP/meatspace) | 0 | Organizes agents into nested spaces with Herdr terminals that survive server restarts. |
| [**Augustine-723/agent**](https://github.com/Augustine-723/agent) | 0 | Launches Duo model workers in Herdr terminals while preserving existing job identifiers. |
| [**bangedorrunt/flywheel**](https://github.com/bangedorrunt/flywheel) | 0 | Orchestrates multi-agent coding swarms and durable loops for OpenCode, Pi, and Grok on top of herdr-core (hc) or Rex pane backends with Beads task tracking. Runs built-in or composed YAML workflows across open, loop, and wave-swarm topologies with guarded verification gates. |
| [**trailboss-ai/trailboss**](https://github.com/trailboss-ai/trailboss) | 0 | Supervises coding-agent fleets across Claude Code, Codex, OpenCode, Pi, Gemini CLI, and Copilot CLI on Linux with live status, worktree tasks, teams, checkpoints, and session search. Integrates with Herdr via herdr-core (hc) and tracks token costs, subscription quotas, and PR delivery metrics. |

### Role-based agent teams and crew profiles

*58 projects. Multi-agent workflows and role-profile kits split tasks across planners, managers, workers, and reviewers.*

| Project | Stars | What it does |
|---|--:|---|
| [**Yeachan-Heo/oh-my-claudecode**](https://github.com/Yeachan-Heo/oh-my-claudecode) | 41,467 | Launches Claude Code team members in separate Herdr terminals and labels each terminal with its team ID. |
| [**zanuartri/herdr-rig**](https://github.com/zanuartri/herdr-rig) | 13 | Dispatches tickets to rig/T-n worktrees across repos, merging passing reviews via self-reports, idle watchers, and an optional desktop board. |
| [**MomoChenisMe/herdr-swarm-kit**](https://github.com/MomoChenisMe/herdr-swarm-kit) | 12 | Coordinates Claude Code, Codex and Antigravity on a shared Herdr board where mentions wake individual teammates. |
| [**suisya-systems/makiba**](https://github.com/suisya-systems/makiba) | 5 | Routes requests through one coordinator to interactive Claude Code sessions on herdr-core. |
| [**sodam-ai/SoDam-Herdr-Orchestration-Kit**](https://github.com/sodam-ai/SoDam-Herdr-Orchestration-Kit) | 5 | Generates role tables, role cards, and Windows Herdr tab plans via PowerShell sync with auto-backups, cross-PC bundles, and an optional panel. |
| [**rarce/herdr-crew**](https://github.com/rarce/herdr-crew) | 5 | Spawns schema-checked Herdr TUI tabs per role, scales via add/close, and tracks blockers on a .herdr/status.json board with optional worktrees. |
| [**luiscleto/opsimath**](https://github.com/luiscleto/opsimath) | 4 | Runs curriculum planning, tutoring and assessment in separate Herdr Core agent sessions. |
| [**GenaroSalomone/foreman**](https://github.com/GenaroSalomone/foreman) | 4 | Dispatches ~/brain briefs via hw from a read-only brainer to worktree executors with non-polling callbacks, secret guards, and a cockpit mod. |
| [**MattMakes/multi-herdr**](https://github.com/MattMakes/multi-herdr) | 3 | Runs teams from reusable profiles with an orchestrator coordinating workers through herdr-core. |
| [**priaculun/pi-setup**](https://github.com/priaculun/pi-setup) | 3 | Installs reusable Herdr templates for Pi planners, reviewers and workers across operating systems. |
| [**Taimoorkhan1122/herdr-crew**](https://github.com/Taimoorkhan1122/herdr-crew) | 3 | Coordinates role-based coding agent teams in Herdr app tabs using a Lead agent, a Manager agent, isolated Git worktrees, and a shared tsk board. Supports Claude Code, OpenCode, and Command Code with declarative agent profiles and review-gated workflows. |
| [**WeightForge/herdr-agent-org**](https://github.com/WeightForge/herdr-agent-org) | 3 | Runs a Python-CLI PM, reviewer, and worker loop in per-worker git worktrees, waking the PM on escalations and resuming teams via .ai/ state. |
| [**exolottl/herdr-setup**](https://github.com/exolottl/herdr-setup) | 2 | Launches role-based Herdr teams from project profiles and tracks draft pull requests. |
| [**alexzomai/lexa-flow**](https://github.com/alexzomai/lexa-flow) | 2 | Runs OpenSpec workers in separate worktrees with a model for each role. |
| [**Djave17/equipo-herdr**](https://github.com/Djave17/equipo-herdr) | 2 | Starts a Windows agent team with separate planning, coding and review roles. |
| [**kangmingxuan/gongyu**](https://github.com/kangmingxuan/gongyu) | 1 | Lets a lead agent delegate work to Herdr terminals running agents from different providers. |
| [**prosild/agent-kit**](https://github.com/prosild/agent-kit) | 1 | Separates design, independent review and implementation across Herdr agents with command limits. |
| [**anuress/nakama**](https://github.com/anuress/nakama) | 1 | Assigns each coding agent a separate worktree and Herdr tab. |
| [**HauntedSteel/herdr-claude-kit**](https://github.com/HauntedSteel/herdr-claude-kit) | 1 | Organizes Claude Code agents into leads, builders and reviewers with a review gate. |
| [**jeff-arn/herdr-templates**](https://github.com/jeff-arn/herdr-templates) | 1 | Supplies reusable hc templates that specify tasks and required completion evidence. |
| [**TheWham/myworkflow**](https://github.com/TheWham/myworkflow) | 1 | Queues Windows development tasks across four agent roles and checks worker reports. |
| [**YitaoXU/agent-co-work**](https://github.com/YitaoXU/agent-co-work) | 1 | Assigns named Herdr tabs to collaborators and records decisions in shared project files. |
| [**chen9z/yonder**](https://github.com/chen9z/yonder) | 1 | Launches named bots from Herdr templates with individual instructions and persistent memories. |
| [**matheusdgc/dux**](https://github.com/matheusdgc/dux) | 1 | Coordinates specialists in Herdr and switches models when usage limits run out. |
| [**blake-ai-slop/crewline**](https://github.com/blake-ai-slop/crewline) | 1 | Runs a planner, parallel Git-worktree workers, and a reviewer agent for Claude Code and Codex inside herdr-app and herdr-core (hc). Keeps shared project context in Git and targets Windows with experimental Linux and macOS support. |
| [**PeachGB/software-factory**](https://github.com/PeachGB/software-factory) | 0 | Routes Herdr work by role and switches Claude assignments to OpenCode when Claude becomes unavailable. |
| [**uraitakahito/roster**](https://github.com/uraitakahito/roster) | 0 | Arranges Claude Code teammates in Herdr and routes their messages through NATS JetStream. |
| [**ryanccj/rc-team**](https://github.com/ryanccj/rc-team) | 0 | Coordinates persistent managers and temporary development and QA agents across Herdr projects. |
| [**SKaDiZZ/skad-squad**](https://github.com/SKaDiZZ/skad-squad) | 0 | Runs Claude planning and review roles through Herdr Core on macOS in preview. |
| [**chindada/herdr**](https://github.com/chindada/herdr) | 0 | Provides team templates for a lead coordinating Codex and Claude Code in Herdr. |
| [**egonzalezca/herdr-layout**](https://github.com/egonzalezca/herdr-layout) | 0 | Arranges Claude Code terminals by role with shortcuts for directing the team. |
| [**graphyard/agent-team**](https://github.com/graphyard/agent-team) | 0 | Generates launch scripts for each team member and opens the lead terminal. |
| [**spilown/agent-template**](https://github.com/spilown/agent-template) | 0 | Supplies role templates for launching coding agents as herdr-core workers. |
| [**tyz-works/Crewvia**](https://github.com/tyz-works/Crewvia) | 0 | Coordinates Claude Code teams through an optional herdr-core terminal backend. |
| [**Iceberg-Engineering/herdr**](https://github.com/Iceberg-Engineering/herdr) | 0 | Creates project-specific agent teams for Claude Code and Copilot with a Herdr panel. |
| [**phni3j9a/hybrid-subagents**](https://github.com/phni3j9a/hybrid-subagents) | 0 | Assigns specialist agents different models and launches them in Herdr Core terminals. |
| [**cyclone-tw/herdr-swarm-kit-public**](https://github.com/cyclone-tw/herdr-swarm-kit-public) | 0 | Coordinates agents from different providers through a shared board per project. |
| [**IOES-Lab/agent-fleet**](https://github.com/IOES-Lab/agent-fleet) | 0 | Sets up Hermes to coordinate local and remote Codex and Claude workers. |
| [**karshinas/agent-workspace-kit**](https://github.com/karshinas/agent-workspace-kit) | 0 | Installs Herdr role templates and shared engineering skills for multi-agent projects. |
| [**yigitkonur/global-agent-config-2027**](https://github.com/yigitkonur/global-agent-config-2027) | 0 | Installs Herdr worker templates with individual model settings and shared delegation instructions. |
| [**AzureStackNerd/claude-skills**](https://github.com/AzureStackNerd/claude-skills) | 0 | Runs a Claude Code Scrum team in separate Herdr panes for development and review. |
| [**bcodernet/musterai**](https://github.com/bcodernet/musterai) | 0 | Launches specialized Claude Code teams sized for the task in Herdr. |
| [**felipph/herdr-devos-toolkit**](https://github.com/felipph/herdr-devos-toolkit) | 0 | Coordinates Scrum roles through Herdr Core with explicit handoffs between agents. |
| [**meabhisheksoni/herdr-case3-kit**](https://github.com/meabhisheksoni/herdr-case3-kit) | 0 | Configures Windows agent roles for Antigravity CLI orchestration through Herdr Core. |
| [**shadowbane/hc-crew**](https://github.com/shadowbane/hc-crew) | 0 | Splits work among advisers, builders and reviewers with a live crew dashboard. |
| [**ElsayedMMohammed/crewWorkflow**](https://github.com/ElsayedMMohammed/crewWorkflow) | 0 | Assigns Claude Code implementation and independent testing to separate Herdr workers. |
| [**irfancoder/agent-tools**](https://github.com/irfancoder/agent-tools) | 0 | Runs Claude Code team members in separate Herdr app terminals. |
| [**linux-xhyang/opcflow-skills**](https://github.com/linux-xhyang/opcflow-skills) | 0 | Installs a Herdr launcher with seven role templates for agent teams. |
| [**ohmygodjim/bigbrain**](https://github.com/ohmygodjim/bigbrain) | 0 | Connects Claude Code and Gemini sessions through Herdr with a shared terminal interface. |
| [**aissoda/artificialcode**](https://github.com/aissoda/artificialcode) | 0 | Sets up architect and debugger roles in Herdr for OpenCode projects. |
| [**kforcodeai/ai-trio**](https://github.com/kforcodeai/ai-trio) | 0 | Opens a planner, implementer and reviewer together in one Herdr tab. |
| [**silveiralsv/jidoka**](https://github.com/silveiralsv/jidoka) | 0 | Opens a Herdr space per ticket and assigns Claude agents to implementation and testing. |
| [**contursofran/contr-core**](https://github.com/contursofran/contr-core) | 0 | Runs planner, builder, and reviewer coding-agent teams on herdr-core with a Rust session feed helper, profile-driven orchestration CLI, and Claude Code plugin. Also embeds a web view for monitoring sessions from a phone. |
| [**followcat/backlot**](https://github.com/followcat/backlot) | 0 | Runs a multi-agent film-studio orchestrator over herdr-core (hc) and a forked hc-tui terminal client where producer, writer, director, and actor roles collaborate in separate worktrees. Tracks deliveries, checks, and reviews in a ledger while surfacing permission prompts in a Call Sheet. |
| [**RichardstGG/rw-herdr-workflow**](https://github.com/RichardstGG/rw-herdr-workflow) | 0 | Orchestrates a three-agent GitHub issue workflow in herdr-core terminals through a Claude Code plugin, keeping all state and logs outside the project repository. Claude plans, verifies, and opens draft pull requests while Antigravity or Codex implements in per-issue worktrees and Antigravity reviews each pull request. |
| [**gdtknight/herdr-agy-workflow**](https://github.com/gdtknight/herdr-agy-workflow) | 0 | Orchestrates a seven-tab Shift-Left engineering team over herdr-core (hc), the Herdr app, or Herdr TUI using Antigravity CLI (agy) across research, design, verification, coding, and parallel review roles. Streams live worker output, gates phases on automated review verdicts and human approval, and retries failed steps automatically. |
| [**k-dang/fleet**](https://github.com/k-dang/fleet) | 0 | Coordinates a hierarchy of Claude Code orchestrators and project leads over herdr-core (hc) templates to dispatch implement and investigate worker agents in git worktrees. Tracks task briefs, reviews pull requests or investigation reports, and ships a digest view. |
| [**smkamranqadri/herdr-brigade**](https://github.com/smkamranqadri/herdr-brigade) | 0 | Coordinates multi-project coding work in Herdr using a Coordinator agent, per-project Captain agents, and per-task worker agents on Claude Code, Codex, or Pi in isolated Git worktrees. Includes a live Brigade panel mod for the Herdr app and opens pull requests through gh. |

### Subagent spawning, routing and task delegation

*41 projects. Route tasks, spawn or mirror subagent panes, and return worker results to a parent coding session.*

| Project | Stars | What it does |
|---|--:|---|
| [**btspoony/mstar-harness**](https://github.com/btspoony/mstar-harness) | 75 | Launches parallel coding jobs in background Herdr terminals and waits for their results. |
| [**jhyunwoo/ccam**](https://github.com/jhyunwoo/ccam) | 13 | Starts Claude Code workers under different accounts in new Herdr terminals with the current project directory. |
| [**oglenyaboss/llstack**](https://github.com/oglenyaboss/llstack) | 13 | Delegates Pi tasks to Herdr workers and checks completion through scripted gates. |
| [**akiiwa-games/AgentCompass-Router**](https://github.com/akiiwa-games/AgentCompass-Router) | 9 | Routes coding tasks to Herdr Core alongside other agent hosts using subscription quotas. |
| [**sirkirby/routr**](https://github.com/sirkirby/routr) | 7 | Evaluates briefs with Jev, Clef, Ollama, or GPT-6 Luna to route five CLIs into Herdr panes, tabs, or headless git worktrees with hc/wait/check. |
| [**islee23520/agy-omo-plugins**](https://github.com/islee23520/agy-omo-plugins) | 5 | Starts Codex and Claude workers in Herdr child terminals from Antigravity. |
| [**sorrellabs/brgr**](https://github.com/sorrellabs/brgr) | 5 | Spawns eight worker CLIs from Codex or Claude Code in Herdr split-pane git worktrees, auto-answering prompts and sealing accept/reject reports. |
| [**arvkonstantin/herdr-codex-subagents**](https://github.com/arvkonstantin/herdr-codex-subagents) | 5 | Opens a temporary read-only Herdr pane for each parallel Codex subagent via hook scripts and closes each pane when its work finishes. |
| [**JQ-WCoding/devkit**](https://github.com/JQ-WCoding/devkit) | 4 | Splits parallel development tasks across Herdr sessions with separate Git worktrees for edits. |
| [**chhudson/bmad-lanes**](https://github.com/chhudson/bmad-lanes) | 4 | Opens each parallel BMAD workstream in a tab inside the selected Herdr space. |
| [**atakanttl/relay**](https://github.com/atakanttl/relay) | 2 | Launches persistent subagents in Herdr Core terminals and steers them from a terminal dashboard. |
| [**BadryansahBangsawan/agent-setup**](https://github.com/BadryansahBangsawan/agent-setup) | 2 | Launches omp or agy subagents in named Herdr panes and reports completion. |
| [**1999AZZAR/frea**](https://github.com/1999AZZAR/frea) | 2 | Delegates tasks through approved Herdr Core templates and prevents recursive agent launches. |
| [**matteobortolazzo/cenci**](https://github.com/matteobortolazzo/cenci) | 2 | Assigns tickets to available Herdr hosts and keeps later stages on the same checkout. |
| [**A-BigTree/multi-agent-task-bus**](https://github.com/A-BigTree/multi-agent-task-bus) | 1 | Routes published tasks between agents through a dedicated Herdr Core plugin. |
| [**akbxr/tego**](https://github.com/akbxr/tego) | 1 | Starts additional Tego sessions in Herdr tabs with optional isolated worktrees. |
| [**ELSKKR/yunstack**](https://github.com/ELSKKR/yunstack) | 1 | Dispatches Claude Code and Antigravity workers to separate terminals through hc. |
| [**mahirocoko/mahiro-skills**](https://github.com/mahirocoko/mahiro-skills) | 1 | Routes agent tasks to Herdr terminals in the caller’s project space. |
| [**yyx462/whitehartlane**](https://github.com/yyx462/whitehartlane) | 1 | Dispatches workers through hc with isolated worktrees and recorded decisions. |
| [**dexterbrylle/agent-swarm**](https://github.com/dexterbrylle/agent-swarm) | 1 | Dispatches parallel workers to Herdr terminals with a separate Git worktree each. |
| [**moonquddus/lookout**](https://github.com/moonquddus/lookout) | 1 | Mirrors Claude Code subagents and background shells via hooks into live herdr-core peek or tab panes showing prompts, tool calls, and replies. |
| [**alizdavoodi/pstack-hc**](https://github.com/alizdavoodi/pstack-hc) | 0 | Launches workers from pstack playbooks in separate Herdr Core terminals with a model for each role. |
| [**KerryHuang/plugharbor**](https://github.com/KerryHuang/plugharbor) | 0 | Adds dispatch rules that catch direct hc launches of coding agents before they bypass team settings. |
| [**cuzic/herdr-cocla**](https://github.com/cuzic/herdr-cocla) | 0 | Lets Codex delegate a bounded task to interactive Claude Code in Herdr Core. |
| [**juangrojas-pixel/multi-agent-router**](https://github.com/juangrojas-pixel/multi-agent-router) | 0 | Routes Claude Code tasks to live Herdr workers by model tier and available quota. |
| [**atinjin/herdr-task**](https://github.com/atinjin/herdr-task) | 0 | Delegates Claude Code tasks to separate branches for review and merging. |
| [**Bluefissure/OtterDev**](https://github.com/Bluefissure/OtterDev) | 0 | Launches inspectable OMP workers in child Herdr terminals from a Linux development profile. |
| [**mateo-di/herdr-spawn**](https://github.com/mateo-di/herdr-spawn) | 0 | Spawns Claude Code, Codex or OpenCode sessions in sibling Herdr panes. |
| [**gaop154/herdr-pilot**](https://github.com/gaop154/herdr-pilot) | 0 | Coordinates Pi and Antigravity across Herdr panes without adding project runtime files. |
| [**NdyGen/genealogy**](https://github.com/NdyGen/genealogy) | 0 | Runs parallel family history research tasks in separate Herdr terminals using GEDCOM records. |
| [**chalach49266/ck-agentic-framework**](https://github.com/chalach49266/ck-agentic-framework) | 0 | Dispatches coding agents into visible Herdr panes on Windows and macOS. |
| [**shubhmjain30/herdr-auto-tabs**](https://github.com/shubhmjain30/herdr-auto-tabs) | 0 | Opens background agents in visible Herdr tabs and splits panes automatically. |
| [**giangtv270304/jigkit**](https://github.com/giangtv270304/jigkit) | 0 | Dispatches Claude Code tasks to Herdr workers in separate Git worktrees. |
| [**ramtinJ95/claude-mods**](https://github.com/ramtinJ95/claude-mods) | 0 | Launches Herdr Core workers from Claude Code and returns results to the calling session. |
| [**ramtinJ95/agy-plugins**](https://github.com/ramtinJ95/agy-plugins) | 0 | Lets Antigravity delegate tasks to Pi and Claude Code in Herdr Core terminals. |
| [**decebal/chief-of-staff-v2**](https://github.com/decebal/chief-of-staff-v2) | 0 | Launches agents in named Herdr terminals where you can take over approvals. |
| [**TVTRayray/SpecFlow-Protocol-Kit**](https://github.com/TVTRayray/SpecFlow-Protocol-Kit) | 0 | Starts background agents from specifications and records their Herdr terminal addresses. |
| [**zlwu/skills**](https://github.com/zlwu/skills) | 0 | Delegates subtasks to coding agents in separate herdr-core terminals for independent review. |
| [**jy1655/tabcli**](https://github.com/jy1655/tabcli) | 0 | Launches Codex, Claude Code, Antigravity and Pi workers in visible Herdr terminals. |
| [**buurzx/hc-a**](https://github.com/buurzx/hc-a) | 0 | Provides an agent-friendly CLI wrapper over herdr-core (hc) that prints compact TOON status tables and delegates tasks to child agents with report-back lines. Supports Claude Code, Codex, OpenCode, Pi, and omp without polling. |
| [**yuriti/herdr-delegate**](https://github.com/yuriti/herdr-delegate) | 0 | Lets a Claude Code or Codex session in Herdr delegate subtasks to cheaper or faster helper sessions through hc-delegate, hc-tell, and a delegate skill. Enforces concurrency and model-rank limits, supports interactive question sessions, and logs helper token costs in a journal. |

### Peer messaging, mailboxes and context handoffs

*45 projects. Peer relays, durable mailboxes, and context bridges connect coding agents for messaging and session handovers.*

| Project | Stars | What it does |
|---|--:|---|
| [**nicobailon/pi-intercom**](https://github.com/nicobailon/pi-intercom) | 650 | Links Pi sessions via an IPC broker for 1:1 messaging, Pi history entries, turn auto-triggers, guided handovers, and Herdr pane launches. |
| [**imbo-dev/imbo**](https://github.com/imbo-dev/imbo) | 148 | Opens coding sessions in Herdr Core and connects agents through shared chat. |
| [**DevriesL/huddle**](https://github.com/DevriesL/huddle) | 103 | Connects agents in different Herdr projects so they can exchange questions and tasks. |
| [**junghan0611/entwurf**](https://github.com/junghan0611/entwurf) | 44 | Addresses tmux and Herdr sessions by garden id via entwurf_v2 with delivery receipts, reopening dormant siblings without sharing auth or tools. |
| [**alepar/herdr-threads**](https://github.com/alepar/herdr-threads) | 8 | Persists threads and seat IDs across harness switches and SSH hosts without a relay server, adding channels, ACK deadlines, and p0 idle wakes. |
| [**treemiddle/herdr-names-tree**](https://github.com/treemiddle/herdr-names-tree) | 5 | Finds Herdr agents by their custom pane names so teammates can address them in messages. |
| [**IAI-00-IAI/gentle-intercom**](https://github.com/IAI-00-IAI/gentle-intercom) | 4 | Connects agents across machines and matches replies to questions from Herdr panes. |
| [**CsHeng/agent-skills**](https://github.com/CsHeng/agent-skills) | 3 | Teaches agents to transfer ownership or request review across Herdr sessions. |
| [**timmo001/notes**](https://github.com/timmo001/notes) | 2 | Opens a project note in a new Herdr tab and sends it to the agent once ready. |
| [**quangdang46/herdr_cross_session_messaging**](https://github.com/quangdang46/herdr_cross_session_messaging) | 2 | Runs herdr-routerd and a per-project SQLite pool for peer discovery, 1:1 threads, backoff retries, dead-lettering, and herdr-pool inbox pulls. |
| [**pySilver/herdr-letters**](https://github.com/pySilver/herdr-letters) | 1 | Delivers messages between Claude Code and Codex in Herdr Core while keeping drafts in the input box intact. |
| [**vhallac/lopsided-skills**](https://github.com/vhallac/lopsided-skills) | 1 | Assigns mailbox identities to Herdr terminals so agents can exchange messages. |
| [**joelreymont/blackboard**](https://github.com/joelreymont/blackboard) | 1 | Delivers file-based messages to named Herdr agents on local or remote machines. |
| [**shentry/herdr-context-bridge**](https://github.com/shentry/herdr-context-bridge) | 1 | Transfers the active branch's effective Pi session context, including compaction summaries and native images, into another Pi, Claude Code, or Antigravity session inside the same Herdr workspace without LLM summarization. Ships as a Herdr app mod, Pi extension, and optional receiver hooks. |
| [**avery20024/herdr-async-message-relay**](https://github.com/avery20024/herdr-async-message-relay) | 1 | Queues messages between Herdr agents in SQLite and delivers each one when the recipient role is idle. Routes by stable role name and includes a terminal UI for message history. |
| [**JeremiahChurch/herd-msg**](https://github.com/JeremiahChurch/herd-msg) | 0 | Delivers messages between Herdr agent sessions through persistent mailboxes that also work across SSH connections. |
| [**progamesigner/maestro**](https://github.com/progamesigner/maestro) | 0 | Shares a task board among Herdr agents and delivers mentions when each recipient becomes available. |
| [**puddle-works/agent-exchange**](https://github.com/puddle-works/agent-exchange) | 0 | Records handoffs in Git and starts fresh Herdr workers to review them and record replies. |
| [**DylanLIiii/seatkit**](https://github.com/DylanLIiii/seatkit) | 0 | Sends coordination messages to named Herdr terminals with Seatkit’s configurable hc host adapter. |
| [**jshawnwang/herdr-moo**](https://github.com/jshawnwang/herdr-moo) | 0 | Sends direct messages between Herdr panes and lets agents claim tasks in shared space channels. |
| [**noxire-dev/yap**](https://github.com/noxire-dev/yap) | 0 | Exchanges messages between coding sessions and wakes idle Herdr agents to answer. |
| [**x9ggg/pat-mat**](https://github.com/x9ggg/pat-mat) | 0 | Lets agents exchange questions and hand off tasks across Herdr projects and sessions. |
| [**cuzic/herdr-handoff**](https://github.com/cuzic/herdr-handoff) | 0 | Writes a Claude Code handoff note and resumes work after clearing context. |
| [**gebeer/agy-handover**](https://github.com/gebeer/agy-handover) | 0 | Saves Antigravity handoffs near context limits and clears the Herdr session automatically. |
| [**bryannamd/mmCode**](https://github.com/bryannamd/mmCode) | 0 | Pairs agents with Codex and hands off sessions inside Herdr terminals. |
| [**a23444452/Agent-Relay-Hub**](https://github.com/a23444452/Agent-Relay-Hub) | 0 | Notifies local Herdr agents when cloud bots post in a shared chatroom. |
| [**HeinrichHartmann/agentcanvas**](https://github.com/HeinrichHartmann/agentcanvas) | 0 | Sends briefing board feedback to Copilot CLI in the originating Herdr pane. |
| [**ndemeshchenko/ccthingz**](https://github.com/ndemeshchenko/ccthingz) | 0 | Connects Claude Code and Codex for direct conversations across Herdr panes. |
| [**binaryversion/ai-agents-intercom**](https://github.com/binaryversion/ai-agents-intercom) | 0 | Routes messages between coding agents and collects open questions in a Herdr panel. |
| [**michaltomco/hc-handoffs**](https://github.com/michaltomco/hc-handoffs) | 0 | Validates handoff documents and tracks the receiving agent through Herdr and session transcripts. |
| [**trianglegrrl/coord**](https://github.com/trianglegrrl/coord) | 0 | Coordinates file claims and sends shared inbox messages to Herdr terminals. |
| [**maddygoround/tagteam**](https://github.com/maddygoround/tagteam) | 0 | Discovers running sessions and invites agents into shared conversations through mentions. |
| [**xQuantumCode42/herdr-communicate**](https://github.com/xQuantumCode42/herdr-communicate) | 0 | Passes messages between Codex tabs in the same local Herdr space. |
| [**wzacolemak/x-agent-bridge**](https://github.com/wzacolemak/x-agent-bridge) | 0 | Delivers messages between Pi sessions on different machines using hc send. |
| [**markdlabrecque/crew**](https://github.com/markdlabrecque/crew) | 0 | Connects Claude Code agents in separate Herdr terminals through a messaging daemon. |
| [**Purple-Girafa/antigravity-tools**](https://github.com/Purple-Girafa/antigravity-tools) | 0 | Alerts idle Herdr agents to incoming NATS messages without interrupting active work. |
| [**Yoonwoo-Ha/agent-skills**](https://github.com/Yoonwoo-Ha/agent-skills) | 0 | Coordinates handoffs and reviews between Ovis tabs addressed through herdr-core. |
| [**spoj/tiny-messages**](https://github.com/spoj/tiny-messages) | 0 | Gives each Herdr Core terminal a mailbox separate from terminal input. |
| [**alanchchen/skills**](https://github.com/alanchchen/skills) | 0 | Delivers file-based messages between Herdr agents without interrupting terminal input. |
| [**durandom/vega**](https://github.com/durandom/vega) | 0 | Exchanges messages between Claude Code, Codex and Pi agents across Herdr terminals. |
| [**pmarreck/llmsend**](https://github.com/pmarreck/llmsend) | 0 | Delivers Markdown handoffs between projects and nudges idle agents through herdr-core. |
| [**aaa913121/conclave-kit**](https://github.com/aaa913121/conclave-kit) | 0 | Starts handoffs in separate Herdr terminals that users can detach and rejoin. |
| [**Zeti-GD/Watugannado**](https://github.com/Zeti-GD/Watugannado) | 0 | Tracks whether a child agent acknowledged a task sent through hc. |
| [**mrsono0/gjc-herdr**](https://github.com/mrsono0/gjc-herdr) | 0 | Adds a Gajae Code (GJC) plugin for herdr-core (hc) terminals that provides /herdr-send prompt forwarding, /herdr-call local agent invocation, and file-based mailbox tools. Includes optional team-setup hooks for coordinating Claude Code, Antigravity CLI, and Codex panes. |
| [**Lu7h0r/herdr-mention**](https://github.com/Lu7h0r/herdr-mention) | 0 | Adds a Herdr app popup for @-mentioning panes in the current space or @@-mentioning agents across every space and machine. Inserts an hc send reference into your prompt or delivers a message directly to the target pane via hc. |

### Fleet monitoring dashboards and human-decision queues

*26 projects. Dashboards and attention queues that surface live agent states, blocked workers, and pending human decisions.*

| Project | Stars | What it does |
|---|--:|---|
| [**johannstark/claude-agents-hub**](https://github.com/johannstark/claude-agents-hub) | 59 | Tracks Herdr workers and Claude subagents together in a Claude Code sidebar. |
| [**execution-associates/throne**](https://github.com/execution-associates/throne) | 9 | Collects questions from herdr-core agents across machines so you can answer them together. |
| [**vib-z/faceplate**](https://github.com/vib-z/faceplate) | 2 | Lists blocked and failed Herdr Core terminals first and lets you confirm a reply before sending it. |
| [**doitian/hc-inbox**](https://github.com/doitian/hc-inbox) | 2 | Collects messages from agents and webhooks in a terminal inbox and routes replies back to each sender. |
| [**dbaggott/crook**](https://github.com/dbaggott/crook) | 1 | Collects agent decisions across machines in one queue you can answer from Herdr or a phone. |
| [**snj-adhikari/agent-dashboard**](https://github.com/snj-adhikari/agent-dashboard) | 1 | Lists live Herdr agents by host alongside their Git worktrees. |
| [**CuddlerAI/troupe**](https://github.com/CuddlerAI/troupe) | 1 | Displays live herdr-core terminals beside a task board with step-by-step dispatch replay. |
| [**zyrre/corgi**](https://github.com/zyrre/corgi) | 1 | Runs Git worktree supervisors for Claude Code and Codex with a Herdr sidebar card, Omarchy widget, context and plan usage, and click-to-merge. |
| [**kbhalerao/fovea**](https://github.com/kbhalerao/fovea) | 0 | Brings the Herdr session that needs attention into focus and queues the others around it. |
| [**pank85/AiHead-Orchestrator**](https://github.com/pank85/AiHead-Orchestrator) | 0 | Monitors multiple lead agents and their workers through a shared web or desktop dashboard for Herdr Core. |
| [**sternelee/ons**](https://github.com/sternelee/ons) | 0 | Collects Claude Code and Codex sessions in a keyboard-driven inbox that reads and controls Herdr terminals. |
| [**The-Dave-Stack/kraal-platform**](https://github.com/The-Dave-Stack/kraal-platform) | 0 | Checks remote Herdr Core nodes and reports agent activity across virtual machines. |
| [**cwdx/commandr**](https://github.com/cwdx/commandr) | 0 | Highlights agents needing input and tracks changes since your last terminal visit. |
| [**mbuchoff/overlord-board**](https://github.com/mbuchoff/overlord-board) | 0 | Groups agents by tab on a local dashboard with messaging and scheduling. |
| [**pavlo-petrychenko/orch**](https://github.com/pavlo-petrychenko/orch) | 0 | Monitors Claude Code coordinators and flags stopped workers across Git worktrees. |
| [**alexisbrouillette/claude-skills**](https://github.com/alexisbrouillette/claude-skills) | 0 | Tracks remote Slurm jobs and Herdr terminals on shared task progress cards. |
| [**inari111/hcq**](https://github.com/inari111/hcq) | 0 | Queues questions from lead agents and returns your terminal answers through hc. |
| [**reta-ygs/herdr-work-tree**](https://github.com/reta-ygs/herdr-work-tree) | 0 | Maps dependencies between Herdr Core sessions and resumes stalled work from one board. |
| [**nikordaris/docket**](https://github.com/nikordaris/docket) | 0 | Queues pull requests for review with a dedicated Claude Code session per item. |
| [**ohyeh/tmux-agent-tools**](https://github.com/ohyeh/tmux-agent-tools) | 0 | Lists Herdr workers across machines and sends instructions to the caller’s agents. |
| [**orlenko/skills**](https://github.com/orlenko/skills) | 0 | Monitors Claude and Codex sessions through native Herdr terminals on a shared dashboard. |
| [**falcaopetri/plate**](https://github.com/falcaopetri/plate) | 0 | Routes incoming agent sessions to workstreams based on their Herdr space. |
| [**IdahoEv/Fovea**](https://github.com/IdahoEv/Fovea) | 0 | Collects agent activity across Herdr machines and marks unreachable hosts’ data as stale. |
| [**brettinternet/watch**](https://github.com/brettinternet/watch) | 0 | Monitors local Herdr sessions through socket snapshots and read-only terminal views. |
| [**orascope/herdr-tower**](https://github.com/orascope/herdr-tower) | 0 | Groups Claude Code, Codex, Gemini, and opencode sessions by machine, workspace, tab, and pane in Herdr TUI with a resizable output preview. |
| [**timjonez/herd-orchestrator-cli**](https://github.com/timjonez/herd-orchestrator-cli) | 0 | Watches Herdr TUI and hc Claude Code sessions without an LLM, queues decisions in queue.json for ack/dismiss, and sends desktop or Herdr toasts. |

### Task pipelines, code review and approval gates

*18 projects. Run structured coding pipelines, cross-model reviews, and approval gates that guide tasks from spec to pull request.*

| Project | Stars | What it does |
|---|--:|---|
| [**romiluz13/mifal**](https://github.com/romiluz13/mifal) | 49 | Installs 39 phase skills across Claude Code, Codex, Droid, Pi, and OpenCode with brief and receipt validation and a Herdr socket lead loop. |
| [**odarino/haren**](https://github.com/odarino/haren) | 13 | Opens workflow executors in new tabs within the current Herdr space. |
| [**robi42/factory**](https://github.com/robi42/factory) | 5 | Pairs Claude Code planning and building with Codex in Herdr TUI panes, enforcing dual approval, Beads tasks, and test and branch guardrails. |
| [**la-fabrique-ai/runtime**](https://github.com/la-fabrique-ai/runtime) | 3 | Manages isolated Claude Code workers in Incus containers from the Herdr desktop app. |
| [**alzahrani-khalid/tickmarkr**](https://github.com/alzahrani-khalid/tickmarkr) | 2 | Runs each development task in a separate Herdr tab with visible workers. |
| [**henemm/agent-os-openspec**](https://github.com/henemm/agent-os-openspec) | 1 | Routes spec approvals from a lead Herdr session to waiting Claude Code workers through hc send. |
| [**FBisca/agent-runtime**](https://github.com/FBisca/agent-runtime) | 1 | Coordinates agents from issue assignment through pull request creation using herdr-core. |
| [**bmox0/runweld**](https://github.com/bmox0/runweld) | 1 | Starts herdr-core on demand to run autonomous development pipelines. |
| [**schemaitat/herdr-aven-plugin**](https://github.com/schemaitat/herdr-aven-plugin) | 1 | Dispatches Aven tasks to OpenCode agents in Git worktrees through herdr-core and supervises them from your terminal. Adds optional Herdr app mods with a task panel and a kanban board. |
| [**andrearaponi/walden-agentic-factory**](https://github.com/andrearaponi/walden-agentic-factory) | 0 | Guides a Herdr team from Walden specifications to tested pull requests through a reusable agent skill. |
| [**THL-AI/herdr-pipeflows**](https://github.com/THL-AI/herdr-pipeflows) | 0 | Runs agent pipelines with branching steps and pauses for human decisions in Herdr. |
| [**yood2/ystack**](https://github.com/yood2/ystack) | 0 | Runs engineering workflows in labeled Herdr terminals and tracks blocked child agents. |
| [**craigeous/loom**](https://github.com/craigeous/loom) | 0 | Routes development roles to Herdr terminals for specification-driven builds and independent evaluation. |
| [**pkeenan87/claude-shepherd**](https://github.com/pkeenan87/claude-shepherd) | 0 | Turns approved plans into Claude Code tickets and records one commit per ticket. |
| [**d-molnar/gate**](https://github.com/d-molnar/gate) | 0 | Queues commands for human approval and returns results through hc send. |
| [**MrHDOLEK/spec-flow**](https://github.com/MrHDOLEK/spec-flow) | 0 | Runs specification workflows in Herdr Core using a dedicated spec-run template. |
| [**thaodangspace/argos**](https://github.com/thaodangspace/argos) | 0 | Dispatches workflow steps to herdr-core workers for live inspection by teammates. |
| [**manuelstolze/nautilus-bridge**](https://github.com/manuelstolze/nautilus-bridge) | 0 | Sends approved implementation plans to a single agent in a separate Herdr worktree. |

### Automated review and verification pipelines

*48 projects. Pipelines for reviewing code, running checks and verifying changes before approval.*

| Project | Stars | What it does |
|---|--:|---|
| [**aimpact-inc/repo-harness**](https://github.com/aimpact-inc/repo-harness) | 437 | Coordinates Claude Code, Codex, and Pi via herdr-core (hc) using CodeGraph context, typed guard hooks, and PR acceptance checks. |
| [**volekerb/hivemill**](https://github.com/volekerb/hivemill) | 58 | Runs Claude Code tasks in persistent Herdr terminals and checks results before merging. |
| [**craicoverflow/herdr-spec-kit**](https://github.com/craicoverflow/herdr-spec-kit) | 15 | Dispatches planned tasks to Herdr Core agents in dependency order and retries failed checks in the same session. |
| [**captjt/rex-reviewer**](https://github.com/captjt/rex-reviewer) | 15 | Runs parallel blind Codex and Claude Code PR reviews in worktrees on herdr-core or Rex, plus a checker agent and macOS menu bar queue. |
| [**olafsulich/0xagent**](https://github.com/olafsulich/0xagent) | 9 | Runs planning, implementation and verification through Pi or Claude Code on Herdr Core. |
| [**kovarit/caliper**](https://github.com/kovarit/caliper) | 6 | Sends changes to independent Herdr reviewers and checks that documentation stays in sync before release. |
| [**Bragaman/control-workflow**](https://github.com/Bragaman/control-workflow) | 4 | Runs parallel Codex tasks in isolated worktrees and tracks review decisions through Herdr terminals. |
| [**MrErov/poseidon-agent**](https://github.com/MrErov/poseidon-agent) | 3 | Runs development tasks through hc and requires an independent specification review before test-driven coding begins. |
| [**jongsangkuun/herdr-agent-kit**](https://github.com/jongsangkuun/herdr-agent-kit) | 3 | Routes Claude Code pull requests to Codex for review in another Herdr pane. |
| [**froogle/review-fox**](https://github.com/froogle/review-fox) | 3 | Runs Claude pull request reviewers in separate Herdr terminals you can join. |
| [**DanielFGray/foreman**](https://github.com/DanielFGray/foreman) | 2 | Routes backlog tasks through user-drawn block pipelines with on/ask/off gates, model-ladder Reviewer escalation, and a Herdr app pane. |
| [**Gn0m0-dei/the-forgerdr**](https://github.com/Gn0m0-dei/the-forgerdr) | 2 | Provides a Claude Code workflow plugin and Herdr app layout, theme, and mod for spec-to-plan-to-build development across isolated git worktrees and Herdr tabs. Coordinates design approvals, PR reviews, memory via engram, and persistent terminal sessions through herdr-core (hc). |
| [**wangsoft/drover**](https://github.com/wangsoft/drover) | 1 | Runs builders in separate Git worktrees through Herdr Core and assigns reviewers from another model family to check each change. |
| [**Niklaus9527/DeltaSquad**](https://github.com/Niklaus9527/DeltaSquad) | 1 | Runs a team of agents in persistent hc sessions to implement and review a plan you approve. |
| [**pjhpeter/team-up**](https://github.com/pjhpeter/team-up) | 1 | Routes GitLab requirements through role assignments and four delivery checks. |
| [**hanpei/agent-corral**](https://github.com/hanpei/agent-corral) | 1 | Isolates Herdr workers in Git worktrees and checks their deliverables. |
| [**thinkseek/spawn**](https://github.com/thinkseek/spawn) | 1 | Keeps agent terminals running through verification loop restarts with an independent herdr-core service. |
| [**venabots/autoreview**](https://github.com/venabots/autoreview) | 1 | Opens a pull request review session over the active Herdr tab. |
| [**DoctorMarshall/job-search-kit**](https://github.com/DoctorMarshall/job-search-kit) | 1 | Launches a Herdr agent to tailor résumés across job postings before review. |
| [**JuseongJee/review-driven-ai-workflow-lite**](https://github.com/JuseongJee/review-driven-ai-workflow-lite) | 0 | Hands review tasks to agents in Herdr Core terminals and checks whether they received the instructions. |
| [**AlxBiermann/fctry**](https://github.com/AlxBiermann/fctry) | 0 | Runs coding agents in Herdr terminals through a local daemon that manages Git work and review gates. |
| [**jasonrr/forge**](https://github.com/jasonrr/forge) | 0 | Runs agents in Herdr terminals to implement plans in separate worktrees and review changes before opening pull requests. |
| [**subseo/herdr-factory**](https://github.com/subseo/herdr-factory) | 0 | Runs parallel Claude Code jobs in separate Git worktrees with Herdr agents handling implementation and review. |
| [**adrianhrinko/foundry**](https://github.com/adrianhrinko/foundry) | 0 | Gives each feature a Herdr space and Git worktree where Claude agents build, test and review changes. |
| [**memorysaver/bungo**](https://github.com/memorysaver/bungo) | 0 | Runs writing agents through Herdr Core and checks drafts against step-specific rules. |
| [**shield007/agent_bond**](https://github.com/shield007/agent_bond) | 0 | Assigns planning, implementation, blind testing and review to separate Herdr Core agents. |
| [**dzag/herdr-core-openspec-runner**](https://github.com/dzag/herdr-core-openspec-runner) | 0 | Runs Pi agents in Herdr terminals to implement and review OpenSpec tasks. |
| [**wosonday/agmag-harnessing**](https://github.com/wosonday/agmag-harnessing) | 0 | Checks parallel agents’ worktrees before starting code reviews on Windows and WSL. |
| [**orsmile/agent-adversarial-review**](https://github.com/orsmile/agent-adversarial-review) | 0 | Keeps one reviewer in a visible Herdr terminal across multiple review rounds. |
| [**taison-hwang/taison-guideline**](https://github.com/taison-hwang/taison-guideline) | 0 | Coordinates planning, implementation, verification and merging across Claude Code and Codex sessions. |
| [**shubhmjain30/dev-forge**](https://github.com/shubhmjain30/dev-forge) | 0 | Splits Herdr panes by development stage for parallel builds and independent reviews. |
| [**huajar/huajar-stack**](https://github.com/huajar/huajar-stack) | 0 | Dispatches parallel Claude Code workers in Herdr and checks their results. |
| [**saculo/orqestrai**](https://github.com/saculo/orqestrai) | 0 | Runs tasks through planning, implementation and verification with human checkpoints in Herdr Core. |
| [**xKhronoz/HerdTeam**](https://github.com/xKhronoz/HerdTeam) | 0 | Pairs Codex and Antigravity across isolated worktrees for automated checks and cross-provider review. |
| [**Nikospy/caissa**](https://github.com/Nikospy/caissa) | 0 | Assigns isolated worktrees to agents and checks each commit with an independent reviewer. |
| [**smektor/orchiestra**](https://github.com/smektor/orchiestra) | 0 | Runs planning, implementation and review in labeled Herdr sessions with saved progress. |
| [**TiPunchLabs/agent-workflow**](https://github.com/TiPunchLabs/agent-workflow) | 0 | Pairs a Claude Code lead with a Codex reviewer for tracked Herdr missions. |
| [**OpenHATOS/hatbot**](https://github.com/OpenHATOS/hatbot) | 0 | Reviews GitHub pull requests through separate Claude Code stages in Herdr Core terminals. |
| [**mvdbeek/babysit-pr**](https://github.com/mvdbeek/babysit-pr) | 0 | Resumes agent conversations in Herdr terminals when pull request checks need repairs. |
| [**irootkernel/aquarium**](https://github.com/irootkernel/aquarium) | 0 | Starts a dedicated Herdr reviewer for staged changes, commits or revision ranges. |
| [**amoniacou/amoniac-agent-cli**](https://github.com/amoniacou/amoniac-agent-cli) | 0 | Connects Amoniac review commands to Herdr Core through the active terminal socket. |
| [**Charg/rotor**](https://github.com/Charg/rotor) | 0 | Assigns board jobs to Herdr agents and checks results before merging pull requests. |
| [**SilentFlower/flower-trellis**](https://github.com/SilentFlower/flower-trellis) | 0 | Runs Claude and Codex reviews in persistent Herdr terminals you can attach to. |
| [**irootkernel/mulgae**](https://github.com/irootkernel/mulgae) | 0 | Runs independent ZCode and Grok reviews in isolated herdr-core terminals. |
| [**yoga7572/murcott-workbench**](https://github.com/yoga7572/murcott-workbench) | 0 | Runs separate implementation and review agents against the same commit in Herdr terminals. |
| [**amoniacou/agent-skills**](https://github.com/amoniacou/agent-skills) | 0 | Provides a Claude Code and Codex plugin whose /amoniac:review workflow runs multi-round diff and plan debates between Claude and Codex in herdr-core panes. Also includes session-spawning, planning, and Go or Helm skills alongside PreToolUse guard hooks. |
| [**laboberken/cross-review**](https://github.com/laboberken/cross-review) | 0 | Runs cross-model adversarial code reviews across Claude Code, Codex, and OpenCode in parallel herdr-core panes within one tab. Dispatches independent reviewers with bundled hc templates, rules on P0-P3 findings, and re-reviews fixes. |
| [**ZanzyTHEbar/ocq**](https://github.com/ZanzyTHEbar/ocq) | 0 | Runs a local-first SQLite execution queue and project control plane on Linux for idempotent commands, OpenCode agent jobs in Workmux worktrees, and an optional Herdr app panel. Separates execution, validation, review, and integration lanes under admission limits and explicit user confirmation. |

### Issue, PR and tracker-driven agent launchers

*27 projects. Issue browsers, PR managers, and poll daemons that launch coding agents in Git worktrees from GitHub, Linear, or trackers.*

| Project | Stars | What it does |
|---|--:|---|
| [**mrolafsson/herdr-linear**](https://github.com/mrolafsson/herdr-linear) | 12 | Lists Linear issues by workflow status in Go; one key assigns you, sets In Progress, creates an origin/main worktree, and prompts Claude Code. |
| [**mrolafsson/herdr-github**](https://github.com/mrolafsson/herdr-github) | 8 | Manages GitHub PRs in Go across Mine/Review/repo tabs, toggling draft/ready, updating/merging, and running Claude Code in PR or fork worktrees. |
| [**anubhavshrimal/open-loops**](https://github.com/anubhavshrimal/open-loops) | 3 | Launches agents from tracker tasks in separate worktrees and coordinates pull request reviews. |
| [**tomoasleep/herdr-symphony**](https://github.com/tomoasleep/herdr-symphony) | 3 | Polls GitHub Projects, file, or schedule trackers in a headless TypeScript daemon, running OpenCode or Claude Code in per-issue gwq worktrees. |
| [**dothackerman/saxby-flow**](https://github.com/dothackerman/saxby-flow) | 2 | Takes a planned GitHub issue through a resumable Herdr workflow to a pull request ready for review. |
| [**cameronsjo/forgectl**](https://github.com/cameronsjo/forgectl) | 1 | Starts pull request reviews in Herdr Core terminals from a remote Mac workbench. |
| [**DharanBro/dharanbro-factory**](https://github.com/DharanBro/dharanbro-factory) | 1 | Turns Jira tasks into draft pull requests using workers launched through hc. |
| [**ScottRBK/factory**](https://github.com/ScottRBK/factory) | 1 | Watches GitHub issues and dispatches workers through an optional herdr-core runtime. |
| [**galpin/fx**](https://github.com/galpin/fx) | 1 | Starts and watches Herdr workers that turn GitHub issues into pull requests. |
| [**juanakajuan/dispatch**](https://github.com/juanakajuan/dispatch) | 1 | Tracks GitHub issues/PRs & sessions in a Rust TUI, running Claude, Codex, OpenCode, Antigravity, or Pi in .claude/worktrees/ via Herdr or tmux. |
| [**aceHubert/herdr-plane**](https://github.com/aceHubert/herdr-plane) | 0 | Launches Herdr agents for Plane tickets marked agent-ready and coordinates GitLab work. |
| [**robertbenjamin/lasso**](https://github.com/robertbenjamin/lasso) | 0 | Starts Claude Code in a dedicated worktree when you paste a ticket. |
| [**skipestro/skipestro**](https://github.com/skipestro/skipestro) | 0 | Dispatches GitHub and Forgejo issues to agents in isolated Herdr worktrees. |
| [**gonarguello/relay**](https://github.com/gonarguello/relay) | 0 | Coordinates ticket implementation on remote worktrees through review and pull request creation. |
| [**janek-moon/planter**](https://github.com/janek-moon/planter) | 0 | Launches planners, workers and reviewers in worktrees named after Jira or Linear issues. |
| [**sadex11/kaneo-agent-bridge**](https://github.com/sadex11/kaneo-agent-bridge) | 0 | Launches a Herdr agent when a Kaneo card enters the agent queue. |
| [**curtis741/herdr-project-orchestration**](https://github.com/curtis741/herdr-project-orchestration) | 0 | Assigns tickets to workers in separate worktrees from a Herdr Projects panel. |
| [**eff3ct0/karakuri**](https://github.com/eff3ct0/karakuri) | 0 | Claims ready tickets and launches a role-specific Herdr Core agent for each. |
| [**unaisdev/OpoKanbanTools**](https://github.com/unaisdev/OpoKanbanTools) | 0 | Opens a KanbanFlow task’s branch in the Herdr desktop app from Chrome. |
| [**kevinypfan/agent-skills-template**](https://github.com/kevinypfan/agent-skills-template) | 0 | Splits issues by file overlap and launches separate Herdr sessions for parallel work. |
| [**temet-ai/temet-work**](https://github.com/temet-ai/temet-work) | 0 | Coordinates ticket work across Herdr agents using GitHub, GitLab and Jira. |
| [**Soochol/baton**](https://github.com/Soochol/baton) | 0 | Starts Herdr workers from GitHub issues and resumes them when reviewers respond. |
| [**romeuborges19/mr-fixer**](https://github.com/romeuborges19/mr-fixer) | 0 | Routes GitLab review comments to fixer agents for branches open in Herdr. |
| [**nicoleman0/simurgh**](https://github.com/nicoleman0/simurgh) | 0 | Guides Herdr agents through resumable batches of Linear issues and pull requests. |
| [**jadfeitrouni/skills**](https://github.com/jadfeitrouni/skills) | 0 | Manages ticket-specific agent sessions through the Herdr CLI, from launch to shutdown. |
| [**elboletaire/octopilot**](https://github.com/elboletaire/octopilot) | 0 | Polls GitHub issues and pull requests, spawns Claude Code workers in isolated git worktrees inside Herdr TUI or Herdr app spaces, and runs review-fix loops until merge. Ships a Rich terminal dashboard, Claude plugin, Herdr TUI plugin, and three Herdr app mods. |
| [**alexjmiller5/agent-dispatch**](https://github.com/alexjmiller5/agent-dispatch) | 0 | Launches Claude Code and Codex sessions in herdr-core (hc) or Herdr TUI tabs whenever Soma task rows are marked for dispatch or reach an opt-in due schedule. Long-polls the Soma hub from launchd on macOS and updates task status and notes as sessions start or fail. |

### Kanban and shared task boards for agents

*14 projects. Shared Kanban boards and mission ledgers track agent claims, dependencies, progress, and blocked work.*

| Project | Stars | What it does |
|---|--:|---|
| [**jugyo/loophub**](https://github.com/jugyo/loophub) | 5 | Launches agents from LoopHub workflows and tracks their Herdr terminals alongside team tasks. |
| [**brandonadavis/mdello**](https://github.com/brandonadavis/mdello) | 5 | Matches Markdown Kanban sessions to Herdr terminals using agent-reported IDs. |
| [**matteobortolazzo/lazyboards**](https://github.com/matteobortolazzo/lazyboards) | 1 | Finds the Herdr agent working on a selected GitHub issue card. |
| [**jellespijker/herdr-kanban**](https://github.com/jellespijker/herdr-kanban) | 1 | Runs GitHub Projects v2 Kanban in a Herdr GPUI mod and TUI with per-ticket Git worktrees, dependency waves, and file-overlap alerts. |
| [**ezops-br/ace-dev**](https://github.com/ezops-br/ace-dev) | 0 | Assigns board cards to coding agents and lets you attach to each run through Herdr Core. |
| [**thilob97/heddle**](https://github.com/thilob97/heddle) | 0 | Tracks local tickets in SQLite and sends implementation and review work to Herdr agents for human acceptance. |
| [**CodeForBreakfast/boatyard**](https://github.com/CodeForBreakfast/boatyard) | 0 | Coordinates Claude Code workers through a shared backlog and custom pane headers. |
| [**manatomic/md-tasks-releases**](https://github.com/manatomic/md-tasks-releases) | 0 | Links Markdown tasks to running agents and sends notes from the browser into Herdr. |
| [**Gradrien/cairn**](https://github.com/Gradrien/cairn) | 0 | Tracks ticket phases, supporting evidence and pending decisions beside Herdr agents. |
| [**rblalock/tui-bridge**](https://github.com/rblalock/tui-bridge) | 0 | Tracks Herdr agent activity across machines alongside a shared coordination board. |
| [**carlotran4/kanbi**](https://github.com/carlotran4/kanbi) | 0 | Organizes coding sessions on keyboard-driven ticket boards with an optional Herdr Core backend. |
| [**IndieMiao/cardigan**](https://github.com/IndieMiao/cardigan) | 0 | Routes task cards to Herdr agents and tracks their progress on a shared timeline. |
| [**GumbyEnder/herdr-devboards**](https://github.com/GumbyEnder/herdr-devboards) | 0 | Connects Dev Boards to a five-lane curses Herdr pane, dispatching briefs to idle panes and claiming, delivering, or escalating missions. |
| [**calvinp0/herdr-htask**](https://github.com/calvinp0/herdr-htask) | 0 | Shows a Herdr side panel of what coding agents have done, are doing, and have blocked, from a shared SQLite task store. Agents add tasks with the htask command. |

### Scheduled routines, prompt queues and event triggers

*20 projects. Schedulers, heartbeats, workflow runners, and event watchers that launch or prompt Herdr agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**DnzzL/herdr-automations**](https://github.com/DnzzL/herdr-automations) | 60 | Schedules YAML cron prompts for Claude, Codex, and opencode in fresh git worktrees with per-task models, wake catch-up, and overlap skipping. |
| [**bon5co/bermuda**](https://github.com/bon5co/bermuda) | 13 | Runs Claude Code cron jobs and multi-step flows in Herdr splits with overwatch retries, leased resource claims, and human-input parking. |
| [**mikedclarke/herdr-shepherd**](https://github.com/mikedclarke/herdr-shepherd) | 8 | Executes cron routines, working-hours heartbeats, and timed headless scripts, opening agent runs in workspace tabs with native state detection. |
| [**kimsuhan/herdr-scheduler**](https://github.com/kimsuhan/herdr-scheduler) | 5 | Adds an in-app JS mod for recurring prompts and polling watchers, running agents in peeks, tabs, or hc worktrees with a timeline and history. |
| [**swalha1999/lazycron**](https://github.com/swalha1999/lazycron) | 3 | Runs scheduled cron jobs in Herdr Core terminals you can revisit. |
| [**cantona/herdr-triggers**](https://github.com/cantona/herdr-triggers) | 3 | Polls TUI panes and app terminals every 200 ms with triggers.toml regex rules, firing send_text, notify, run, coprocess, or tab_mark actions. |
| [**salmonumbrella/herdr-kata**](https://github.com/salmonumbrella/herdr-kata) | 2 | Runs Kata cron jobs and workflows as agents and commands on herdr-core and reports each run back to Kata. Works as a headless worker with no UI of its own. |
| [**rhemvi/hcr**](https://github.com/rhemvi/hcr) | 1 | Runs Taskfile jobs in persistent Herdr terminals after checking dependency readiness. |
| [**Wormav/herdr-queue**](https://github.com/Wormav/herdr-queue) | 1 | Lets you draft, reorder and queue prompts in a dedicated terminal panel beside an agent in Herdr TUI, then send the one you want. |
| [**myxaluch/herdr-agent-watch**](https://github.com/myxaluch/herdr-agent-watch) | 1 | Polls user-defined shell rules from a Herdr app mod and starts Claude Code or Codex agents in isolated Git worktrees when events occur. Ships with GitHub pull-request rules for requested reviews, PR comments, merges, and conflicts, displaying active runs in a bottom strip. |
| [**msassak/herdr-cron**](https://github.com/msassak/herdr-cron) | 0 | Schedules recurring jobs through Herdr Core and sends messages to agents without using system cron. |
| [**finnzio/codex-bg**](https://github.com/finnzio/codex-bg) | 0 | Streams background Codex logs into Herdr terminals that close when tasks finish. |
| [**zxbdzh/agent-guard**](https://github.com/zxbdzh/agent-guard) | 0 | Groups Windows tasks by Herdr terminal identity and queues them according to system load. |
| [**exocognition-labs/carryon**](https://github.com/exocognition-labs/carryon) | 0 | Launches background agents in persistent Herdr sessions during repository setup. |
| [**adaex/cron-up**](https://github.com/adaex/cron-up) | 0 | Gives each scheduled Claude Code task a separate Herdr session for follow-up questions. |
| [**jijia-Huang/HerdrScheduler**](https://github.com/jijia-Huang/HerdrScheduler) | 0 | Delivers scheduled work orders to Claude Code panes and reopens missing panes. |
| [**yousung/herdr-extender**](https://github.com/yousung/herdr-extender) | 0 | Schedules coding bots across projects and organizes their spaces into folders. |
| [**scastanoh21/puffkip**](https://github.com/scastanoh21/puffkip) | 0 | Queues memory-intensive Herdr Core agent launches according to available host resources. |
| [**rianvdm/herdr-scheduled-jobs**](https://github.com/rianvdm/herdr-scheduled-jobs) | 0 | Schedules unattended recurring Claude Code runs on macOS via launchd from a Claude Code skill, sending clickable completion notifications or optional Postmark emails. Includes an optional Schedules tab mod for the Herdr app with next-run, pause, log, and run-now controls. |
| [**tiagokriok/herdr-triggers**](https://github.com/tiagokriok/herdr-triggers) | 0 | Schedules cron, one-off, and webhook triggers that open new Herdr spaces or workspaces running Claude Code, Codex, Pi, or OpenCode. Ships as a Go background service with a TUI editor, agent skill, and Herdr app panel. |

### Pi subagents and Herdr control extensions

*49 projects. Pi extensions that spawn subagents in Herdr panes or terminals and expose pane, terminal, or worktree controls.*

| Project | Stars | What it does |
|---|--:|---|
| [**giuseppecrj/pi-herdr-agents**](https://github.com/giuseppecrj/pi-herdr-agents) | 89 | Runs parallel Pi subagents in legacy Herdr panes or Herdr Core terminals with a live turn widget, single-turn interrupt, and /worktree handoff. |
| [**lmn451/pi-subagentura**](https://github.com/lmn451/pi-subagentura) | 30 | Runs Pi subagents in Herdr Core terminals so you can attach to individual workers. |
| [**July24/pier**](https://github.com/July24/pier) | 10 | Adds todo_write, subagent, terminal, and ask_user_question plus /todos to Pi, using herdr-core terminal.run and pipe-channel sockets. |
| [**humblemuzzu/muzzpi**](https://github.com/humblemuzzu/muzzpi) | 7 | Adds Pi session status and matching keyboard shortcuts to Herdr on macOS. |
| [**jwu/pi-herdr-agents**](https://github.com/jwu/pi-herdr-agents) | 6 | Launches interactive Pi subagents in Herdr terminals and exchanges messages with them. |
| [**alexshpunt/pi-agent-teleport**](https://github.com/alexshpunt/pi-agent-teleport) | 5 | Updates the working directory Herdr displays when Pi moves between worktrees. |
| [**kslamph/pi-status-footer**](https://github.com/kslamph/pi-status-footer) | 4 | Displays the active herdr-core terminal ID beside Git information in Pi. |
| [**jarcur1/omp-mission-control**](https://github.com/jarcur1/omp-mission-control) | 4 | Selects live OMP terminals in Herdr and opens their session traces. |
| [**crstian19/pi-crstian**](https://github.com/crstian19/pi-crstian) | 2 | Gives Pi workers a time limit and sends their final report to the parent Herdr terminal. |
| [**oddlama/pi-herdr-subagents**](https://github.com/oddlama/pi-herdr-subagents) | 2 | Runs Pi subagents in Herdr terminals and wakes the parent when a worker needs attention. |
| [**jszaday/pi-pelegate**](https://github.com/jszaday/pi-pelegate) | 2 | Lets Pi agents delegate tasks and exchange messages through Herdr Core. |
| [**felixzsh/piher**](https://github.com/felixzsh/piher) | 2 | Gives Pi tools to start subagents and control Herdr Core terminals. |
| [**keitheis/pi-extensions**](https://github.com/keitheis/pi-extensions) | 2 | Assigns tasks to Pi workers in Herdr and preserves their reports across restarts. |
| [**divpression/omp-agent-config**](https://github.com/divpression/omp-agent-config) | 1 | Teaches Oh My Pi to launch background workers and manage their terminals through Herdr Core. |
| [**spoj/pi-tiny-monitor-sub**](https://github.com/spoj/pi-tiny-monitor-sub) | 1 | Links interactive Pi workers to parent sessions for messaging and follow-up tasks. |
| [**therealm-tech/fil-pi**](https://github.com/therealm-tech/fil-pi) | 1 | Registers Pi sessions running in Herdr Core with fil and records their pull requests. |
| [**lukasjsk/pi-agent**](https://github.com/lukasjsk/pi-agent) | 1 | Mirrors Pi child runs in Herdr panes and flags agents waiting for input. |
| [**AntiD2ta/pi-extensions**](https://github.com/AntiD2ta/pi-extensions) | 0 | Launches background Pi agents from the current Herdr terminal and sends follow-up instructions to each worker. |
| [**thecookiezen/pi-herdr**](https://github.com/thecookiezen/pi-herdr) | 0 | Gives Pi tools to start, message and wait for agents through the Herdr Core socket. |
| [**nertzy/pi-cohort-mux**](https://github.com/nertzy/pi-cohort-mux) | 0 | Runs Pi Cohort subagents in visible Herdr Core terminals through a dedicated backend. |
| [**spi-ca/pi-herdr-core-presence**](https://github.com/spi-ca/pi-herdr-core-presence) | 0 | Publishes Pi session activity directly to Herdr Core through its local socket. |
| [**lollipop03/pi-herdr-mobile-bridge**](https://github.com/lollipop03/pi-herdr-mobile-bridge) | 0 | Synchronizes Ubuntu Herdr TUI tabs and splits with Herdr Mobile through Pi. |
| [**kelvinz/apple-pi**](https://github.com/kelvinz/apple-pi) | 0 | Copies selected Pi transcript text to the viewing computer from remote Herdr sessions. |
| [**Robfz/pi-extensions**](https://github.com/Robfz/pi-extensions) | 0 | Renames the Herdr tab containing a Pi session when its name changes. |
| [**noahhhx/pi-shop**](https://github.com/noahhhx/pi-shop) | 0 | Registers two pstack roles with pi-herdr-agents for delegation in Herdr terminals. |
| [**offline-ant/phi**](https://github.com/offline-ant/phi) | 0 | Runs Pi workers, session forks and panels as herdr-core terminals across machines. |
| [**btobolaski/pi-shepard**](https://github.com/btobolaski/pi-shepard) | 0 | Launches interactive Pi child agents in Herdr using operator-defined workflows. |
| [**leeezep/pi-hc**](https://github.com/leeezep/pi-hc) | 0 | Lets Pi launch local Herdr subagents, exchange messages and inspect transcripts. |
| [**rimbener/herdr-pi-widget**](https://github.com/rimbener/herdr-pi-widget) | 0 | Builds Pi widgets that preview proposed actions before asking for confirmation. |
| [**ulvestuen/pi-kit**](https://github.com/ulvestuen/pi-kit) | 0 | Launches background Pi reviewers in Herdr when the current terminal supports it. |
| [**HandOfGod94/pi-collie-session**](https://github.com/HandOfGod94/pi-collie-session) | 0 | Labels Pi terminals with session paths so Collie opens the correct log. |
| [**maojiaxing/pi-tachikoma**](https://github.com/maojiaxing/pi-tachikoma) | 0 | Shares Pi subagent status with the Herdr desktop plugin through a built-in bridge. |
| [**CsHeng/pi-extensions**](https://github.com/CsHeng/pi-extensions) | 0 | Routes Pi clipboard copies to the viewing terminal through Herdr Core. |
| [**tdamir/pi-extensions**](https://github.com/tdamir/pi-extensions) | 0 | Starts a second Pi instance in a Herdr tab and tracks its progress. |
| [**abelfubu/pi-dev**](https://github.com/abelfubu/pi-dev) | 0 | Lets Pi run commands in new Herdr tabs or attachable Core terminals. |
| [**therealpaulgg/p3**](https://github.com/therealpaulgg/p3) | 0 | Runs Pi subagents as child terminals under their parent in Herdr. |
| [**n1snt/pi-herdr**](https://github.com/n1snt/pi-herdr) | 0 | Adds native Herdr agent and status panels for Pi sessions. |
| [**thaodangspace/pi-interactive-subagents**](https://github.com/thaodangspace/pi-interactive-subagents) | 0 | Delegates Pi tasks to interactive child sessions in separate Herdr Core terminals. |
| [**bnwan/pi-extensions**](https://github.com/bnwan/pi-extensions) | 0 | Launches Pi workers for parallel tasks and checks their progress through Herdr Core. |
| [**alexshpunt/pi-agent-replicate**](https://github.com/alexshpunt/pi-agent-replicate) | 0 | Copies Pi into parallel Herdr terminals and returns results to the original agent. |
| [**ningw42/pi-history**](https://github.com/ningw42/pi-history) | 0 | Filters Herdr Core messages out of Pi’s searchable prompt history. |
| [**sudokvn/pi-setup**](https://github.com/sudokvn/pi-setup) | 0 | Reports each Pi subagent under its parent terminal using OSC 7501. |
| [**sg8010/pi-linger**](https://github.com/sg8010/pi-linger) | 0 | Collapses routine Herdr notices after Pi runs while keeping worker reports visible. |
| [**thiagowfx/pi-toolkit**](https://github.com/thiagowfx/pi-toolkit) | 0 | Starts child processes as visible Herdr helpers and supports inspecting or stopping them. |
| [**jwu/pi-tasks**](https://github.com/jwu/pi-tasks) | 0 | Tracks Pi worker results and task dependencies in a live task panel inside Herdr. |
| [**tribble/pawprint**](https://github.com/tribble/pawprint) | 0 | Flags stalled Pi turns in the Herdr inbox when agents need attention. |
| [**spi-ca/pi-subagent**](https://github.com/spi-ca/pi-subagent) | 0 | Launches interactive Pi child sessions in Herdr with selectable context inheritance. |
| [**asantos00/pi-herdr-fork-tab**](https://github.com/asantos00/pi-herdr-fork-tab) | 0 | Forks a running Pi conversation from any earlier prompt into a new focused Herdr tab in the same space using hc and herdr-app, even while the current agent is still working. Preserves a linked session branch and automatically submits the selected prompt in the new tab. |
| [**podkovyrin/pi-herdr-side**](https://github.com/podkovyrin/pi-herdr-side) | 0 | Extends Pi with a /side command that forks the active session into a resumable side chat in a new Herdr app or Herdr TUI pane and merges the transcript or summary back. |

### Pi foremen and crews that coordinate workers

*28 projects. Pi foremen and supervisors that dispatch, isolate, and monitor multi-agent worker crews in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**tobi/pi-herdr-workers**](https://github.com/tobi/pi-herdr-workers) | 20 | Coordinates Pi workers in neighboring Herdr panes using /team, CreateAgentPanel, /split-handoff, and /split-fork with XDG inboxes. |
| [**MikkelKappelPersson/shepherd**](https://github.com/MikkelKappelPersson/shepherd) | 10 | Spawns specialized Pi and OpenCode agents in visible Herdr or hc panes with narrow prompts, granular context, and durable session fieldnotes. |
| [**mbundgaard/pi-intercom**](https://github.com/mbundgaard/pi-intercom) | 6 | Connects Pi workers through a local messaging channel across Herdr terminals. |
| [**mmlvc/pi-setup**](https://github.com/mmlvc/pi-setup) | 4 | Guides Pi through delegating interactive workers and managing Herdr Desktop splits. |
| [**ingur/herdr-projects**](https://github.com/ingur/herdr-projects) | 2 | Coordinates Pi task threads in Herdr and routes follow-up questions to the original thread. |
| [**jwu/godot-template**](https://github.com/jwu/godot-template) | 2 | Gives Pi a lead skill for delegating Godot development tasks through Herdr. |
| [**zzjcool/pi-legion**](https://github.com/zzjcool/pi-legion) | 2 | Supervises recursive centurion, worker, and scout Pi squads with worktree hc terminals, legion_mail, legion_phase, and SQLite WAL state. |
| [**ryan-brosas/pi-fabric-captain**](https://github.com/ryan-brosas/pi-fabric-captain) | 1 | Runs Pi workers from herdr-core templates and checks the reviewed commit before merging each task. |
| [**albestio/torcha**](https://github.com/albestio/torcha) | 0 | Coordinates Pi agents across Herdr tabs and hands work to fresh sessions when context fills up. |
| [**oatiz/herald**](https://github.com/oatiz/herald) | 0 | Coordinates independent Pi workers in local Herdr Core terminals through tools inside Pi. |
| [**benvoluto/cowherd**](https://github.com/benvoluto/cowherd) | 0 | Coordinates up to five Pi workers in separate Git worktrees. |
| [**trancexe/herdr-command-center**](https://github.com/trancexe/herdr-command-center) | 0 | Keeps Pi workers under one commander tab and displays them in a sidebar. |
| [**maroffo/herdr-factory**](https://github.com/maroffo/herdr-factory) | 0 | Coordinates Pi workers in Herdr terminals for interactive or automated delivery workflows. |
| [**ioOvOoi/hc-skills**](https://github.com/ioOvOoi/hc-skills) | 0 | Dispatches Pi workers into visible Herdr terminals using configurable role templates. |
| [**Los-Vic/herdr-orchestrator**](https://github.com/Los-Vic/herdr-orchestrator) | 0 | Assigns Pi subagents to split panes by role and checks for conflicting work. |
| [**YangHungTW/pi-atrium**](https://github.com/YangHungTW/pi-atrium) | 0 | Routes requests to Pi project leads and collects approvals in the Herdr sidebar. |
| [**duskoide/pi-config**](https://github.com/duskoide/pi-config) | 0 | Provides reusable Herdr Core templates for delegating Pi work to specialized agents. |
| [**zeimhahnu/herdr-orchestration**](https://github.com/zeimhahnu/herdr-orchestration) | 0 | Runs Pi agents in parallel lanes and assigns reviews across model families. |
| [**itc-steve/pi-herdr-jev**](https://github.com/itc-steve/pi-herdr-jev) | 0 | Routes Pi tasks through Jev to workers in Herdr Core terminals. |
| [**335g/muddy**](https://github.com/335g/muddy) | 0 | Coordinates autonomous Pi subagents through herdr-core using Japanese workflow skills. |
| [**lvyangyan12q/pi-extetions**](https://github.com/lvyangyan12q/pi-extetions) | 0 | Coordinates Pi bots across Herdr terminals through commands and a team board. |
| [**specblades/herdr-video-factory**](https://github.com/specblades/herdr-video-factory) | 0 | Coordinates up to sixteen Pi workers in Herdr for video production tasks. |
| [**king0980692/plan-view**](https://github.com/king0980692/plan-view) | 0 | Edits Pi supervisor plans and notifies the supervising Herdr terminal of changes. |
| [**plaincodelab/business-partner**](https://github.com/plaincodelab/business-partner) | 0 | Launches Pi delegates with separate role instructions and gathers results through Herdr Core. |
| [**apurvmishra99/pi-drover**](https://github.com/apurvmishra99/pi-drover) | 0 | Keeps a Pi coordinator per project and dispatches builders to separate Herdr terminals. |
| [**Shredi/pi-foreman**](https://github.com/Shredi/pi-foreman) | 0 | Gives each Pi worker a Herdr tab alongside a shared status sidebar. |
| [**jwu/jstack**](https://github.com/jwu/jstack) | 0 | Guides Pi through parallel implementation and pull request reviews using Herdr agents. |
| [**nekomorph-woo/hapilon**](https://github.com/nekomorph-woo/hapilon) | 0 | Runs a Pi-based terminal coding agent with model tiers, project rules, safety gates, and Herdr worker and reviewer role panes. Reports semantic agent status to Herdr TUI and herdr-core via OSC 7501, auto-names session tabs, and registers a launcher in the Herdr app. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=1) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
