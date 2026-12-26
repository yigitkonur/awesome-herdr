# Awesome Herdr: Worktrees, sessions, editors and terminal

The full list for domain 5 of [Awesome Herdr](../README.md#5-worktrees-sessions-editors-and-terminal), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5).

- [Neovim, Vim and terminal-editor setups (6)](#neovim-vim-and-terminal-editor-setups)
- [VS Code, Emacs, Obsidian and prompt-editor bridges (5)](#vs-code-emacs-obsidian-and-prompt-editor-bridges)
- [Workspace pickers, launchers and session managers (10)](#workspace-pickers-launchers-and-session-managers)
- [Workspace restore, agent resume and session forks (14)](#workspace-restore-agent-resume-and-session-forks)
- [Multi-plugin bundles, icons and themes (4)](#multi-plugin-bundles-icons-and-themes)
- [Git worktree and multi-repo workspace tools (6)](#git-worktree-and-multi-repo-workspace-tools)
- [Live diff reviewers and turn checkpoints (4)](#live-diff-reviewers-and-turn-checkpoints)
- [Git status, pull request and issue panels (7)](#git-status-pull-request-and-issue-panels)
- [File managers, link openers and in-pane previews (7)](#file-managers-link-openers-and-in-pane-previews)
- [Pane navigation, tiled overviews and keybinding helpers (4)](#pane-navigation-tiled-overviews-and-keybinding-helpers)
- [Sidebar agent grouping, attention and approval overlays (9)](#sidebar-agent-grouping-attention-and-approval-overlays)
- [Automatic tab and workspace namers (6)](#automatic-tab-and-workspace-namers)
- [Quota, context and system resource monitors (7)](#quota-context-and-system-resource-monitors)

---

## 5. Worktrees, sessions, editors and terminal

*89 projects. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.*

### Neovim, Vim and terminal-editor setups

*6 projects. Neovim and Vim plugins, pane navigators, and daemons connecting editors to Herdr panes and coding agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 397 | Toggles a persistent per-tab Neovim sidebar with a LazyVim-keyed tree, fuzzy picker, and review annotations sent to Pi, Claude Code, or Codex. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Routes Ctrl+h/j/k/l across Vim/Neovim wincmd splits into adjacent Herdr panes at edges via process-info with jq or herdr-app pane.go. |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 34 | Spawns real Herdr, Rex, tmux, or Zellij panes for Neovim splits, floats, and tabs via a Rust daemon sharing buffers, registers, and LSPs. |
| [**takagiy/herdr-core.nvim**](https://github.com/takagiy/herdr-core.nvim) | 1 | Manages herdr-core repo spaces in a Neovim sidebar with status icons, cwd sync, OS alerts, and restore for Claude Code, Codex, and 6 more CLIs. |
| [**xiechao06/herdr-app-navigation**](https://github.com/xiechao06/herdr-app-navigation) | 0 | Pairs a Herdr app mod with a Neovim plugin so Ctrl+h/j/k/l moves between Neovim splits until reaching an edge and then shifts focus to adjacent Herdr desktop app panes. Forwards navigation keys to Neovim when focused and falls back to pane movement in shells and agents. |
| [**xiechao06/herdr-prompt**](https://github.com/xiechao06/herdr-prompt) | 0 | Sends prompts from Neovim with the current line or visual selection as context to coding agents in Herdr over hc connect. Includes a built-in prompt catalog, custom Markdown prompts, an agent target picker, and an editable confirmation buffer before sending. |

### VS Code, Emacs, Obsidian and prompt-editor bridges

*5 projects. Editor plugins and prompt apps that embed, monitor, or drive Herdr agents and spaces from outside the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 4 | Embeds Herdr in Emacs via ghostel, vterm, or eat, showing live herdr.sock agent states, spaces, and Overview, Changes, and Files views. |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Composes multi-line prompts in a Tauri Linux AppImage and sends them as single Ctrl+Enter blocks to Herdr, tmux, or Orca without telemetry. |
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 2 | Docks a Herdr sidebar in Obsidian to launch local or SSH agents as live terminal tabs or Markdown Claude Code views with prompt queueing. |
| [**mxprshn/herdr_vsx**](https://github.com/mxprshn/herdr_vsx) | 1 | Brings Herdr spaces, `herdr-core` terminals, and live coding agents into the VS Code sidebar and Explorer. Attaches persistent agent terminals as editor tabs, surfaces attention badges and macOS notifications, and launches new spaces and agents from the editor. |
| [**vmpartner/airherdr**](https://github.com/vmpartner/airherdr) | 0 | Brings herdr-core (hc) agent sessions and collapsible subagent trees into GoLand and other JetBrains IDEs as editor tabs. Provides customizable session launchers, status indicators, sound alerts, and right-click message, interrupt, and kill actions. |

### Workspace pickers, launchers and session managers

*10 projects. Searchable pickers, launchers, and cross-multiplexer managers for opening and switching Herdr workspaces and sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | Merges active workspaces, Sesh-style TOML sessions, and zoxide history to launch local or remote spaces with previews and sesh/sesh-last mods. |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 24 | Manages sessions and Claude, Codex, OpenCode, Pi, and Gemini agents in a Python stdlib UI with previews, one-key jumping, and light/dark themes. |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 17 | Queries live workspace metadata, pane output, and SQLite archives via a TUI plugin and uv app mod to jump to panes or resume archived sessions. |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Detects .vscode/tasks.json, package.json, Cargo.toml, and Makefile tasks, expands variables, and runs them in a new tab, split, or terminal. |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Starts tmuxinator-compatible YAML configs in tmux, Herdr TUI, or Herdr app (hc) via a 64 KB C binary linking only libyaml and libc. |
| [**wraithyy/herdr-waypoint**](https://github.com/wraithyy/herdr-waypoint) | 2 | Saves frequently used project directories as named waypoints in a small text file and opens them as new Herdr workspaces through fzf. |
| [**xheisenbugx/herdr-sesh**](https://github.com/xheisenbugx/herdr-sesh) | 2 | Manages Herdr workspaces with a sesh-inspired interface. |
| [**EkeMinusYou/herdr-launcher**](https://github.com/EkeMinusYou/herdr-launcher) | 1 | Launches frequent commands and jumps between panes and spaces from a searchable picker with live terminal previews. Ships a Go picker for Herdr TUI and a native Launcher mod for the Herdr app. |
| [**adityats2020/watcher**](https://github.com/adityats2020/watcher) | 0 | Organizes Claude Code, Antigravity, Codex, Gemini, and Copilot threads into persistent topics from a terminal cockpit, detecting live Herdr and herdr-core (hc) sessions. Automatically maps topics to Herdr workspaces and tabs and launches or focuses agent panes. |
| [**wjfans/hclaude**](https://github.com/wjfans/hclaude) | 0 | Launches Claude Code inside the Herdr desktop app directly from the Windows File Explorer address bar or folder context menu. Matches the current folder to an existing Herdr space or creates a new space and forwards CLI flags. |

### Workspace restore, agent resume and session forks

*14 projects. Save and restore Herdr workspaces, hibernate idle agents, and auto-resume coding sessions across restarts.*

| Project | Stars | What it does |
|---|--:|---|
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr tabs, splits, folders, and chats into Rex and auto-resumes 17 coding agents after server restarts (Shell, Homebrew). |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 12 | Saves and relaunches layouts, allowlisted programs, and 5 agent chats daemon-free via Rust TUI plugin or app mod, with TUI/app migration. |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free 150-500 MB each, keeping panes open to resume via a Go popup panel or CLI. |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Snapshots tabs, splits, commands, and Claude Code chats via Python mod and TUI plugin, with pane previews and systemd pre-sleep auto-save. |
| [**hmu332233/herdr-agent-restart**](https://github.com/hmu332233/herdr-agent-restart) | 3 | Restarts idle Claude, Codex, Grok, or Agy agents in-pane via JS TUI plugin (prefix+r) or app mod to fix broken layouts or stuck updates. |
| [**emiwltz/pi-personal**](https://github.com/emiwltz/pi-personal) | 3 | Runs a persistent TypeScript Pi daemon in Herdr Core that restarts on crashes or reboots, with a pp menu, Telegram, and Claude/Codex helpers. |
| [**matthewjfberry/herdr-claude-resume**](https://github.com/matthewjfberry/herdr-claude-resume) | 1 | Reopens Claude Code conversations in their Herdr terminals after a reboot. Ships as a Herdr app mod plus a Claude Code plugin with hooks. |
| [**crstian19/herdr-focus-resume**](https://github.com/crstian19/herdr-focus-resume) | 0 | Resumes coding-agent panes lazily when focused instead of launching all agents at once on Herdr TUI or herdr-core restarts. Keeps idle panes as lightweight shells until selected across Claude Code, Codex, Pi, OpenCode, omp, and Kimi. |
| [**pandore/herdr-sleep**](https://github.com/pandore/herdr-sleep) | 0 | Puts idle Claude Code agents to sleep after a day and leaves a summary page in the tab; Enter resumes the same conversation. Summaries are in Ukrainian and the plugin is beta. |
| [**calebcauthon/handoff**](https://github.com/calebcauthon/handoff) | 0 | Copies a Claude Code conversation from one pane and pastes it as a fork into another pane or a new split. Ships as a Herdr TUI plugin and as a Herdr app mod. |
| [**rawhsejar/herdr-session-restore**](https://github.com/rawhsejar/herdr-session-restore) | 0 | Records which Claude Code, Codex, or Cursor Agent session runs in each Herdr app terminal and types its resume command into shells recovered after a reboot. Includes a macOS launchd watcher that detects resumed sessions and reports Cursor status. |
| [**CamiloClaure/herdr-resume**](https://github.com/CamiloClaure/herdr-resume) | 0 | Records Claude Code session IDs, working directories, and hc terminal creation timestamps through hooks on Windows and resumes them automatically in PowerShell after a reboot. Verifies that the shell's parent process is herdr-core and matches the saved terminal timestamp before running claude --resume. |
| [**fahrizkyputra/herdr-tui-to-desktop**](https://github.com/fahrizkyputra/herdr-tui-to-desktop) | 0 | Migrates Herdr TUI workspaces, tabs, split panes, and Pi conversations into the Herdr desktop app through a Pi skill. Dry-runs layout discovery, recreates spaces and split grids, quits active Pi panes safely, and resumes each session in its new desktop tab. |
| [**izerozlu/herdr-fork-claude**](https://github.com/izerozlu/herdr-fork-claude) | 0 | Adds a /fork hook and herdr-fork command for Claude Code that opens forked sessions in separate Herdr TUI or Herdr app panes, tabs, or spaces. Automatically closes a fork when its pane exits. |

### Multi-plugin bundles, icons and themes

*4 projects. Multi-plugin suites, color themes, and icon packs extend and style Herdr terminal and desktop workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Bundles 5 Rust TUI plugins sharing a herdr-client socket API: agent inbox, fzf/commands.toml palette, git-glance popup, runner, and zen mode. |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Provides Flexoki light and dark JSON themes for Herdr desktop (v0.1.18) plus auto, light, and dark 19-token TOML palettes for the TUI (v0.9.0). |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Unifies 8 bash plugins (hub, inbox, dispatch, fleet, landing, second opinion, stuck detector, cleanup) with live counts and desktop app mods. |
| [**programmarchy/herdr-config**](https://github.com/programmarchy/herdr-config) | 0 | Collects two standalone Herdr TUI plugins, Ambient Sound for macOS Claude Code and Codex audio cues and Email Bridge for routing AgentMail messages into panes. Also includes shareable Herdr app program icons for Claude and Codex. |

### Git worktree and multi-repo workspace tools

*6 projects. Helpers that automate Git worktree setup, dependency prep, PR checkouts, and Herdr workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Registers a JS/Python3 git post-checkout hook (preserving Husky) to copy .env/.vscode/, run async setup commands, and add a Herdr app panel. |
| [**bfreed/herdr-corral**](https://github.com/bfreed/herdr-corral) | 1 | Provisions worktrees via Python with .env, CoW deps, 4100-4199 port leases, and 3 Herdr TUI tabs for Hermes, Claude Code, Codex, and OpenCode. |
| [**cirdes/herdr-reviewq**](https://github.com/cirdes/herdr-reviewq) | 1 | Polls GitHub via gh every 60s (Rust/launchd) to create per-PR worktrees, run setup, and open a Herdr workspace and Portuguese review/CI panel. |
| [**steig/worktender**](https://github.com/steig/worktender) | 1 | Creates an isolated Git worktree and Herdr agent session for a GitHub issue. One command handles the branch, worktree, agent launch, and final cleanup. |
| [**multiversectl/herdr-plugin**](https://github.com/multiversectl/herdr-plugin) | 1 | Connects `multiversectl` multi-repository universes to both the Herdr app (a Universes side panel with gem rings and service controls) and Herdr TUI (universe picker, status popup, and sidebar tokens). Opens each universe as a workspace and individual repositories as tabs. |
| [**swarmcns/herdr-swarmcns**](https://github.com/swarmcns/herdr-swarmcns) | 0 | Pairs SwarmCNS Git-native worktree coordination with herdr-core (hc), the Herdr app, and Herdr TUI via shell actions and an agent skill. Adds owns_paths collision locks, disjoint localhost port ranges, read-only verifier worktrees, Best-of-N worktree racing, offline merge audits, and herdr-dagr DAG exports. |

### Live diff reviewers and turn checkpoints

*4 projects. Live diff reviewers and turn checkpoints for inspecting, annotating, and sending feedback on agent edits.*

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Annotates Git, jj, and hg diffs, files, and plans in a Go TUI with word-diff, blame gutter, and Claude Code, Codex, OpenCode, and Pi plugins. |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Folds reviewed hunks across turns for Claude Code and Codex in Rust, with line threads, browser/phone Explore, and run-ahead forking. |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Snapshots the working tree at Herdr turn boundaries via a TypeScript Hunk extension, reloading Hunk --watch with C/x/X/S checkpoint keys. |
| [**derangga/herdr-review-annotate**](https://github.com/derangga/herdr-review-annotate) | 0 | Reviews a diff in a Herdr pane, lets you comment on lines, and sends the comments to Claude Code. Installs a prebuilt binary with checksum verification. |

### Git status, pull request and issue panels

*7 projects. Monitor multi-repo Git status, edit and stage diffs, manage PRs and issues, and badge session PRs in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors multi-repo branches, worktrees, diffs, and stashes in a Rust ratatui TUI or VS Code extension, opening or focusing live Herdr panes. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Replaces Herdr's Changes panel with grouped Git status, syntax-highlighted diffs, inline staging and commits, branch logs, and Neovim editing. |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists open GitHub, GitLab, and self-hosted PRs/MRs and issues with checks in a Herdr side pane to merge, close, or run agent review and fixes. |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks Claude Code and Codex sidebar rows with open, merged, or closed PR icons via gh and adds a Changes PR split and workspace/session tree. |
| [**inlet/herdr-issue-progress**](https://github.com/inlet/herdr-issue-progress) | 1 | Draws a live GitHub issue acceptance-criteria progress bar and herdr-core (hc) agent status in a split pane above a Claude Code session in the Herdr app. Links worktree branches to GitHub issues and updates progress as criteria are checked off. |
| [**hamzahraihan/herdr-git-tab**](https://github.com/hamzahraihan/herdr-git-tab) | 0 | Opens a Herdr TUI tab with a GitHub terminal UI that shows seven panes in one view. |
| [**ldangelo/herdr-dash**](https://github.com/ldangelo/herdr-dash) | 0 | Opens gh-dash in a popup dialog scoped to the focused pane's repository in both Herdr TUI and the Herdr app. Reuses the running gh-dash session on repeat presses and closes cleanly when exited. |

### File managers, link openers and in-pane previews

*7 projects. Extract paths and links from panes or transcripts, embed split-pane browsers, and preview diagrams or images.*

| Project | Stars | What it does |
|---|--:|---|
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Scans Herdr, tmux, or Rex viewports for disk-verified file:line paths and URLs, picking targets in a Television popup to open in a side split. |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 50 | Embeds a Rust Chrome split for Claude Code, Codex, OpenCode, or Pi, intercepting local/LAN links and exposing console, network, and screenshots. |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 8 | Pulls paths and URLs from panes or Claude Code JSONL transcripts into an fzf popup or herdr-app mod to open in browsers, editors, or Finder. |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Watches Claude Code and Codex transcripts to render live Mermaid diagrams and images offline via Kitty graphics or Chromium with zoom and pan. |
| [**dmazlum/herdr-fleece**](https://github.com/dmazlum/herdr-fleece) | 3 | Frames the last answer of a Claude Code or Codex agent as rendered Markdown, then copies, saves or sends it. A dock pane lists edited files and the code, commands, paths and links from recent turns, and one key copies or opens each. |
| [**jellespijker/herdr-diagrams**](https://github.com/jellespijker/herdr-diagrams) | 1 | Renders Mermaid, PlantUML, Structurizr, D2, and Graphviz diagrams from coding agents as images in a split pane. Uses the Kitty graphics protocol and works with Claude Code, Codex, opencode, and other agents that run shell commands. |
| [**hanafsky/Kura**](https://github.com/hanafsky/Kura) | 0 | Opens a Rust two-pane terminal file manager with Vim keybindings, file previews, and SFTP browsing in a Herdr TUI split or popup. Also detects Herdr TUI sockets and herdr-core terminals to integrate with adjacent coding agents. |

### Pane navigation, tiled overviews and keybinding helpers

*4 projects. Utilities for navigating panes and workspaces, focusing pane links, and learning Herdr shortcuts.*

| Project | Stars | What it does |
|---|--:|---|
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Tracks Herdr key-vs-mouse usage with missed-hotkey toasts, a Learn these progress panel, one-click key binding, and a collapsed shortcut sheet. |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | Maps Ctrl+H/J/K/L for prefix-free pane jumps, wraps Ctrl+J/K from grid edges into sidebar workspaces, and shows a top-right position toast. |
| [**CodeForBreakfast/herdr-pane-links**](https://github.com/CodeForBreakfast/herdr-pane-links) | 0 | Focuses panes across tabs and workspaces when you Ctrl-click herdr.invalid URLs from HERDR_PANE_ID, with host/session scope and error toasts. |
| [**jlapenna/dev · herdr/overview**](https://github.com/jlapenna/dev/tree/main/herdr/overview) | 0 | Shows a live grid of every Herdr TUI agent in one tab, across the local session and saved machines, in overview or live-attach mode. Installs with herdr plugin install jlapenna/dev/herdr/overview. |

### Sidebar agent grouping, attention and approval overlays

*9 projects. Sidebar trees, fleet overlays, and monitors group agents by workspace and surface waiting, failed, or approval prompts.*

| Project | Stars | What it does |
|---|--:|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Groups Claude Code and Codex CLI sessions under workspace and worktree trees in a JS sidebar with sticky done/question cues and 3 idle tiers. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Opens Go diff, document, and approval prompts for Claude Code and Codex, emitting OSC 7501 cues and sending comments, answers, and approvals. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Surfaces Field Status and agents needing attention in a Python TUI tab or hc desktop pane, jumping to panes or launching new agents via CLI. |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Tracks slow zsh/bash/fish commands in Rust across TUI and desktop sidebars with timers, sticky errors, 20s auto-clear, and keylock 🔒 badges. |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Renders a Rust workspace fleet view and Claude Code/Codex session graphs in overlays, splits, or tabs with a failure lens and focus restore. |
| [**maedana/herdr-agents-status**](https://github.com/maedana/herdr-agents-status) | 2 | Displays Herdr TUI agent states in an always-on-top overlay, highlighting blocked and finished agents. |
| [**bahadiraraz/herdr-groups**](https://github.com/bahadiraraz/herdr-groups) | 1 | Groups the Herdr TUI sidebar agent list under collapsible workspace headers with status sorting and per-workspace agent counts. Includes an optional settings popup in English and Turkish, workspace icons, and active-workspace filtering. |
| [**Nepiii/herdr-radar-continuity**](https://github.com/Nepiii/herdr-radar-continuity) | 0 | Continues hhdebb/herdr-radar for Herdr TUI by grouping agent rows under project and worktree trees with sticky done and waiting indicators, idle fading, and second-level activity timers. Adds an animated running state for background checks and jobs and migrates existing herdr-radar settings automatically. |
| [**aron98/omac-herdr**](https://github.com/aron98/omac-herdr) | 0 | Runs omac-sandboxed Claude Code and OpenCode agents in Herdr TUI, herdr-core, and the Herdr app while surfacing sandbox approval prompts inside Herdr, including over SSH. Keeps restored sessions inside the sandbox and marks sandboxed agents in the sidebar. |

### Automatic tab and workspace namers

*6 projects. Tools that rename Herdr tabs, panes, and workspaces from Git branches, processes, session titles, or AI summaries.*

| Project | Stars | What it does |
|---|--:|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 308 | Derives Herdr tab and pane titles via a Go plugin from Git branches, processes, or agent topics for 6 agents with no LLM, keeping custom names. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Summarizes pane tasks to name local/remote tabs and workspaces via Pi, OpenCode, or OpenAI-compatible APIs and local rules in a Bun LaunchAgent. |
| [**zee-sh/herdr-auto-rename**](https://github.com/zee-sh/herdr-auto-rename) | 0 | Renames single-agent Herdr tabs and pane border labels from Claude Code /rename session titles via Go hooks and a pane.updated socket watcher. |
| [**cokekitten/pi-recap**](https://github.com/cokekitten/pi-recap) | 0 | Generates AI recap titles on /recap or idle in a TypeScript Pi extension, syncing session, Herdr, hc, and tmux labels with 8s-backoff failover. |
| [**rstacruz/omp-rename-workspace**](https://github.com/rstacruz/omp-rename-workspace) | 0 | Renames unnamed Oh My Pi workspaces and tabs automatically after the first conversation turn across Paseo, the Herdr app, and Herdr TUI. Also adds a `/rename-workspace` slash command for on-demand renaming. |
| [**maloqab/neatstack**](https://github.com/maloqab/neatstack) | 0 | Provides an agent skill that inspects live terminal tabs, names generic default tabs, and sorts sessions into clean spaces across the Herdr app (herdr-app + hc), Herdr TUI, Rex, and tmux without interrupting running processes. Previews a Before-and-After table before applying changes. |

### Quota, context and system resource monitors

*7 projects. Sidebar meters, status bars, and panes track agent context, provider quotas, API spend, and system CPU, RAM, or disk.*

| Project | Stars | What it does |
|---|--:|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Tracks pane context %, cache hit rates, 5h/7d/30d quotas, toast warnings, and PAYG API spend in Go from local logs every 15s or per turn. |
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 34 | Measures per-space CPU% and RAM%, battery, and disk every 5s in Rust on Linux, macOS, and Windows, folding worktrees into parent totals. |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 1 | Groups context into <25%/25–50%/>50% pills in a 32px panel with hover token counts and click-to-jump using Python stdlib dock.py. |
| [**EMRahman/herdr-usage-monitor**](https://github.com/EMRahman/herdr-usage-monitor) | 0 | Pins allowance % and reset badges, opening a Cmd+U modal with pace burndown and D/W/M/Y token charts from local logs in TypeScript/Bun. |
| [**CarlosPlasencia/agent-limits**](https://github.com/CarlosPlasencia/agent-limits) | 0 | Tracks Claude Code and Codex 5-hour and 7-day subscription limits and reset countdowns across a CLI, Herdr TUI plugin, Herdr app window mod, and macOS menu bar app. Sends macOS notifications when windows cross thresholds or reset. |
| [**gio1612/herdr-pitwall**](https://github.com/gio1612/herdr-pitwall) | 0 | Displays live Claude Code telemetry styled as an F1 pit-wall timing screen in a Herdr TUI plugin pane or Herdr app mod. Tracks context usage, prompt-cache warmth, 5-hour and weekly limits, token cost, subagents, and tool timings from local transcripts. |
| [**luongnv89/mcc-herdr-plugin**](https://github.com/luongnv89/mcc-herdr-plugin) | 0 | Shows the 5-hour and weekly Claude Code usage of every mcc account in a Herdr pane under the agent list. Includes a Herdr app mod. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
