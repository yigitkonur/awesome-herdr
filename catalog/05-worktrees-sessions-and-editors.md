# Awesome Herdr: Worktrees, sessions, editors and terminal

The full list for domain 5 of [Awesome Herdr](../README.md#5-worktrees-sessions-editors-and-terminal), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5).

- [Neovim, Vim and terminal-editor setups (6)](#neovim-vim-and-terminal-editor-setups)
- [VS Code, Emacs, Obsidian and prompt-editor bridges (5)](#vs-code-emacs-obsidian-and-prompt-editor-bridges)
- [Workspace pickers, launchers and session managers (10)](#workspace-pickers-launchers-and-session-managers)
- [Workspace restore, agent resume and session forks (14)](#workspace-restore-agent-resume-and-session-forks)
- [Multi-plugin bundles, icons and themes (4)](#multi-plugin-bundles-icons-and-themes)
- [Git worktree and multi-repo workspace tools (5)](#git-worktree-and-multi-repo-workspace-tools)
- [Live diff reviewers and turn checkpoints (4)](#live-diff-reviewers-and-turn-checkpoints)
- [Git status, pull request and issue panels (7)](#git-status-pull-request-and-issue-panels)
- [File managers, link openers and in-pane previews (7)](#file-managers-link-openers-and-in-pane-previews)
- [Pane navigation, tiled overviews and keybinding helpers (4)](#pane-navigation-tiled-overviews-and-keybinding-helpers)
- [Sidebar agent grouping, attention and approval overlays (9)](#sidebar-agent-grouping-attention-and-approval-overlays)
- [Automatic tab and workspace namers (6)](#automatic-tab-and-workspace-namers)
- [Quota, context and system resource monitors (7)](#quota-context-and-system-resource-monitors)

---

## 5. Worktrees, sessions, editors and terminal

*88 projects. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.*

### Neovim, Vim and terminal-editor setups

*6 projects. Plugins, pane navigators and terminal setups that connect Vim or Neovim with Herdr panes and agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 397 | Opens a persistent Neovim sidebar in Herdr with file search and annotations that can be sent to agents. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Ports vim-tmux-navigator behavior to Herdr. Direction keys move within Vim or Neovim until an edge is reached, then shift focus to the adjacent Herdr pane based on the pane's foreground process. |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 34 | Runs a background Neovim daemon whose splits, focusable floats, and tab pages open as real terminal panes across Herdr TUI, the Herdr app, Rex, tmux, and Zellij. Shares buffers, registers, undo history, and language servers across attached terminals. |
| [**takagiy/herdr-core.nvim**](https://github.com/takagiy/herdr-core.nvim) | 1 | Runs a Neovim-based TUI client for herdr-core that organizes terminal and coding-agent sessions into repository spaces with live status icons, OS notifications, and automatic cwd syncing. Restores terminal layouts across Neovim restarts and resumes agent conversations for Claude Code, Codex, Pi, OpenCode, and other CLIs. |
| [**xiechao06/herdr-app-navigation**](https://github.com/xiechao06/herdr-app-navigation) | 0 | Pairs a Herdr app mod with a Neovim plugin so Ctrl+h/j/k/l moves between Neovim splits until reaching an edge and then shifts focus to adjacent Herdr desktop app panes. Forwards navigation keys to Neovim when focused and falls back to pane movement in shells and agents. |
| [**xiechao06/herdr-prompt**](https://github.com/xiechao06/herdr-prompt) | 0 | Sends prompts from Neovim with the current line or visual selection as context to coding agents in Herdr over hc connect. Includes a built-in prompt catalog, custom Markdown prompts, an agent target picker, and an editable confirmation buffer before sending. |

### VS Code, Emacs, Obsidian and prompt-editor bridges

*5 projects. Extensions and external editor apps that control Herdr spaces, agents and prompts from outside the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 4 | Adds a three-pane Herdr workbench inside Emacs with a spaces and agents sidebar, an embedded Herdr terminal, and a toggleable Overview, Changes, and Files drawer. Supports directional window navigation, fuzzy jumping to attention-needing agents, and ghostel, vterm, or eat backends. |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Edits prompts in a Linux desktop app and sends them to terminal agents running in Herdr, tmux, or Orca. |
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 2 | Opens Herdr TUI or herdr-core agents as live terminal tabs in Obsidian and renders Claude Code sessions in a native view. |
| [**mxprshn/herdr_vsx**](https://github.com/mxprshn/herdr_vsx) | 1 | Brings Herdr spaces, `herdr-core` terminals, and live coding agents into the VS Code sidebar and Explorer. Attaches persistent agent terminals as editor tabs, surfaces attention badges and macOS notifications, and launches new spaces and agents from the editor. |
| [**vmpartner/airherdr**](https://github.com/vmpartner/airherdr) | 0 | Brings herdr-core (hc) agent sessions and collapsible subagent trees into GoLand and other JetBrains IDEs as editor tabs. Provides customizable session launchers, status indicators, sound alerts, and right-click message, interrupt, and kill actions. |

### Workspace pickers, launchers and session managers

*10 projects. Searchable pickers, declarative config launchers, and cross-multiplexer managers for opening and jumping between Herdr workspaces and sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | Launches and switches between Herdr project workspaces using a sesh-style fuzzy directory picker. |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 24 | Displays sessions and coding agents across tmux, Zellij, and Herdr in a zero-dependency Python sidebar and fullscreen dashboard. Supports live previews, one-key jumping, and creating, renaming, or killing sessions. |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 17 | Searches live workspace metadata, pane output, and optional archived conversations across the Herdr TUI and app, then jumps to or resumes a match. |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Discovers VS Code tasks and project commands such as npm and Cargo scripts and launches them in Herdr TUI tabs or panes. |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Launches tmuxinator-style project configurations into tmux sessions, Herdr TUI workspaces, or Herdr desktop spaces. |
| [**wraithyy/herdr-waypoint**](https://github.com/wraithyy/herdr-waypoint) | 2 | Saves frequently used project directories as named waypoints in a small text file and opens them as new Herdr workspaces through fzf. |
| [**xheisenbugx/herdr-sesh**](https://github.com/xheisenbugx/herdr-sesh) | 2 | Manages Herdr workspaces with a sesh-inspired interface. |
| [**EkeMinusYou/herdr-launcher**](https://github.com/EkeMinusYou/herdr-launcher) | 1 | Launches frequent commands and jumps between panes and spaces from a searchable picker with live terminal previews. Ships a Go picker for Herdr TUI and a native Launcher mod for the Herdr app. |
| [**adityats2020/watcher**](https://github.com/adityats2020/watcher) | 0 | Organizes Claude Code, Antigravity, Codex, Gemini, and Copilot threads into persistent topics from a terminal cockpit, detecting live Herdr and herdr-core (hc) sessions. Automatically maps topics to Herdr workspaces and tabs and launches or focuses agent panes. |
| [**wjfans/hclaude**](https://github.com/wjfans/hclaude) | 0 | Launches Claude Code inside the Herdr desktop app directly from the Windows File Explorer address bar or folder context menu. Matches the current folder to an existing Herdr space or creates a new space and forwards CLI flags. |

### Workspace restore, agent resume and session forks

*14 projects. Tools that save and restore Herdr layouts, hibernate or auto-resume idle agents, and fork conversations into new panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr workspaces into Rex with their tabs, splits, folders, and agent conversations. |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 12 | Saves the programs, working directories, layouts and agent conversations in your panes, then relaunches them after a Herdr restart from retained snapshots or reusable named workspaces. Runs as a Herdr TUI plugin and as a Herdr app mod with a dialog for saving and relaunching. |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free memory and resumes them in the same Herdr TUI pane. |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Saves Herdr workspace layouts and commands for later restoration through an fzf picker. |
| [**hmu332233/herdr-agent-restart**](https://github.com/hmu332233/herdr-agent-restart) | 3 | Restarts an idle Claude Code, Codex, Grok, or AGY agent in the same Herdr pane and resumes its session. |
| [**emiwltz/pi-personal**](https://github.com/emiwltz/pi-personal) | 3 | Runs a persistent personal Pi coding agent inside herdr-core that restarts automatically after crashes or reboots and is managed through the pp terminal menu. Lets you steer runs, switch models, and exchange files over a built-in Telegram channel. |
| [**matthewjfberry/herdr-claude-resume**](https://github.com/matthewjfberry/herdr-claude-resume) | 1 | Reopens Claude Code conversations in their Herdr terminals after a reboot. Ships as a Herdr app mod plus a Claude Code plugin with hooks. |
| [**crstian19/herdr-focus-resume**](https://github.com/crstian19/herdr-focus-resume) | 0 | Resumes coding-agent panes lazily when focused instead of launching all agents at once on Herdr TUI or herdr-core restarts. Keeps idle panes as lightweight shells until selected across Claude Code, Codex, Pi, OpenCode, omp, and Kimi. |
| [**pandore/herdr-sleep**](https://github.com/pandore/herdr-sleep) | 0 | Puts idle Claude Code agents to sleep after a day and leaves a summary page in the tab; Enter resumes the same conversation. Summaries are in Ukrainian and the plugin is beta. |
| [**calebcauthon/handoff**](https://github.com/calebcauthon/handoff) | 0 | Copies a Claude Code conversation from one pane and pastes it as a fork into another pane or a new split. Ships as a Herdr TUI plugin and as a Herdr app mod. |
| [**rawhsejar/herdr-session-restore**](https://github.com/rawhsejar/herdr-session-restore) | 0 | Records which Claude Code, Codex, or Cursor Agent session runs in each Herdr app terminal and types its resume command into shells recovered after a reboot. Includes a macOS launchd watcher that detects resumed sessions and reports Cursor status. |
| [**CamiloClaure/herdr-resume**](https://github.com/CamiloClaure/herdr-resume) | 0 | Records Claude Code session IDs, working directories, and hc terminal creation timestamps through hooks on Windows and resumes them automatically in PowerShell after a reboot. Verifies that the shell's parent process is herdr-core and matches the saved terminal timestamp before running claude --resume. |
| [**fahrizkyputra/herdr-tui-to-desktop**](https://github.com/fahrizkyputra/herdr-tui-to-desktop) | 0 | Migrates Herdr TUI workspaces, tabs, split panes, and Pi conversations into the Herdr desktop app through a Pi skill. Dry-runs layout discovery, recreates spaces and split grids, quits active Pi panes safely, and resumes each session in its new desktop tab. |
| [**izerozlu/herdr-fork-claude**](https://github.com/izerozlu/herdr-fork-claude) | 0 | Adds a /fork hook and herdr-fork command for Claude Code that opens forked sessions in separate Herdr TUI or Herdr app panes, tabs, or spaces. Automatically closes a fork when its pane exits. |

### Multi-plugin bundles, icons and themes

*4 projects. Multi-plugin repositories, color themes, and shareable program icon packs for Herdr workspaces and agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Collects Herdr TUI plugins for agent inboxes, command palettes, Git views, project running and zen mode. |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Adds Flexoki light and dark themes to Herdr TUI, including an automatic appearance option. |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Bundles bash plugins for guiding many agents: an agent inbox, issue dispatch, fleet board, landing review, second opinion, stuck detector, and worktree cleanup. Includes Herdr app mods and a hub popup with live counts. |
| [**programmarchy/herdr-config**](https://github.com/programmarchy/herdr-config) | 0 | Collects two standalone Herdr TUI plugins, Ambient Sound for macOS Claude Code and Codex audio cues and Email Bridge for routing AgentMail messages into panes. Also includes shareable Herdr app program icons for Claude and Codex. |

### Git worktree and multi-repo workspace tools

*5 projects. Helpers that spin up Git worktrees or multi-repo universes as ready-to-run Herdr workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Installs a global git post-checkout hook and companion Herdr app panel to copy ignored files like .env and run per-repository setup commands on every new worktree. |
| [**bfreed/herdr-corral**](https://github.com/bfreed/herdr-corral) | 1 | Creates Git worktrees with environment files, dependencies, and Herdr TUI tabs for agents and development servers. |
| [**cirdes/herdr-reviewq**](https://github.com/cirdes/herdr-reviewq) | 1 | Creates a git worktree and Herdr workspace for each GitHub pull request that requests your review, runs the repo setup commands and removes the worktree after the PR leaves your queue. Adds a Herdr TUI panel with pending reviews, worktree state and CI; panel text is in Portuguese. |
| [**steig/worktender**](https://github.com/steig/worktender) | 1 | Creates an isolated Git worktree and Herdr agent session for a GitHub issue. One command handles the branch, worktree, agent launch, and final cleanup. |
| [**multiversectl/herdr-plugin**](https://github.com/multiversectl/herdr-plugin) | 1 | Connects `multiversectl` multi-repository universes to both the Herdr app (a Universes side panel with gem rings and service controls) and Herdr TUI (universe picker, status popup, and sidebar tokens). Opens each universe as a workspace and individual repositories as tabs. |

### Live diff reviewers and turn checkpoints

*4 projects. In-pane diff viewers and checkpoint tools for reviewing and annotating agent edits turn by turn.*

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Reviews code diffs, files, and plans in a terminal UI with inline line annotations that pipe back to coding agents. Ships Claude Code, Codex, OpenCode, and Pi plugins that launch revdiff as a Herdr TUI tab or split or a Herdr app overlay. |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Shows changes from each agent turn for incremental diff review in Herdr TUI. |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Creates Hunk review checkpoints at Herdr agent turn boundaries so users can review changes since the previous turn. |
| [**derangga/herdr-review-annotate**](https://github.com/derangga/herdr-review-annotate) | 0 | Reviews a diff in a Herdr pane, lets you comment on lines, and sends the comments to Claude Code. Installs a prebuilt binary with checksum verification. |

### Git status, pull request and issue panels

*7 projects. Source-control dashboards, PR badges and repository issue boards embedded in Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors branches, worktrees, diffs, stashes, and commits across multiple Git repositories from a terminal dashboard and VS Code extension. Detects live Herdr TUI, Herdr app, and herdr-core agent sessions and opens or focuses their panes and tabs. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Reviews Git status and diffs, edits files in Neovim, stages or discards hunks, and commits from a Herdr panel. |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists the open pull requests and issues of the current repo in a Herdr side pane, with review state, checks, and labels. Works with GitHub, GitLab, and self-hosted instances. |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks each Claude Code or Codex pane in Herdr with the pull requests its session touched as open, merged or closed icons. Adds a Changes panel and a workspace, worktree and session tree. |
| [**inlet/herdr-issue-progress**](https://github.com/inlet/herdr-issue-progress) | 1 | Draws a live GitHub issue acceptance-criteria progress bar and herdr-core (hc) agent status in a split pane above a Claude Code session in the Herdr app. Links worktree branches to GitHub issues and updates progress as criteria are checked off. |
| [**hamzahraihan/herdr-git-tab**](https://github.com/hamzahraihan/herdr-git-tab) | 0 | Opens a Herdr TUI tab with a GitHub terminal UI that shows seven panes in one view. |
| [**ldangelo/herdr-dash**](https://github.com/ldangelo/herdr-dash) | 0 | Opens gh-dash in a popup dialog scoped to the focused pane's repository in both Herdr TUI and the Herdr app. Reuses the running gh-dash session on repeat presses and closes cleanly when exited. |

### File managers, link openers and in-pane previews

*7 projects. Browse files, extract paths and links, capture rendered replies, and preview Markdown, diagrams, or web pages in split panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Finds visible file paths and web links on the terminal screen, lets the user select one with fuzzy search, and opens it in a separate split without disturbing the main pane. |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 50 | Opens browser previews beside coding agents in Herdr and shares console errors, network requests, screenshots, and selected page content. |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 8 | Extracts file paths and URLs from recent pane output and Claude Code transcripts, then presents them in a fuzzy finder for quick opening. |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Shows live Mermaid diagram previews for Claude Code and Codex output inside Herdr. |
| [**dmazlum/herdr-fleece**](https://github.com/dmazlum/herdr-fleece) | 3 | Frames the last answer of a Claude Code or Codex agent as rendered Markdown, then copies, saves or sends it. A dock pane lists edited files and the code, commands, paths and links from recent turns, and one key copies or opens each. |
| [**jellespijker/herdr-diagrams**](https://github.com/jellespijker/herdr-diagrams) | 1 | Renders Mermaid, PlantUML, Structurizr, D2, and Graphviz diagrams from coding agents as images in a split pane. Uses the Kitty graphics protocol and works with Claude Code, Codex, opencode, and other agents that run shell commands. |
| [**hanafsky/Kura**](https://github.com/hanafsky/Kura) | 0 | Opens a Rust two-pane terminal file manager with Vim keybindings, file previews, and SFTP browsing in a Herdr TUI split or popup. Also detects Herdr TUI sockets and herdr-core terminals to integrate with adjacent coding agents. |

### Pane navigation, tiled overviews and keybinding helpers

*4 projects. Utilities for moving across panes, tiling live agent grids and learning Herdr shortcuts.*

| Project | Stars | What it does |
|---|--:|---|
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Coaches Herdr app keyboard shortcuts by toasting the missed hotkey whenever you navigate spaces, tabs, or panes with the mouse. Tracks key-versus-mouse counts, ranks shortcuts to learn, and lets you bind unused actions from one panel. |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | Navigates across Herdr panes, tabs, and workspaces with fast keyboard jump shortcuts. |
| [**CodeForBreakfast/herdr-pane-links**](https://github.com/CodeForBreakfast/herdr-pane-links) | 0 | Focuses a Herdr TUI pane when you Ctrl-click a herdr.invalid pane link. Lets an agent hand you a link to its own pane instead of written directions. |
| [**jlapenna/dev · herdr/overview**](https://github.com/jlapenna/dev/tree/main/herdr/overview) | 0 | Shows a live grid of every Herdr TUI agent in one tab, across the local session and saved machines, in overview or live-attach mode. Installs with herdr plugin install jlapenna/dev/herdr/overview. |

### Sidebar agent grouping, attention and approval overlays

*9 projects. Sidebar trees, fleet overlays, and prompt monitors that group agents by project and surface waiting, blocked, or approval-needed sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Shows agent activity in the Herdr TUI sidebar, grouping workspaces and worktrees and highlighting waiting or stale sessions. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Shows agent review and approval prompts in the terminal and reports attention status to the Herdr app through OSC 7501. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Shows which Herdr agents need attention and lets users jump to panes or start agents. |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Adds a live sidebar progress for slow shell commands, not just coding agents. |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Shows Claude Code and Codex session graphs and a fleet view for Herdr TUI agents. |
| [**maedana/herdr-agents-status**](https://github.com/maedana/herdr-agents-status) | 2 | Displays Herdr TUI agent states in an always-on-top overlay, highlighting blocked and finished agents. |
| [**bahadiraraz/herdr-groups**](https://github.com/bahadiraraz/herdr-groups) | 1 | Groups the Herdr TUI sidebar agent list under collapsible workspace headers with status sorting and per-workspace agent counts. Includes an optional settings popup in English and Turkish, workspace icons, and active-workspace filtering. |
| [**Nepiii/herdr-radar-continuity**](https://github.com/Nepiii/herdr-radar-continuity) | 0 | Continues hhdebb/herdr-radar for Herdr TUI by grouping agent rows under project and worktree trees with sticky done and waiting indicators, idle fading, and second-level activity timers. Adds an animated running state for background checks and jobs and migrates existing herdr-radar settings automatically. |
| [**aron98/omac-herdr**](https://github.com/aron98/omac-herdr) | 0 | Runs omac-sandboxed Claude Code and OpenCode agents in Herdr TUI, herdr-core, and the Herdr app while surfacing sandbox approval prompts inside Herdr, including over SSH. Keeps restored sessions inside the sandbox and marks sandboxed agents in the sidebar. |

### Automatic tab and workspace namers

*6 projects. Tools that rename Herdr tabs and workspaces from AI summaries or active agent session titles.*

| Project | Stars | What it does |
|---|--:|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 308 | Updates Herdr tab titles automatically based on active workspace tasks to keep development contexts organized. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Uses a lightweight LLM to derive short workspace and tab names from pane activity, replacing generic numbers or directory labels with current task summaries. |
| [**zee-sh/herdr-auto-rename**](https://github.com/zee-sh/herdr-auto-rename) | 0 | Names Herdr tabs and pane borders after each agent's session name, live, including Claude Code's /rename. Includes Herdr app mods. |
| [**cokekitten/pi-recap**](https://github.com/cokekitten/pi-recap) | 0 | Summarizes recent activity and can synchronize session titles with Herdr or tmux. |
| [**rstacruz/omp-rename-workspace**](https://github.com/rstacruz/omp-rename-workspace) | 0 | Renames unnamed Oh My Pi workspaces and tabs automatically after the first conversation turn across Paseo, the Herdr app, and Herdr TUI. Also adds a `/rename-workspace` slash command for on-demand renaming. |
| [**maloqab/neatstack**](https://github.com/maloqab/neatstack) | 0 | Provides an agent skill that inspects live terminal tabs, names generic default tabs, and sorts sessions into clean spaces across the Herdr app (herdr-app + hc), Herdr TUI, Rex, and tmux without interrupting running processes. Previews a Before-and-After table before applying changes. |

### Quota, context and system resource monitors

*7 projects. Sidebar meters, status bars, and telemetry panes tracking provider rate limits, context usage, and machine CPU or memory.*

| Project | Stars | What it does |
|---|--:|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Shows context meters and provider rate limits for agents running in Herdr. |
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 34 | Shows Linux CPU and memory use per Herdr workspace relative to total capacity. |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 1 | Adds one sidebar row per Claude Code, Codex, or Antigravity CLI agent with its context-window use, from a single dependency-free Python file. Sidebar configuration can turn readings above 50% red. |
| [**EMRahman/herdr-usage-monitor**](https://github.com/EMRahman/herdr-usage-monitor) | 0 | Shows percent of subscription allowance remaining in the Herdr tab bar, with a modal for limits and reset countdowns. Covers Claude Code, Codex, Cursor, Grok, Copilot, and more. |
| [**CarlosPlasencia/agent-limits**](https://github.com/CarlosPlasencia/agent-limits) | 0 | Tracks Claude Code and Codex 5-hour and 7-day subscription limits and reset countdowns across a CLI, Herdr TUI plugin, Herdr app window mod, and macOS menu bar app. Sends macOS notifications when windows cross thresholds or reset. |
| [**gio1612/herdr-pitwall**](https://github.com/gio1612/herdr-pitwall) | 0 | Displays live Claude Code telemetry styled as an F1 pit-wall timing screen in a Herdr TUI plugin pane or Herdr app mod. Tracks context usage, prompt-cache warmth, 5-hour and weekly limits, token cost, subagents, and tool timings from local transcripts. |
| [**luongnv89/mcc-herdr-plugin**](https://github.com/luongnv89/mcc-herdr-plugin) | 0 | Shows the 5-hour and weekly Claude Code usage of every mcc account in a Herdr pane under the agent list. Includes a Herdr app mod. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
