# Awesome Herdr: Worktrees, sessions, editors and terminal

The full list for domain 5 of [Awesome Herdr](../README.md#5-worktrees-sessions-editors-and-terminal), ordered by GitHub stars.

- [Neovim, Vim and terminal-editor setups (9)](#neovim-vim-and-terminal-editor-setups)
- [VS Code, Emacs, Obsidian and prompt-editor bridges (5)](#vs-code-emacs-obsidian-and-prompt-editor-bridges)
- [Workspace pickers and session managers (9)](#workspace-pickers-and-session-managers)
- [Declarative workspace and project launchers (4)](#declarative-workspace-and-project-launchers)
- [Workspace restore, agent resume and session forks (12)](#workspace-restore-agent-resume-and-session-forks)
- [Herdr TUI plugin collections (5)](#herdr-tui-plugin-collections)
- [Git worktree and multi-repo workspace tools (7)](#git-worktree-and-multi-repo-workspace-tools)
- [Live diff reviewers and turn checkpoints (5)](#live-diff-reviewers-and-turn-checkpoints)
- [Git status, pull request and issue panels (6)](#git-status-pull-request-and-issue-panels)
- [File managers, path hints and reply capture (4)](#file-managers-path-hints-and-reply-capture)
- [Markdown, diagram and browser previews (4)](#markdown-diagram-and-browser-previews)
- [Pane navigation, tiled overviews and keybinding helpers (5)](#pane-navigation-tiled-overviews-and-keybinding-helpers)
- [Sidebar agent grouping and attention overlays (7)](#sidebar-agent-grouping-and-attention-overlays)
- [Workspace marks, themes and approval prompts (6)](#workspace-marks-themes-and-approval-prompts)
- [Automatic tab and workspace namers (5)](#automatic-tab-and-workspace-namers)
- [Subscription quota and context monitors (6)](#subscription-quota-and-context-monitors)
- [System resource and custom status displays (4)](#system-resource-and-custom-status-displays)

---

## 5. Worktrees, sessions, editors and terminal

*103 projects. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.*

### Neovim, Vim and terminal-editor setups

*9 projects. Plugins, pane navigators and terminal setups that connect Vim or Neovim with Herdr panes and agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 395 | Opens a persistent Neovim sidebar in Herdr with file search and annotations that can be sent to agents. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 118 | Ports vim-tmux-navigator behavior to Herdr. Direction keys move within Vim or Neovim until an edge is reached, then shift focus to the adjacent Herdr pane based on the pane's foreground process. |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 34 | Runs a background Neovim daemon whose splits, focusable floats, and tab pages open as real terminal panes across Herdr TUI, the Herdr app, Rex, tmux, and Zellij. Shares buffers, registers, undo history, and language servers across attached terminals. |
| [**nettlesh/dotfiles**](https://github.com/nettlesh/dotfiles) | 19 | Personal Alacritty, Fish, Herdr, and Neovim dotfiles with workspace navigation and agent-dispatch configuration. |
| [**nwiizo/signalbox.nvim**](https://github.com/nwiizo/signalbox.nvim) | 6 | Controls persistent Herdr coding agents from Neovim with an attention-focused interface. |
| [**nwiizo/herdr.nvim**](https://github.com/nwiizo/herdr.nvim) | 6 | Provides a Neovim floating attention board and control surface for persistent Herdr TUI agents across local and saved SSH machines. Supports ephemeral output previews, cross-space terminal attach, resume pickers, and sending files, selections, or LSP diagnostics as agent context. |
| [**takagiy/herdr-core.nvim**](https://github.com/takagiy/herdr-core.nvim) | 1 | Runs a Neovim-based TUI client for herdr-core that organizes terminal and coding-agent sessions into repository spaces with live status icons, OS notifications, and automatic cwd syncing. Restores terminal layouts across Neovim restarts and resumes agent conversations for Claude Code, Codex, Pi, OpenCode, and other CLIs. |
| [**mirkobozzetto/dotfiles**](https://github.com/mirkobozzetto/dotfiles) | 1 | A macOS terminal setup using Ghostty with tmux or Herdr, Neovim, and routing that brings the user to whichever coding agent needs attention. |
| [**xiechao06/herdr-app-navigation**](https://github.com/xiechao06/herdr-app-navigation) | 0 | Pairs a Herdr app mod with a Neovim plugin so Ctrl+h/j/k/l moves between Neovim splits until reaching an edge and then shifts focus to adjacent Herdr desktop app panes. Forwards navigation keys to Neovim when focused and falls back to pane movement in shells and agents. |

### VS Code, Emacs, Obsidian and prompt-editor bridges

*5 projects. Extensions and external editor apps that control Herdr spaces, agents and prompts from outside the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 4 | Adds a three-pane Herdr workbench inside Emacs with a spaces and agents sidebar, an embedded Herdr terminal, and a toggleable Overview, Changes, and Files drawer. Supports directional window navigation, fuzzy jumping to attention-needing agents, and ghostel, vterm, or eat backends. |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Edits prompts in a Linux desktop app and sends them to terminal agents running in Herdr, tmux, or Orca. |
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 2 | Opens Herdr TUI or herdr-core agents as live terminal tabs in Obsidian and renders Claude Code sessions in a native view. |
| [**mxprshn/herdr_vsx**](https://github.com/mxprshn/herdr_vsx) | 1 | Brings Herdr spaces, `herdr-core` terminals, and live coding agents into the VS Code sidebar and Explorer. Attaches persistent agent terminals as editor tabs, surfaces attention badges and macOS notifications, and launches new spaces and agents from the editor. |
| [**phine-apps/herdr-collie**](https://github.com/phine-apps/herdr-collie) | 0 | Bridges VS Code and Herdr to orchestrate AI agents, Git worktrees, and context sharing directly from the editor. |

### Workspace pickers and session managers

*9 projects. Searchable pickers, host menus and cross-multiplexer managers for jumping between Herdr workspaces and sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 53 | A sesh-style Herdr workspace picker with zoxide integration for creating workspaces from frequently used directories. |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 24 | Displays sessions and coding agents across tmux, Zellij, and Herdr in a zero-dependency Python sidebar and fullscreen dashboard. Supports live previews, one-key jumping, and creating, renaming, or killing sessions. |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 17 | Searches live workspace metadata, pane output, and optional archived conversations across the Herdr TUI and app, then jumps to or resumes a match. |
| [**0xyg3n/Daedalus**](https://github.com/0xyg3n/Daedalus) | 6 | Manages existing Herdr TUI sessions alongside native terminals and tmux in a Rust workspace manager. |
| [**wraithyy/herdr-waypoint**](https://github.com/wraithyy/herdr-waypoint) | 2 | Saves frequently used project directories as named waypoints in a small text file and opens them as new Herdr workspaces through fzf. |
| [**xheisenbugx/herdr-sesh**](https://github.com/xheisenbugx/herdr-sesh) | 2 | Manages Herdr workspaces with a sesh-inspired interface. |
| [**dkarter/vellum**](https://github.com/dkarter/vellum) | 2 | Opens a customizable menu for Herdr TUI and other terminal multiplexers, with session and agent pickers. |
| [**EkeMinusYou/herdr-launcher**](https://github.com/EkeMinusYou/herdr-launcher) | 1 | Launches frequent commands and jumps between panes and spaces from a searchable picker with live terminal previews. Ships a Go picker for Herdr TUI and a native Launcher mod for the Herdr app. |
| [**ecylmz/herdr-hosts**](https://github.com/ecylmz/herdr-hosts) | 1 | Opens a hierarchical SSH host picker in Herdr TUI that reads folders, notes and connection details from ~/.ssh/config and opens the chosen host in its own tab. |

### Declarative workspace and project launchers

*4 projects. Config-driven launchers that open predefined tabs, panes, project scripts and dev servers in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**ck3mp3r/laio-cli**](https://github.com/ck3mp3r/laio-cli) | 42 | Manages flexbox-inspired multi-window and multi-pane terminal layouts from YAML configurations with Tera templates and lifecycle hooks. Supports tmux natively alongside experimental Herdr, Rex, and Zellij backends. |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Discovers VS Code tasks and project commands such as npm and Cargo scripts and launches them in Herdr TUI tabs or panes. |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Launches tmuxinator-style project configurations into tmux sessions, Herdr TUI workspaces, or Herdr desktop spaces. |
| [**yordanbuilds/rig**](https://github.com/yordanbuilds/rig) | 0 | Starts a project stack in Herdr TUI with configured tabs, panes, and dependent processes. |

### Workspace restore, agent resume and session forks

*12 projects. Tools that save and restore Herdr layouts, hibernate or auto-resume idle agents, and fork conversations into new panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 52 | Imports Herdr workspaces into Rex with their tabs, splits, folders, and agent conversations. |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 11 | Saves the programs, working directories, layouts and agent conversations in your panes, then relaunches them after a Herdr restart from retained snapshots or reusable named workspaces. Runs as a Herdr TUI plugin and as a Herdr app mod with a dialog for saving and relaunching. |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free memory and resumes them in the same Herdr TUI pane. |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Saves Herdr workspace layouts and commands for later restoration through an fzf picker. |
| [**hmu332233/herdr-agent-restart**](https://github.com/hmu332233/herdr-agent-restart) | 3 | Restarts an idle Claude Code, Codex, Grok, or AGY agent in the same Herdr pane and resumes its session. |
| [**emiwltz/pi-personal**](https://github.com/emiwltz/pi-personal) | 3 | Runs a persistent personal Pi coding agent inside herdr-core that restarts automatically after crashes or reboots and is managed through the pp terminal menu. Lets you steer runs, switch models, and exchange files over a built-in Telegram channel. |
| [**matthewjfberry/herdr-claude-resume**](https://github.com/matthewjfberry/herdr-claude-resume) | 1 | Reopens Claude Code conversations in their Herdr terminals after a reboot. Ships as a Herdr app mod plus a Claude Code plugin with hooks. |
| [**crstian19/herdr-focus-resume**](https://github.com/crstian19/herdr-focus-resume) | 0 | Resumes coding-agent panes lazily when focused instead of launching all agents at once on Herdr TUI or herdr-core restarts. Keeps idle panes as lightweight shells until selected across Claude Code, Codex, Pi, OpenCode, omp, and Kimi. |
| [**pandore/herdr-sleep**](https://github.com/pandore/herdr-sleep) | 0 | Puts idle Claude Code agents to sleep after a day and leaves a summary page in the tab; Enter resumes the same conversation. Summaries are in Ukrainian and the plugin is beta. |
| [**calebcauthon/handoff**](https://github.com/calebcauthon/handoff) | 0 | Copies a Claude Code conversation from one pane and pastes it as a fork into another pane or a new split. Ships as a Herdr TUI plugin and as a Herdr app mod. |
| [**gpxl-dev/pi-herdr-split**](https://github.com/gpxl-dev/pi-herdr-split) | 0 | Opens parallel forked Pi sessions in Herdr panes and tabs. |
| [**rawhsejar/herdr-session-restore**](https://github.com/rawhsejar/herdr-session-restore) | 0 | Records which Claude Code, Codex, or Cursor Agent session runs in each Herdr app terminal and types its resume command into shells recovered after a reboot. Includes a macOS launchd watcher that detects resumed sessions and reports Cursor status. |

### Herdr TUI plugin collections

*5 projects. Multi-plugin repositories that bundle Herdr TUI utilities for agent management, Git views and notifications.*

| Project | Stars | What it does |
|---|--:|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Collects Herdr TUI plugins for agent inboxes, command palettes, Git views, project running and zen mode. |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Bundles bash plugins for guiding many agents: an agent inbox, issue dispatch, fleet board, landing review, second opinion, stuck detector, and worktree cleanup. Includes Herdr app mods and a hub popup with live counts. |
| [**programmarchy/herdr-plugins**](https://github.com/programmarchy/herdr-plugins) | 0 | Collects two Herdr TUI plugins: ambient sound cues for Claude Code and Codex on macOS, and an email bridge that forwards AgentMail messages to a workspace tab. |
| [**GroepOnline/herdr-plugins**](https://github.com/GroepOnline/herdr-plugins) | 0 | A mirrored Herdr plugin collection migrated from OnlineChefGroep/herdr-plugins. |
| [**programmarchy/herdr-config**](https://github.com/programmarchy/herdr-config) | 0 | Collects two standalone Herdr TUI plugins, Ambient Sound for macOS Claude Code and Codex audio cues and Email Bridge for routing AgentMail messages into panes. Also includes shareable Herdr app program icons for Claude and Codex. |

### Git worktree and multi-repo workspace tools

*7 projects. Helpers that spin up Git worktrees or multi-repo universes as ready-to-run Herdr workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**dkarter/hwt**](https://github.com/dkarter/hwt) | 3 | Creates configured Git worktrees and Herdr TUI workspaces, with dependency setup, isolated ports, and pull-request checkout support. |
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Installs a global git post-checkout hook and companion Herdr app panel to copy ignored files like .env and run per-repository setup commands on every new worktree. |
| [**bfreed/herdr-corral**](https://github.com/bfreed/herdr-corral) | 1 | Creates Git worktrees with environment files, dependencies, and Herdr TUI tabs for agents and development servers. |
| [**cirdes/herdr-reviewq**](https://github.com/cirdes/herdr-reviewq) | 1 | Creates a git worktree and Herdr workspace for each GitHub pull request that requests your review, runs the repo setup commands and removes the worktree after the PR leaves your queue. Adds a Herdr TUI panel with pending reviews, worktree state and CI; panel text is in Portuguese. |
| [**steig/worktender**](https://github.com/steig/worktender) | 1 | Creates an isolated Git worktree and Herdr agent session for a GitHub issue. One command handles the branch, worktree, agent launch, and final cleanup. |
| [**gregorgebhardt/worktrunk-herdr.zsh**](https://github.com/gregorgebhardt/worktrunk-herdr.zsh) | 1 | Opens Worktrunk worktrees as Herdr TUI spaces through Zsh commands. |
| [**multiversectl/herdr-plugin**](https://github.com/multiversectl/herdr-plugin) | 1 | Connects `multiversectl` multi-repository universes to both the Herdr app (a Universes side panel with gem rings and service controls) and Herdr TUI (universe picker, status popup, and sidebar tokens). Opens each universe as a workspace and individual repositories as tabs. |

### Live diff reviewers and turn checkpoints

*5 projects. In-pane diff viewers and checkpoint tools for reviewing and annotating agent edits turn by turn.*

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 974 | Reviews code diffs, files, and plans in a terminal UI with inline line annotations that pipe back to coding agents. Ships Claude Code, Codex, OpenCode, and Pi plugins that launch revdiff as a Herdr TUI tab or split or a Herdr app overlay. |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Shows changes from each agent turn for incremental diff review in Herdr TUI. |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Creates Hunk review checkpoints at Herdr agent turn boundaries so users can review changes since the previous turn. |
| [**derangga/herdr-review-annotate**](https://github.com/derangga/herdr-review-annotate) | 0 | Reviews a diff in a Herdr pane, lets you comment on lines, and sends the comments to Claude Code. Installs a prebuilt binary with checksum verification. |
| [**spoj/pi-show-herdr**](https://github.com/spoj/pi-show-herdr) | 0 | Opens a copy of a text file in an editor inside a Herdr TUI tab and returns the resulting diff to Pi. |

### Git status, pull request and issue panels

*6 projects. Source-control dashboards, PR badges and repository issue boards embedded in Herdr panes.*

| Project | Stars | What it does |
|---|--:|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 144 | Monitors branches, worktrees, diffs, stashes, and commits across multiple Git repositories from a terminal dashboard and VS Code extension. Detects live Herdr TUI, Herdr app, and herdr-core agent sessions and opens or focuses their panes and tabs. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 65 | Reviews Git status and diffs, edits files in Neovim, stages or discards hunks, and commits from a Herdr panel. |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists the open pull requests and issues of the current repo in a Herdr side pane, with review state, checks, and labels. Works with GitHub, GitLab, and self-hosted instances. |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks each Claude Code or Codex pane in Herdr with the pull requests its session touched as open, merged or closed icons. Adds a Changes panel and a workspace, worktree and session tree. |
| [**hamzahraihan/herdr-git-tab**](https://github.com/hamzahraihan/herdr-git-tab) | 0 | Opens a Herdr TUI tab with a GitHub terminal UI that shows seven panes in one view. |
| [**ldangelo/herdr-dash**](https://github.com/ldangelo/herdr-dash) | 0 | Opens gh-dash in a popup dialog scoped to the focused pane's repository in both Herdr TUI and the Herdr app. Reuses the running gh-dash session on repeat presses and closes cleanly when exited. |

### File managers, path hints and reply capture

*4 projects. Terminal file managers, path and URL extractors, and tools for capturing agent replies.*

| Project | Stars | What it does |
|---|--:|---|
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 71 | Finds visible file paths and web links on the terminal screen, lets the user select one with fuzzy search, and opens it in a separate split without disturbing the main pane. |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 8 | Extracts file paths and URLs from recent pane output and Claude Code transcripts, then presents them in a fuzzy finder for quick opening. |
| [**dmazlum/herdr-fleece**](https://github.com/dmazlum/herdr-fleece) | 2 | Frames the last answer of a Claude Code or Codex agent as rendered Markdown, then copies, saves or sends it. A dock pane lists edited files and the code, commands, paths and links from recent turns, and one key copies or opens each. |
| [**hanafsky/Kura**](https://github.com/hanafsky/Kura) | 0 | Opens a Rust two-pane terminal file manager with Vim keybindings, file previews, and SFTP browsing in a Herdr TUI split or popup. Also detects Herdr TUI sockets and herdr-core terminals to integrate with adjacent coding agents. |

### Markdown, diagram and browser previews

*4 projects. Split-pane viewers that render Markdown, Mermaid and architecture diagrams, or live web pages beside agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 49 | Opens browser previews beside coding agents in Herdr and shares console errors, network requests, screenshots, and selected page content. |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Shows live Mermaid diagram previews for Claude Code and Codex output inside Herdr. |
| [**azihsoyn/herdfold**](https://github.com/azihsoyn/herdfold) | 1 | Reads Markdown, EPUB, diffs and other long text as facing pages split across two Herdr panes, with a shelf of books, bookmarks, notes, search and an ask-the-agent key. Shows one page at a time outside Herdr. |
| [**jellespijker/herdr-diagrams**](https://github.com/jellespijker/herdr-diagrams) | 1 | Renders Mermaid, PlantUML, Structurizr, D2, and Graphviz diagrams from coding agents as images in a split pane. Uses the Kitty graphics protocol and works with Claude Code, Codex, opencode, and other agents that run shell commands. |

### Pane navigation, tiled overviews and keybinding helpers

*5 projects. Utilities for moving across panes, tiling live agent grids and learning Herdr shortcuts.*

| Project | Stars | What it does |
|---|--:|---|
| [**cskwork/herdr-cheatsheet**](https://github.com/cskwork/herdr-cheatsheet) | 4 | Summarizes Herdr TUI keybindings and CLI commands in a printable cheatsheet with an agent setup prompt. |
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Coaches Herdr app keyboard shortcuts by toasting the missed hotkey whenever you navigate spaces, tabs, or panes with the mouse. Tracks key-versus-mouse counts, ranks shortcuts to learn, and lets you bind unused actions from one panel. |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | An early navigation plugin designed to move with Ctrl+h/j/k/l across Herdr panes and wrap at workspace boundaries. |
| [**CodeForBreakfast/herdr-pane-links**](https://github.com/CodeForBreakfast/herdr-pane-links) | 0 | Focuses a Herdr TUI pane when you Ctrl-click a herdr.invalid pane link. Lets an agent hand you a link to its own pane instead of written directions. |
| [**jlapenna/dev · herdr/overview**](https://github.com/jlapenna/dev/tree/main/herdr/overview) | 0 | Shows a live grid of every Herdr TUI agent in one tab, across the local session and saved machines, in overview or live-attach mode. Installs with herdr plugin install jlapenna/dev/herdr/overview. |

### Sidebar agent grouping and attention overlays

*7 projects. Sidebar trees, overlays and fleet views that group agents by project and surface blocked or waiting sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 212 | Shows agent activity in the Herdr TUI sidebar, grouping workspaces and worktrees and highlighting waiting or stale sessions. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 76 | Shows which Herdr agents need attention and lets users jump to panes or start agents. |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Adds a live sidebar progress for slow shell commands, not just coding agents. |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Shows Claude Code and Codex session graphs and a fleet view for Herdr TUI agents. |
| [**maedana/herdr-agents-status**](https://github.com/maedana/herdr-agents-status) | 2 | Displays Herdr TUI agent states in an always-on-top overlay, highlighting blocked and finished agents. |
| [**bahadiraraz/herdr-groups**](https://github.com/bahadiraraz/herdr-groups) | 1 | Groups the Herdr TUI sidebar agent list under collapsible workspace headers with status sorting and per-workspace agent counts. Includes an optional settings popup in English and Turkish, workspace icons, and active-workspace filtering. |
| [**Nepiii/herdr-radar-continuity**](https://github.com/Nepiii/herdr-radar-continuity) | 0 | Continues hhdebb/herdr-radar for Herdr TUI by grouping agent rows under project and worktree trees with sticky done and waiting indicators, idle fading, and second-level activity timers. Adds an animated running state for background checks and jobs and migrates existing herdr-radar settings automatically. |

### Workspace marks, themes and approval prompts

*6 projects. Plugins that tag workspaces with notes or colors, theme Herdr TUI, and surface sandbox or command approval prompts.*

| Project | Stars | What it does |
|---|--:|---|
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 109 | Shows agent review and approval prompts in the terminal and reports attention status to the Herdr app through OSC 7501. |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Adds Flexoki light and dark themes to Herdr TUI, including an automatic appearance option. |
| [**geshido/icomark**](https://github.com/geshido/icomark) | 1 | Marks Herdr TUI tabs with workflow status and optional comments through keybindings or scripts. |
| [**EdJ/wsp**](https://github.com/EdJ/wsp) | 0 | Tracks projects, tasks, notes, and tags alongside live Herdr workspaces and publishes the combined context to the sidebar. |
| [**hodkovickybuh/herdr-colors**](https://github.com/hodkovickybuh/herdr-colors) | 0 | Adds workspace color coding and agent attention indicators to a Herdr TUI fork. |
| [**aron98/omac-herdr**](https://github.com/aron98/omac-herdr) | 0 | Runs omac-sandboxed Claude Code and OpenCode agents in Herdr TUI, herdr-core, and the Herdr app while surfacing sandbox approval prompts inside Herdr, including over SSH. Keeps restored sessions inside the sandbox and marks sandboxed agents in the sidebar. |

### Automatic tab and workspace namers

*5 projects. Tools that rename Herdr tabs and workspaces from AI summaries or active agent session titles.*

| Project | Stars | What it does |
|---|--:|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 307 | Updates Herdr tab titles automatically based on active workspace tasks to keep development contexts organized. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 77 | Uses a lightweight LLM to derive short workspace and tab names from pane activity, replacing generic numbers or directory labels with current task summaries. |
| [**zee-sh/herdr-auto-rename**](https://github.com/zee-sh/herdr-auto-rename) | 0 | Names Herdr tabs and pane borders after each agent's session name, live, including Claude Code's /rename. Includes Herdr app mods. |
| [**cokekitten/pi-recap**](https://github.com/cokekitten/pi-recap) | 0 | Summarizes recent activity and can synchronize session titles with Herdr or tmux. |
| [**rstacruz/omp-rename-workspace**](https://github.com/rstacruz/omp-rename-workspace) | 0 | Renames unnamed Oh My Pi workspaces and tabs automatically after the first conversation turn across Paseo, the Herdr app, and Herdr TUI. Also adds a `/rename-workspace` slash command for on-demand renaming. |

### Subscription quota and context monitors

*6 projects. Sidebar meters, tab-bar gauges and telemetry panes tracking provider rate limits, token costs and context usage.*

| Project | Stars | What it does |
|---|--:|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 69 | Shows context meters and provider rate limits for agents running in Herdr. |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 1 | Adds one sidebar row per Claude Code, Codex, or Antigravity CLI agent with its context-window use, from a single dependency-free Python file. Sidebar configuration can turn readings above 50% red. |
| [**EMRahman/herdr-usage-monitor**](https://github.com/EMRahman/herdr-usage-monitor) | 0 | Shows percent of subscription allowance remaining in the Herdr tab bar, with a modal for limits and reset countdowns. Covers Claude Code, Codex, Cursor, Grok, Copilot, and more. |
| [**CarlosPlasencia/agent-limits**](https://github.com/CarlosPlasencia/agent-limits) | 0 | Tracks Claude Code and Codex 5-hour and 7-day subscription limits and reset countdowns across a CLI, Herdr TUI plugin, Herdr app window mod, and macOS menu bar app. Sends macOS notifications when windows cross thresholds or reset. |
| [**gio1612/herdr-pitwall**](https://github.com/gio1612/herdr-pitwall) | 0 | Displays live Claude Code telemetry styled as an F1 pit-wall timing screen in a Herdr TUI plugin pane or Herdr app mod. Tracks context usage, prompt-cache warmth, 5-hour and weekly limits, token cost, subagents, and tool timings from local transcripts. |
| [**luongnv89/mcc-herdr-plugin**](https://github.com/luongnv89/mcc-herdr-plugin) | 0 | Shows the 5-hour and weekly Claude Code usage of every mcc account in a Herdr pane under the agent list. Includes a Herdr app mod. |

### System resource and custom status displays

*4 projects. Status bars and mini dashboards showing machine or per-workspace CPU, memory and disk usage.*

| Project | Stars | What it does |
|---|--:|---|
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 34 | Shows Linux CPU and memory use per Herdr workspace relative to total capacity. |
| [**satoshi-hashimoto52/herdr-custom**](https://github.com/satoshi-hashimoto52/herdr-custom) | 0 | Extends Herdr with custom UI elements, status indicators, and resource usage displays. |
| [**matheuseabra/mbtop**](https://github.com/matheuseabra/mbtop) | 0 | Provides a tiny, minimal system monitor built to rendered as small herdr/tmux dashboard panes. |
| [**FaintGhost/herdr-system-stats**](https://github.com/FaintGhost/herdr-system-stats) | 0 | Shows whole-machine CPU, RAM, and disk usage in the Herdr TUI top bar with a switchable percentage or used-total display and an optional live detail pane. |

---

Looking for Herdr v1 (TUI) plugins? They are kept separately in [catalog/v1/](v1/) and listed at the bottom of the [README](../README.md#herdr-v1-tui-plugins).
