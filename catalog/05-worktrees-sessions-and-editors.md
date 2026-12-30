# Awesome Herdr: Worktrees, sessions, editors and terminal

The full list for domain 5 of [Awesome Herdr](../README.md#5-worktrees-sessions-editors-and-terminal), ordered by GitHub stars. Browse interactively in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5).

- [Neovim, Vim and terminal-editor setups (14)](#neovim-vim-and-terminal-editor-setups)
- [VS Code, Emacs, Obsidian and prompt-editor bridges (31)](#vs-code-emacs-obsidian-and-prompt-editor-bridges)
- [Workspace pickers, launchers and session managers (29)](#workspace-pickers-launchers-and-session-managers)
- [Workspace restore, agent resume and session forks (59)](#workspace-restore-agent-resume-and-session-forks)
- [Multi-plugin bundles, icons and themes (5)](#multi-plugin-bundles-icons-and-themes)
- [Git worktree and multi-repo workspace tools (23)](#git-worktree-and-multi-repo-workspace-tools)
- [Live diff reviewers and turn checkpoints (10)](#live-diff-reviewers-and-turn-checkpoints)
- [Git status, pull request and issue panels (8)](#git-status-pull-request-and-issue-panels)
- [File managers, link openers and in-pane previews (22)](#file-managers-link-openers-and-in-pane-previews)
- [Pane navigation, tiled overviews and keybinding helpers (6)](#pane-navigation-tiled-overviews-and-keybinding-helpers)
- [Sidebar agent grouping, attention and approval overlays (10)](#sidebar-agent-grouping-attention-and-approval-overlays)
- [Automatic tab and workspace namers (10)](#automatic-tab-and-workspace-namers)
- [Quota, context and system resource monitors (12)](#quota-context-and-system-resource-monitors)

---

## 5. Worktrees, sessions, editors and terminal

*239 projects. Worktree, session, editor and terminal tools that work with herdr-core and the Herdr app.*

### Neovim, Vim and terminal-editor setups

*14 projects. Neovim and Vim plugins, pane navigators, and daemons connecting editors to Herdr panes and coding agents.*

| Project | Stars | What it does |
|---|--:|---|
| [**ChmaraX/herdr-nvim**](https://github.com/ChmaraX/herdr-nvim) | 428 | Toggles a persistent per-tab Neovim sidebar with a LazyVim-keyed tree, fuzzy picker, and review annotations sent to Pi, Claude Code, or Codex. |
| [**paulbkim-dev/vim-herdr-navigation**](https://github.com/paulbkim-dev/vim-herdr-navigation) | 117 | Routes Ctrl+h/j/k/l across Vim/Neovim wincmd splits into adjacent Herdr panes at edges via process-info with jq or herdr-app pane.go. |
| [**spiritledsoftware/neopane**](https://github.com/spiritledsoftware/neopane) | 41 | Spawns real Herdr, Rex, tmux, or Zellij panes for Neovim splits, floats, and tabs via a Rust daemon sharing buffers, registers, and LSPs. |
| [**gaxeliy/marginalis.nvim**](https://github.com/gaxeliy/marginalis.nvim) | 8 | Sends line-anchored Neovim review notes to Herdr agents through the hc CLI. |
| [**takagiy/herdr-core.nvim**](https://github.com/takagiy/herdr-core.nvim) | 3 | Manages herdr-core repo spaces in a Neovim sidebar with status icons, cwd sync, OS alerts, and restore for Claude Code, Codex, and 6 more CLIs. |
| [**kamakwazee/herdr-hypr.nvim**](https://github.com/kamakwazee/herdr-hypr.nvim) | 1 | Moves focus between Neovim splits, Herdr panes and Hyprland windows with the same directional shortcuts. |
| [**gdtknight/vim-herdr-navigator**](https://github.com/gdtknight/vim-herdr-navigator) | 0 | Moves between Vim or Neovim splits and Herdr desktop panes with the same directional shortcuts. |
| [**DanBradbury/herdr.vim**](https://github.com/DanBradbury/herdr.vim) | 0 | Lists Herdr terminals in a Vim dashboard that refreshes every five seconds through hc. |
| [**Otard95/herdr-nvim-navigator**](https://github.com/Otard95/herdr-nvim-navigator) | 0 | Moves focus between Neovim windows and Herdr panes with the same four Ctrl shortcuts. |
| [**gigovich/vimuxia**](https://github.com/gigovich/vimuxia) | 0 | Manages local and remote Herdr Core terminals and agents from Neovim. |
| [**thomasian06/herdr-nvim**](https://github.com/thomasian06/herdr-nvim) | 0 | Browses and previews Herdr Core terminals before attaching from Neovim. |
| [**luanphandinh/workspace**](https://github.com/luanphandinh/workspace) | 0 | Reattaches Neovim to persistent Herdr agents and sends selected code to their terminals. |
| [**xiechao06/herdr-app-navigation**](https://github.com/xiechao06/herdr-app-navigation) | 0 | Pairs a Herdr app mod with a Neovim plugin so Ctrl+h/j/k/l moves between Neovim splits until reaching an edge and then shifts focus to adjacent Herdr desktop app panes. Forwards navigation keys to Neovim when focused and falls back to pane movement in shells and agents. |
| [**xiechao06/herdr-prompt**](https://github.com/xiechao06/herdr-prompt) | 0 | Sends prompts from Neovim with the current line or visual selection as context to coding agents in Herdr over hc connect. Includes a built-in prompt catalog, custom Markdown prompts, an agent target picker, and an editable confirmation buffer before sending. |

### VS Code, Emacs, Obsidian and prompt-editor bridges

*31 projects. Editor plugins and prompt apps that embed, monitor, or drive Herdr agents and spaces from outside the terminal.*

| Project | Stars | What it does |
|---|--:|---|
| [**nytafar/obsidian-herdr**](https://github.com/nytafar/obsidian-herdr) | 7 | Docks a Herdr sidebar in Obsidian to launch local or SSH agents as live terminal tabs or Markdown Claude Code views with prompt queueing. |
| [**ChyuWei/herdrel**](https://github.com/ChyuWei/herdrel) | 6 | Connects Emacs to persistent Herdr Core terminals so you can send selected code to a running agent. |
| [**oatiz/herdr-sanctum**](https://github.com/oatiz/herdr-sanctum) | 5 | Embeds Herdr in Emacs via ghostel, vterm, or eat, showing live herdr.sock agent states, spaces, and Overview, Changes, and Files views. |
| [**derio-net/vscode-launchpad**](https://github.com/derio-net/vscode-launchpad) | 2 | Shows Herdr Core agent activity by host and VS Code workspace. |
| [**ethantheb/typo**](https://github.com/ethantheb/typo) | 2 | Keeps Typo’s embedded terminal sessions alive with optional Herdr Core persistence. |
| [**exviolet/sendoff**](https://github.com/exviolet/sendoff) | 2 | Composes multi-line prompts in a Tauri Linux AppImage and sends them as single Ctrl+Enter blocks to Herdr, tmux, or Orca without telemetry. |
| [**aladd04/decompr**](https://github.com/aladd04/decompr) | 1 | Splits pull requests into smaller VS Code reviews and calls a Herdr agent for guidance. |
| [**Hirozy/agent-fleet**](https://github.com/Hirozy/agent-fleet) | 1 | Manages herdr-core agents by project and Git worktree directly from Emacs. |
| [**srnnkls/herdr.el**](https://github.com/srnnkls/herdr.el) | 1 | Lets Emacs users control persistent terminals and agents through Herdr Core. |
| [**lucacicii/agent-resume-panel**](https://github.com/lucacicii/agent-resume-panel) | 1 | Links VS Code conversations to Herdr terminals and synchronizes session titles. |
| [**mxprshn/herdr_vsx**](https://github.com/mxprshn/herdr_vsx) | 1 | Brings Herdr spaces, `herdr-core` terminals, and live coding agents into the VS Code sidebar and Explorer. Attaches persistent agent terminals as editor tabs, surfaces attention badges and macOS notifications, and launches new spaces and agents from the editor. |
| [**XicuM/obsidian-herdr**](https://github.com/XicuM/obsidian-herdr) | 0 | Embeds Herdr terminals in Obsidian tabs and lets you drag files into agent sessions. |
| [**PieterNeyt/ridealong**](https://github.com/PieterNeyt/ridealong) | 0 | Follows the Claude Code agent you select in Herdr and shows its file changes inside VS Code. |
| [**sugky7302/herdr-chat**](https://github.com/sugky7302/herdr-chat) | 0 | Opens chats with Herdr agents in the VS Code sidebar alongside the project’s worktrees. |
| [**WorldInnovationsDepartment/herdr-obsidian-links**](https://github.com/WorldInnovationsDepartment/herdr-obsidian-links) | 0 | Opens Markdown paths in Obsidian when you Command-click them in a Herdr terminal. |
| [**lucacicii/herdr-bridge**](https://github.com/lucacicii/herdr-bridge) | 0 | Attaches VS Code to shared Herdr Core terminals and monitors live agent sessions. |
| [**popoffvg/miZed**](https://github.com/popoffvg/miZed) | 0 | Integrates Herdr desktop terminals into Zed's agent panel and threads sidebar. |
| [**EricMountain/vscode-agent-sessions**](https://github.com/EricMountain/vscode-agent-sessions) | 0 | Manages persistent Herdr Core agent terminals from a VS Code extension. |
| [**handlename/obsidian-plugin-session-supervisor**](https://github.com/handlename/obsidian-plugin-session-supervisor) | 0 | Starts Herdr supervisor sessions from Obsidian and reopens earlier Claude conversations. |
| [**hwei/obsidian-hc-cite**](https://github.com/hwei/obsidian-hc-cite) | 0 | Sends selected Obsidian blocks and headings directly to Herdr agent inputs. |
| [**gmarceau/emacs-bagatelle--eca-herdr-beads**](https://github.com/gmarceau/emacs-bagatelle--eca-herdr-beads) | 0 | Sends selected Emacs text to a Claude session running in Herdr. |
| [**moneylobster/herdr-core-el**](https://github.com/moneylobster/herdr-core-el) | 0 | Attaches Emacs to Herdr Core terminals through ghostel or vterm. |
| [**bunnylushington/herdr-core-mode**](https://github.com/bunnylushington/herdr-core-mode) | 0 | Manages Herdr Core workspaces and terminal sessions directly from Emacs. |
| [**smdsbz/vscode-herdr-core-sidebar**](https://github.com/smdsbz/vscode-herdr-core-sidebar) | 0 | Opens herdr-core terminals directly from the secondary sidebar in VS Code. |
| [**KoalaVim/agents-bridge**](https://github.com/KoalaVim/agents-bridge) | 0 | Shares draft prompts between editors and agents through a built-in Herdr driver. |
| [**Thrillcrazyer/Wiki**](https://github.com/Thrillcrazyer/Wiki) | 0 | Turns remote Herdr Core terminal sessions into linked Obsidian wiki notes. |
| [**wosonday/agm-gjetr-panel**](https://github.com/wosonday/agm-gjetr-panel) | 0 | Connects Obsidian's AGM sidebar to Herdr Core terminals through Gjetr's native view. |
| [**devc-tools/devc-vscode**](https://github.com/devc-tools/devc-vscode) | 0 | Brings Herdr Core spaces, agent terminals and sandbox repository cards into VS Code. |
| [**thilob97/heddle-vscode**](https://github.com/thilob97/heddle-vscode) | 0 | Dispatches Heddle tickets and wakes Herdr Core sessions from VS Code. |
| [**lemyx/harqin**](https://github.com/lemyx/harqin) | 0 | Organizes conversations by project in Emacs and reconnects to running Herdr Core terminals. |
| [**vmpartner/airherdr**](https://github.com/vmpartner/airherdr) | 0 | Brings herdr-core (hc) agent sessions and collapsible subagent trees into GoLand and other JetBrains IDEs as editor tabs. Provides customizable session launchers, status indicators, sound alerts, and right-click message, interrupt, and kill actions. |

### Workspace pickers, launchers and session managers

*29 projects. Searchable pickers, launchers, and cross-multiplexer managers for opening and switching Herdr workspaces and sessions.*

| Project | Stars | What it does |
|---|--:|---|
| [**joshmedeski/sesh**](https://github.com/joshmedeski/sesh) | 2,969 | Opens projects in Herdr desktop workspaces from the same session picker used for tmux and Rex. |
| [**fullerzz/herdr-plugin-sesh**](https://github.com/fullerzz/herdr-plugin-sesh) | 54 | Merges active workspaces, Sesh-style TOML sessions, and zoxide history to launch local or remote spaces with previews and sesh/sesh-last mods. |
| [**milanglacier/multiplexer-sidebar**](https://github.com/milanglacier/multiplexer-sidebar) | 29 | Manages sessions and Claude, Codex, OpenCode, Pi, and Gemini agents in a Python stdlib UI with previews, one-key jumping, and light/dark themes. |
| [**dmnkf/herdr-omnisearch**](https://github.com/dmnkf/herdr-omnisearch) | 20 | Queries live workspace metadata, pane output, and SQLite archives via a TUI plugin and uv app mod to jump to panes or resume archived sessions. |
| [**pkieltyka/herdr-select**](https://github.com/pkieltyka/herdr-select) | 4 | Organizes Herdr Core sessions by project in a terminal picker. |
| [**lurepos/herdr-commander**](https://github.com/lurepos/herdr-commander) | 4 | Detects .vscode/tasks.json, package.json, Cargo.toml, and Makefile tasks, expands variables, and runs them in a new tab, split, or terminal. |
| [**willfish/mux**](https://github.com/willfish/mux) | 3 | Starts tmuxinator-compatible YAML configs in tmux, Herdr TUI, or Herdr app (hc) via a 64 KB C binary linking only libyaml and libc. |
| [**therealm-tech/fil**](https://github.com/therealm-tech/fil) | 2 | Groups coding sessions by topic and lets agents open or close them through MCP. |
| [**wraithyy/herdr-waypoint**](https://github.com/wraithyy/herdr-waypoint) | 2 | Saves frequently used project directories as named waypoints in a small text file and opens them as new Herdr workspaces through fzf. |
| [**xheisenbugx/herdr-sesh**](https://github.com/xheisenbugx/herdr-sesh) | 2 | Manages Herdr workspaces with a sesh-inspired interface. |
| [**adityats2020/watcher**](https://github.com/adityats2020/watcher) | 2 | Organizes Claude Code, Antigravity, Codex, Gemini, and Copilot threads into persistent topics from a terminal cockpit, detecting live Herdr and herdr-core (hc) sessions. Automatically maps topics to Herdr workspaces and tabs and launches or focuses agent panes. |
| [**jmmaranan/ship-herdr**](https://github.com/jmmaranan/ship-herdr) | 1 | Manages Herdr Core workspaces from a terminal and restores tabs, splits and pins after you detach. |
| [**MichaelCereda/herdr-tuios**](https://github.com/MichaelCereda/herdr-tuios) | 1 | Opens Herdr Core terminals in a text interface that shares spaces and tabs with the desktop app. |
| [**lcorneliussen/omaego**](https://github.com/lcorneliussen/omaego) | 1 | Pins remote herdr-core sessions to separate launcher entries for each work profile. |
| [**ttenneb/vqro**](https://github.com/ttenneb/vqro) | 1 | Manages workspaces across terminal backends and keeps herdr-core sessions running after exit. |
| [**Ariza-ye/proj-panel**](https://github.com/Ariza-ye/proj-panel) | 1 | Finds projects from saved Herdr spaces using pane directories and folder metadata. |
| [**EkeMinusYou/herdr-launcher**](https://github.com/EkeMinusYou/herdr-launcher) | 1 | Launches frequent commands and jumps between panes and spaces from a searchable picker with live terminal previews. Ships a Go picker for Herdr TUI and a native Launcher mod for the Herdr app. |
| [**nathanmauro/herd**](https://github.com/nathanmauro/herd) | 0 | Lists sessions that need attention across Herdr, Rex and T3 Code through one command-line tool. |
| [**pedrohcmeneses/cajado**](https://github.com/pedrohcmeneses/cajado) | 0 | Searches Herdr spaces and hibernated sessions from a keyboard launcher with live previews on macOS and Linux. |
| [**Relmaur/taw-fleet**](https://github.com/Relmaur/taw-fleet) | 0 | Opens TAW site tools in new tabs within the current Herdr space. |
| [**klemengit/hop**](https://github.com/klemengit/hop) | 0 | Switches hc-tui spaces on Hyprland through a persistent keyboard-controlled picker. |
| [**klemengit/perchd**](https://github.com/klemengit/perchd) | 0 | Tracks Claude Code sessions across machines and schedules overnight runs under usage caps. |
| [**pspenano/herdr-layout**](https://github.com/pspenano/herdr-layout) | 0 | Recreates named spaces, tabs and agent shortcuts on a new Mac. |
| [**jpc4729/setup**](https://github.com/jpc4729/setup) | 0 | Finds Herdr sessions through a Mac command and installs the Workbench layout. |
| [**matthewsinclair/herdrtool**](https://github.com/matthewsinclair/herdrtool) | 0 | Opens a Herdr space using settings stored in the project itself. |
| [**cgraf78/ds**](https://github.com/cgraf78/ds) | 0 | Launches named development sessions locally or remotely using Herdr Core and hc-tui. |
| [**craftznake/knife**](https://github.com/craftznake/knife) | 0 | Labels persistent Herdr Core shells and switches between them with a fuzzy picker. |
| [**MaiMarincic/koalaty**](https://github.com/MaiMarincic/koalaty) | 0 | Organizes projects and agents in a keyboard-driven terminal interface backed by herdr-core. |
| [**wjfans/hclaude**](https://github.com/wjfans/hclaude) | 0 | Launches Claude Code inside the Herdr desktop app directly from the Windows File Explorer address bar or folder context menu. Matches the current folder to an existing Herdr space or creates a new space and forwards CLI flags. |

### Workspace restore, agent resume and session forks

*59 projects. Save and restore Herdr workspaces, hibernate idle agents, and auto-resume coding sessions across restarts.*

| Project | Stars | What it does |
|---|--:|---|
| [**pchalasani/claude-code-tools**](https://github.com/pchalasani/claude-code-tools) | 2,049 | Rebuilds Rex sessions as Herdr app spaces with a command that can preview the migration. |
| [**saaranshM/unsnooze**](https://github.com/saaranshM/unsnooze) | 250 | Resumes Herdr coding sessions automatically when provider usage limits reset. |
| [**christiandoxa/prodex**](https://github.com/christiandoxa/prodex) | 64 | Registers the active Codex conversation and working directory for restoration through OSC 7577. |
| [**pattont/RexAgentRestore**](https://github.com/pattont/RexAgentRestore) | 54 | Imports Herdr tabs, splits, folders, and chats into Rex and auto-resumes 17 coding agents after server restarts (Shell, Homebrew). |
| [**cgranier/encore**](https://github.com/cgranier/encore) | 41 | Captures local Herdr pane session IDs and restores them with Hyprland workspaces. |
| [**sparkfabrik/sparkdock**](https://github.com/sparkfabrik/sparkdock) | 25 | Resumes Claude Code and Codex in their original Herdr terminals after a reboot. |
| [**cantona/herdr-revive**](https://github.com/cantona/herdr-revive) | 17 | Saves and relaunches layouts, allowlisted programs, and 5 agent chats daemon-free via Rust TUI plugin or app mod, with TUI/app migration. |
| [**subils/Comeback**](https://github.com/subils/Comeback) | 6 | Gives Herdr Core a resume command so it can reopen a Claude Code conversation after a restart. |
| [**ozandogrultan/opencode-sesh**](https://github.com/ozandogrultan/opencode-sesh) | 5 | Searches OpenCode sessions across projects and resumes them in new Herdr spaces. |
| [**andymartinezot/avocado-park**](https://github.com/andymartinezot/avocado-park) | 5 | Parks idle Claude Code, Codex, and OpenCode sessions to free 150-500 MB each, keeping panes open to resume via a Go popup panel or CLI. |
| [**buzzer-re/Oh-My-C**](https://github.com/buzzer-re/Oh-My-C) | 4 | Opens a fork of an Oh My C coding session in a new Herdr tab or pane. |
| [**chandrasekharan98/herdr-workspace-save**](https://github.com/chandrasekharan98/herdr-workspace-save) | 4 | Snapshots tabs, splits, commands, and Claude Code chats via Python mod and TUI plugin, with pane previews and systemd pre-sleep auto-save. |
| [**ziyics/herdr-durable**](https://github.com/ziyics/herdr-durable) | 3 | Restores Claude Code, Codex and Pi sessions with their original launch arguments after Herdr restarts. |
| [**hmu332233/herdr-agent-restart**](https://github.com/hmu332233/herdr-agent-restart) | 3 | Restarts idle Claude, Codex, Grok, or Agy agents in-pane via JS TUI plugin (prefix+r) or app mod to fix broken layouts or stuck updates. |
| [**emiwltz/pi-personal**](https://github.com/emiwltz/pi-personal) | 3 | Runs a persistent TypeScript Pi daemon in Herdr Core that restarts on crashes or reboots, with a pp menu, Telegram, and Claude/Codex helpers. |
| [**skowalskidev/dotagents**](https://github.com/skowalskidev/dotagents) | 2 | Checkpoints Claude Code sessions near quota limits and resumes them across connected Herdr machines after reset. |
| [**Turbobus/blockterm**](https://github.com/Turbobus/blockterm) | 2 | Restores each pane’s Blockterm session through Herdr Core after a restart. |
| [**mikhailsal/herdr-agent-resume**](https://github.com/mikhailsal/herdr-agent-resume) | 1 | Restores interrupted coding agents through OSC 7577 hooks after core restarts. |
| [**sangwoo-kr/skills**](https://github.com/sangwoo-kr/skills) | 1 | Refreshes idle Claude Code and Codex sessions in Herdr Core after CLI upgrades. |
| [**doitian/agent-berth**](https://github.com/doitian/agent-berth) | 1 | Monitors running agents and resumes each session in its own Herdr terminal. |
| [**jaeyoon-choi/maintain-remote-control**](https://github.com/jaeyoon-choi/maintain-remote-control) | 1 | Reconnects dropped Claude Remote Control sessions through their original Herdr terminals. |
| [**matthewjfberry/herdr-claude-resume**](https://github.com/matthewjfberry/herdr-claude-resume) | 1 | Reopens Claude Code conversations in their Herdr terminals after a reboot. Ships as a Herdr app mod plus a Claude Code plugin with hooks. |
| [**hgrd-sh/hgrd**](https://github.com/hgrd-sh/hgrd) | 0 | Moves grids of Claude Code agents between Herdr TUI and the desktop app while preserving each conversation. |
| [**Aramillo/herdr-resume-windows**](https://github.com/Aramillo/herdr-resume-windows) | 0 | Restores Claude Code conversations in their original Herdr terminals after a Windows restart. |
| [**ksuzu46/agent-resume-hook**](https://github.com/ksuzu46/agent-resume-hook) | 0 | Registers Claude Code and Codex resume commands with Herdr Core so conversations can survive a reboot. |
| [**mvschwarz/herdr-resume**](https://github.com/mvschwarz/herdr-resume) | 0 | Reopens each coding agent in its previous conversation with the original launch options after Herdr Core restarts. |
| [**huifer/herdr-migration**](https://github.com/huifer/herdr-migration) | 0 | Moves TUI workspaces into Herdr desktop spaces while preserving tabs, pane layouts and agent conversations. |
| [**mutex-solutions/herdr-agent-resume**](https://github.com/mutex-solutions/herdr-agent-resume) | 0 | Adds DSH TUI session reporting to Herdr resume hooks so agents can return after a restart. |
| [**steinerkelvin/agent-side-shell**](https://github.com/steinerkelvin/agent-side-shell) | 0 | Opens a copy of the active Claude Code session in a split beside the original terminal. |
| [**jqtmviyu/herdr-claude-resume**](https://github.com/jqtmviyu/herdr-claude-resume) | 0 | Restores Claude Code conversations in herdr-core terminals after crashes or reboots. |
| [**samkrew/scrollback**](https://github.com/samkrew/scrollback) | 0 | Searches Claude Code history and resumes conversations in the current Herdr space. |
| [**stevebor1/oh-my-sessions**](https://github.com/stevebor1/oh-my-sessions) | 0 | Finds running agent sessions and switches to them across Herdr spaces. |
| [**cesar32777/claude-harness**](https://github.com/cesar32777/claude-harness) | 0 | Clears and resumes Claude Code sessions in Herdr after a context handoff. |
| [**codefriendly/agent-resume**](https://github.com/codefriendly/agent-resume) | 0 | Restores agent conversations after a reboot using terminal resume sequences supported by herdr-core. |
| [**karlobrien/herdr_remember**](https://github.com/karlobrien/herdr_remember) | 0 | Resumes Claude Code conversations after a Herdr Core restart using Python or PowerShell. |
| [**rocketpuncher1000/herdr-always-open**](https://github.com/rocketpuncher1000/herdr-always-open) | 0 | Restarts pane programs and restores Claude Code and Codex conversations after reboot. |
| [**harrisonhjones/claude-resume-hook**](https://github.com/harrisonhjones/claude-resume-hook) | 0 | Reports Claude session details over OSC 7577 for recovery after reboots. |
| [**gaop154/herdr-session-restore**](https://github.com/gaop154/herdr-session-restore) | 0 | Restores Antigravity and Pi sessions in Herdr terminals after a Windows restart. |
| [**beastawakens/warpdrive**](https://github.com/beastawakens/warpdrive) | 0 | Hands running Herdr agent sessions to another machine when you close your laptop. |
| [**SC-47/sheepdg**](https://github.com/SC-47/sheepdg) | 0 | Keeps each coding conversation in a live Herdr Core terminal for later use. |
| [**coreyx/hc-claude-resume**](https://github.com/coreyx/hc-claude-resume) | 0 | Restores Claude Code conversations in their original Herdr panes after restarts. |
| [**GianAv23/herdr-session-resume**](https://github.com/GianAv23/herdr-session-resume) | 0 | Reopens Claude Code conversations in their Herdr tabs after Mac crashes. |
| [**pine2D/herdr-session-resume**](https://github.com/pine2D/herdr-session-resume) | 0 | Restores Claude Code, Codex and Pi conversations in Herdr after restarts. |
| [**SteelCrab/herdr-resume**](https://github.com/SteelCrab/herdr-resume) | 0 | Supplies resume commands for agents that lack native Herdr restart support. |
| [**syntaxerror00100/herdr-claude-resume**](https://github.com/syntaxerror00100/herdr-claude-resume) | 0 | Restores Claude Code sessions after a computer reboot or Herdr Core restart. |
| [**heyJordanParker/anyhost**](https://github.com/heyJordanParker/anyhost) | 0 | Restores Claude Code sessions on another machine in persistent Herdr Core terminals. |
| [**ryan-brosas/connectoid**](https://github.com/ryan-brosas/connectoid) | 0 | Moves individual Pi sessions between Herdr Core machines without interrupting other sessions. |
| [**neguse/agi**](https://github.com/neguse/agi) | 0 | Lets you select Claude Code sessions to stop and restart in herdr-core. |
| [**WinnieTheOof/wranglr**](https://github.com/WinnieTheOof/wranglr) | 0 | Reattaches to project conversations after SSH disconnects through a persistent Herdr terminal. |
| [**GoogilyBoogily/unraid-ai-cli-manager**](https://github.com/GoogilyBoogily/unraid-ai-cli-manager) | 0 | Offers experimental Herdr Core session recovery for coding agents on Unraid. |
| [**MatrixA/argo**](https://github.com/MatrixA/argo) | 0 | Resumes existing Claude Code or Codex sessions from Raycast through the herdr-core socket. |
| [**sellanybiz/cc-smart-dev-kit**](https://github.com/sellanybiz/cc-smart-dev-kit) | 0 | Reports Claude session resume commands so Herdr can restore workers after restarts. |
| [**crstian19/herdr-focus-resume**](https://github.com/crstian19/herdr-focus-resume) | 0 | Resumes coding-agent panes lazily when focused instead of launching all agents at once on Herdr TUI or herdr-core restarts. Keeps idle panes as lightweight shells until selected across Claude Code, Codex, Pi, OpenCode, omp, and Kimi. |
| [**pandore/herdr-sleep**](https://github.com/pandore/herdr-sleep) | 0 | Puts idle Claude Code agents to sleep after a day and leaves a summary page in the tab; Enter resumes the same conversation. Summaries are in Ukrainian and the plugin is beta. |
| [**calebcauthon/handoff**](https://github.com/calebcauthon/handoff) | 0 | Copies a Claude Code conversation from one pane and pastes it as a fork into another pane or a new split. Ships as a Herdr TUI plugin and as a Herdr app mod. |
| [**rawhsejar/herdr-session-restore**](https://github.com/rawhsejar/herdr-session-restore) | 0 | Records which Claude Code, Codex, or Cursor Agent session runs in each Herdr app terminal and types its resume command into shells recovered after a reboot. Includes a macOS launchd watcher that detects resumed sessions and reports Cursor status. |
| [**CamiloClaure/herdr-resume**](https://github.com/CamiloClaure/herdr-resume) | 0 | Records Claude Code session IDs, working directories, and hc terminal creation timestamps through hooks on Windows and resumes them automatically in PowerShell after a reboot. Verifies that the shell's parent process is herdr-core and matches the saved terminal timestamp before running claude --resume. |
| [**fahrizkyputra/herdr-tui-to-desktop**](https://github.com/fahrizkyputra/herdr-tui-to-desktop) | 0 | Migrates Herdr TUI workspaces, tabs, split panes, and Pi conversations into the Herdr desktop app through a Pi skill. Dry-runs layout discovery, recreates spaces and split grids, quits active Pi panes safely, and resumes each session in its new desktop tab. |
| [**izerozlu/herdr-fork-claude**](https://github.com/izerozlu/herdr-fork-claude) | 0 | Adds a /fork hook and herdr-fork command for Claude Code that opens forked sessions in separate Herdr TUI or Herdr app panes, tabs, or spaces. Automatically closes a fork when its pane exits. |

### Multi-plugin bundles, icons and themes

*5 projects. Multi-plugin suites, color themes, and icon packs extend and style Herdr terminal and desktop workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**JacobAtchley/herdr-plugins**](https://github.com/JacobAtchley/herdr-plugins) | 3 | Bundles 5 Rust TUI plugins sharing a herdr-client socket API: agent inbox, fzf/commands.toml palette, git-glance popup, runner, and zen mode. |
| [**nertzy/herdr-flexoki**](https://github.com/nertzy/herdr-flexoki) | 2 | Provides Flexoki light and dark JSON themes for Herdr desktop (v0.1.18) plus auto, light, and dark 19-token TOML palettes for the TUI (v0.9.0). |
| [**wellavelino/gaucho**](https://github.com/wellavelino/gaucho) | 1 | Unifies 8 bash plugins (hub, inbox, dispatch, fleet, landing, second opinion, stuck detector, cleanup) with live counts and desktop app mods. |
| [**kuzco77/terminal-max**](https://github.com/kuzco77/terminal-max) | 0 | Bundles a Claude session launcher with terminal ID selection and Neovim links. |
| [**programmarchy/herdr-config**](https://github.com/programmarchy/herdr-config) | 0 | Collects two standalone Herdr TUI plugins, Ambient Sound for macOS Claude Code and Codex audio cues and Email Bridge for routing AgentMail messages into panes. Also includes shareable Herdr app program icons for Claude and Codex. |

### Git worktree and multi-repo workspace tools

*23 projects. Helpers that automate Git worktree setup, dependency prep, PR checkouts, and Herdr workspaces.*

| Project | Stars | What it does |
|---|--:|---|
| [**kenn-io/kwt**](https://github.com/kenn-io/kwt) | 43 | Opens Git worktree workspaces in Herdr Core and tracks each agent’s status. |
| [**kimsuhan/herdr-worktree-hook**](https://github.com/kimsuhan/herdr-worktree-hook) | 3 | Registers a JS/Python3 git post-checkout hook (preserving Husky) to copy .env/.vscode/, run async setup commands, and add a Herdr app panel. |
| [**cephalofoil/kitt**](https://github.com/cephalofoil/kitt) | 2 | Assigns each ticket a worktree, dedicated ports and a Herdr agent. |
| [**chriskang0917/worktree-console**](https://github.com/chriskang0917/worktree-console) | 2 | Coordinates agent sessions across multiple repositories and worktrees from a single Herdr tab. |
| [**eli0shin/repos**](https://github.com/eli0shin/repos) | 1 | Opens Git worktrees as persistent Herdr Core spaces and lets you rename or close them. |
| [**Sebastian-hass/herdr-claude-config**](https://github.com/Sebastian-hass/herdr-claude-config) | 1 | Tracks worktrees and pull requests created by each Claude Code agent in Herdr. |
| [**cofferdamxyz/lockkeeper**](https://github.com/cofferdamxyz/lockkeeper) | 1 | Tracks overlapping file claims and launches work in a Herdr terminal. |
| [**spencerrais/first-mate**](https://github.com/spencerrais/first-mate) | 1 | Coordinates multi-repository projects with Git worktrees and dedicated Herdr desktop spaces. |
| [**bfreed/herdr-corral**](https://github.com/bfreed/herdr-corral) | 1 | Provisions worktrees via Python with .env, CoW deps, 4100-4199 port leases, and 3 Herdr TUI tabs for Hermes, Claude Code, Codex, and OpenCode. |
| [**cirdes/herdr-reviewq**](https://github.com/cirdes/herdr-reviewq) | 1 | Polls GitHub via gh every 60s (Rust/launchd) to create per-PR worktrees, run setup, and open a Herdr workspace and Portuguese review/CI panel. |
| [**steig/worktender**](https://github.com/steig/worktender) | 1 | Creates an isolated Git worktree and Herdr agent session for a GitHub issue. One command handles the branch, worktree, agent launch, and final cleanup. |
| [**multiversectl/herdr-plugin**](https://github.com/multiversectl/herdr-plugin) | 1 | Connects `multiversectl` multi-repository universes to both the Herdr app (a Universes side panel with gem rings and service controls) and Herdr TUI (universe picker, status popup, and sidebar tokens). Opens each universe as a workspace and individual repositories as tabs. |
| [**PabloSanchez87/agents-at-work**](https://github.com/PabloSanchez87/agents-at-work) | 0 | Assigns parallel Claude Code agents separate tasks, branches and working directories inside Herdr. |
| [**Dimentium/wt**](https://github.com/Dimentium/wt) | 0 | Opens task worktrees in new Herdr spaces from the command line. |
| [**yun-sangho/hwt**](https://github.com/yun-sangho/hwt) | 0 | Creates Herdr spaces for Git worktrees and tracks parallel agent assignments. |
| [**renzbagaporo-labs/dev-cli**](https://github.com/renzbagaporo-labs/dev-cli) | 0 | Pairs each branch’s worktree with a tmux session and Herdr agent terminals. |
| [**vimkim/cubrid-worktree**](https://github.com/vimkim/cubrid-worktree) | 0 | Creates ticket-based CUBRID worktrees and assigns lead or review terminals through hc-commander. |
| [**erx-e/memory-harness**](https://github.com/erx-e/memory-harness) | 0 | Opens each feature in a separate Herdr pane for parallel development. |
| [**ZRogerson/herdr**](https://github.com/ZRogerson/herdr) | 0 | Creates Git worktrees from a Projects board linked to Herdr spaces. |
| [**daviddwlee84/dev-cli**](https://github.com/daviddwlee84/dev-cli) | 0 | Connects tasks and Git worktrees to live herdr-core terminals across repositories. |
| [**nnutter/timber**](https://github.com/nnutter/timber) | 0 | Opens each worktree in a separate tab with agent and command panes. |
| [**The-darknova/susu**](https://github.com/The-darknova/susu) | 0 | Attaches a Herdr terminal to the isolated worktree for a Susu task. |
| [**FinleyGe/delta-mux**](https://github.com/FinleyGe/delta-mux) | 0 | Maps each Delta worktree to a separate Herdr space for parallel development. |

### Live diff reviewers and turn checkpoints

*10 projects. Live diff reviewers and turn checkpoints for inspecting, annotating, and sending feedback on agent edits.*

| Project | Stars | What it does |
|---|--:|---|
| [**umputun/revdiff**](https://github.com/umputun/revdiff) | 1,038 | Annotates Git, jj, and hg diffs, files, and plans in a Go TUI with word-diff, blame gutter, and Claude Code, Codex, OpenCode, and Pi plugins. |
| [**aduverger/lumiere**](https://github.com/aduverger/lumiere) | 55 | Sends line comments from a terminal diff to coding agents it discovers through Herdr Core. |
| [**flupke/herdr-progressive-reviewer**](https://github.com/flupke/herdr-progressive-reviewer) | 5 | Folds reviewed hunks across turns for Claude Code and Codex in Rust, with line threads, browser/phone Explore, and run-ahead forking. |
| [**dorshinar/hunk-checkpoint**](https://github.com/dorshinar/hunk-checkpoint) | 3 | Snapshots the working tree at Herdr turn boundaries via a TypeScript Hunk extension, reloading Hunk --watch with C/x/X/S checkpoint keys. |
| [**hosenur/onlydiffs**](https://github.com/hosenur/onlydiffs) | 2 | Sends diff feedback to agents in matching local or remote herdr-core terminals. |
| [**liliumapps/hop**](https://github.com/liliumapps/hop) | 0 | Sends review notes directly to a Herdr agent already running in the selected repository. |
| [**NickDurnev/hunk-live-review**](https://github.com/NickDurnev/hunk-live-review) | 0 | Refreshes a live diff pane with changes from every repository touched by a Claude Code session. |
| [**nxxxsooo/open-annotate**](https://github.com/nxxxsooo/open-annotate) | 0 | Opens an interactive terminal reviewer for annotating OpenCode replies and Markdown in Herdr. |
| [**danielschafi/diff-tool**](https://github.com/danielschafi/diff-tool) | 0 | Sends line-level Git review comments directly to agents running in Herdr Core. |
| [**derangga/herdr-review-annotate**](https://github.com/derangga/herdr-review-annotate) | 0 | Reviews a diff in a Herdr pane, lets you comment on lines, and sends the comments to Claude Code. Installs a prebuilt binary with checksum verification. |

### Git status, pull request and issue panels

*8 projects. Monitor multi-repo Git status, edit and stage diffs, manage PRs and issues, and badge session PRs in Herdr.*

| Project | Stars | What it does |
|---|--:|---|
| [**affromero/gitpane**](https://github.com/affromero/gitpane) | 148 | Monitors multi-repo branches, worktrees, diffs, and stashes in a Rust ratatui TUI or VS Code extension, opening or focusing live Herdr panes. |
| [**ChmaraX/herdr-gitview**](https://github.com/ChmaraX/herdr-gitview) | 81 | Replaces Herdr's Changes panel with grouped Git status, syntax-highlighted diffs, inline staging and commits, branch logs, and Neovim editing. |
| [**luongnv89/herdr-github**](https://github.com/luongnv89/herdr-github) | 2 | Lists open GitHub, GitLab, and self-hosted PRs/MRs and issues with checks in a Herdr side pane to merge, close, or run agent review and fixes. |
| [**baleen37/herdr-sim**](https://github.com/baleen37/herdr-sim) | 1 | Marks Claude Code and Codex sidebar rows with open, merged, or closed PR icons via gh and adds a Changes PR split and workspace/session tree. |
| [**inlet/herdr-issue-progress**](https://github.com/inlet/herdr-issue-progress) | 1 | Draws a live GitHub issue acceptance-criteria progress bar and herdr-core (hc) agent status in a split pane above a Claude Code session in the Herdr app. Links worktree branches to GitHub issues and updates progress as criteria are checked off. |
| [**hamzahraihan/herdr-git-tab**](https://github.com/hamzahraihan/herdr-git-tab) | 1 | Opens a Herdr TUI tab with a GitHub terminal UI that shows seven panes in one view. |
| [**DenEwout/agent-skills**](https://github.com/DenEwout/agent-skills) | 0 | Lists Bitbucket pull requests awaiting attention and queues review sessions in Herdr. |
| [**ldangelo/herdr-dash**](https://github.com/ldangelo/herdr-dash) | 0 | Opens gh-dash in a popup dialog scoped to the focused pane's repository in both Herdr TUI and the Herdr app. Reuses the running gh-dash session on repeat presses and closes cleanly when exited. |

### File managers, link openers and in-pane previews

*22 projects. Extract paths and links from panes or transcripts, embed split-pane browsers, and preview diagrams or images.*

| Project | Stars | What it does |
|---|--:|---|
| [**qu8n/mddog**](https://github.com/qu8n/mddog) | 659 | Renders Markdown with diagrams and math inside Herdr panes and adapts image sizes to Herdr's graphics limits. |
| [**MattJColes/herdr-web-browser**](https://github.com/MattJColes/herdr-web-browser) | 82 | Embeds a Rust Chrome split for Claude Code, Codex, OpenCode, or Pi, intercepting local/LAN links and exposing console, network, and screenshots. |
| [**iurysza/termscope**](https://github.com/iurysza/termscope) | 72 | Scans Herdr, tmux, or Rex viewports for disk-verified file:line paths and URLs, picking targets in a Television popup to open in a side split. |
| [**wraithyy/herdr-openr**](https://github.com/wraithyy/herdr-openr) | 9 | Pulls paths and URLs from panes or Claude Code JSONL transcripts into an fzf popup or herdr-app mod to open in browsers, editors, or Finder. |
| [**bstellato/pdfview**](https://github.com/bstellato/pdfview) | 5 | Renders PDF pages in Herdr panes despite missing graphics capability responses. |
| [**Volpestyle/herdr-plugin-mermaid-preview**](https://github.com/Volpestyle/herdr-plugin-mermaid-preview) | 5 | Watches Claude Code and Codex transcripts to render live Mermaid diagrams and images offline via Kitty graphics or Chromium with zoom and pan. |
| [**mattrobenolt/skink**](https://github.com/mattrobenolt/skink) | 4 | Renders Markdown and graphics inside Herdr terminals and reports document status. |
| [**dmazlum/herdr-fleece**](https://github.com/dmazlum/herdr-fleece) | 3 | Frames the last answer of a Claude Code or Codex agent as rendered Markdown, then copies, saves or sends it. A dock pane lists edited files and the code, commands, paths and links from recent turns, and one key copies or opens each. |
| [**yeochul-jeon/devflow-mods**](https://github.com/yeochul-jeon/devflow-mods) | 1 | Opens Claude Code image previews in separate windows when running inside Herdr. |
| [**no-tably/sigil**](https://github.com/no-tably/sigil) | 1 | Opens a live system diagram viewer in a background Herdr Core terminal. |
| [**jellespijker/herdr-diagrams**](https://github.com/jellespijker/herdr-diagrams) | 1 | Renders Mermaid, PlantUML, Structurizr, D2, and Graphviz diagrams from coding agents as images in a split pane. Uses the Kitty graphics protocol and works with Claude Code, Codex, opencode, and other agents that run shell commands. |
| [**kazimshah39/herdr-open-path**](https://github.com/kazimshah39/herdr-open-path) | 0 | Opens file links from Herdr in Zed or VS Code and sends folder links to Finder on macOS. |
| [**kalifg/herdr-inline-graphics**](https://github.com/kalifg/herdr-inline-graphics) | 0 | Draws Mermaid diagrams and images inline in Herdr agent conversations through the Kitty graphics protocol. |
| [**KSHMK/herdr-remote-download**](https://github.com/KSHMK/herdr-remote-download) | 0 | Opens or saves a remote file locally when you click its path in a Herdr terminal. |
| [**RaduW/ixia**](https://github.com/RaduW/ixia) | 0 | Embeds live Herdr Core terminals alongside Markdown and diagrams in browser slides. |
| [**j-martin/mdlive**](https://github.com/j-martin/mdlive) | 0 | Sends Markdown feedback to Claude Code or OpenCode and focuses its Herdr pane. |
| [**minigold92/peek-viewer**](https://github.com/minigold92/peek-viewer) | 0 | Groups live file previews by Herdr terminal and sends annotations back to agents. |
| [**ladisk/just-doc**](https://github.com/ladisk/just-doc) | 0 | Reopens the last annotated PDF associated with a specific Herdr Core terminal. |
| [**2lab-ai/sopen**](https://github.com/2lab-ai/sopen) | 0 | Adapts remote image previews to Herdr terminals using block characters. |
| [**Mahesh622/herdr-transfer**](https://github.com/Mahesh622/herdr-transfer) | 0 | Transfers screenshots and files between Linux desktops and remote Herdr sessions. |
| [**iurysza/herdr-mentions**](https://github.com/iurysza/herdr-mentions) | 0 | Lists files, images and links mentioned by the focused Herdr agent. |
| [**hanafsky/Kura**](https://github.com/hanafsky/Kura) | 0 | Opens a Rust two-pane terminal file manager with Vim keybindings, file previews, and SFTP browsing in a Herdr TUI split or popup. Also detects Herdr TUI sockets and herdr-core terminals to integrate with adjacent coding agents. |

### Pane navigation, tiled overviews and keybinding helpers

*6 projects. Utilities for navigating panes and workspaces, focusing pane links, and learning Herdr shortcuts.*

| Project | Stars | What it does |
|---|--:|---|
| [**floAr/herdr-hotkeys**](https://github.com/floAr/herdr-hotkeys) | 1 | Tracks Herdr key-vs-mouse usage with missed-hotkey toasts, a Learn these progress panel, one-click key binding, and a collapsed shortcut sheet. |
| [**Nathanael-Huaman/gentle-odd**](https://github.com/Nathanael-Huaman/gentle-odd) | 0 | Opens a live task sidebar beside Antigravity and closes it when the session ends. |
| [**irlm/workbench**](https://github.com/irlm/workbench) | 0 | Shares keyboard shortcuts and pickers across Herdr, tmux and Helix. |
| [**shoaibkhanz/herdr-nav-plus**](https://github.com/shoaibkhanz/herdr-nav-plus) | 0 | Maps Ctrl+H/J/K/L for prefix-free pane jumps, wraps Ctrl+J/K from grid edges into sidebar workspaces, and shows a top-right position toast. |
| [**CodeForBreakfast/herdr-pane-links**](https://github.com/CodeForBreakfast/herdr-pane-links) | 0 | Focuses panes across tabs and workspaces when you Ctrl-click herdr.invalid URLs from HERDR_PANE_ID, with host/session scope and error toasts. |
| [**jlapenna/dev · herdr/overview**](https://github.com/jlapenna/dev/tree/main/herdr/overview) | 0 | Shows a live grid of every Herdr TUI agent in one tab, across the local session and saved machines, in overview or live-attach mode. Installs with herdr plugin install jlapenna/dev/herdr/overview. |

### Sidebar agent grouping, attention and approval overlays

*10 projects. Sidebar trees, fleet overlays, and monitors group agents by workspace and surface waiting, failed, or approval prompts.*

| Project | Stars | What it does |
|---|--:|---|
| [**hhdebb/herdr-radar**](https://github.com/hhdebb/herdr-radar) | 217 | Groups Claude Code and Codex CLI sessions under workspace and worktree trees in a JS sidebar with sticky done/question cues and 3 idle tiers. |
| [**crittylabs/critty**](https://github.com/crittylabs/critty) | 116 | Opens Go diff, document, and approval prompts for Claude Code and Codex, emitting OSC 7501 cues and sending comments, answers, and approvals. |
| [**aigorahub/herdr-lantern**](https://github.com/aigorahub/herdr-lantern) | 78 | Surfaces Field Status and agents needing attention in a Python TUI tab or hc desktop pane, jumping to panes or launching new agents via CLI. |
| [**bayoudhi/herdr-shell-progress**](https://github.com/bayoudhi/herdr-shell-progress) | 18 | Tracks slow zsh/bash/fish commands in Rust across TUI and desktop sidebars with timers, sticky errors, 20s auto-clear, and keylock 🔒 badges. |
| [**andymartinezot/avocado-trope · herdr-plugin**](https://github.com/andymartinezot/avocado-trope/tree/main/herdr-plugin) | 4 | Renders a Rust workspace fleet view and Claude Code/Codex session graphs in overlays, splits, or tabs with a failure lens and focus restore. |
| [**maedana/herdr-agents-status**](https://github.com/maedana/herdr-agents-status) | 2 | Displays Herdr TUI agent states in an always-on-top overlay, highlighting blocked and finished agents. |
| [**bahadiraraz/herdr-groups**](https://github.com/bahadiraraz/herdr-groups) | 1 | Groups the Herdr TUI sidebar agent list under collapsible workspace headers with status sorting and per-workspace agent counts. Includes an optional settings popup in English and Turkish, workspace icons, and active-workspace filtering. |
| [**filipac/airframe**](https://github.com/filipac/airframe) | 0 | Opens Herdr's agent board and review queue from a macOS window manager. |
| [**Nepiii/herdr-radar-continuity**](https://github.com/Nepiii/herdr-radar-continuity) | 0 | Continues hhdebb/herdr-radar for Herdr TUI by grouping agent rows under project and worktree trees with sticky done and waiting indicators, idle fading, and second-level activity timers. Adds an animated running state for background checks and jobs and migrates existing herdr-radar settings automatically. |
| [**aron98/omac-herdr**](https://github.com/aron98/omac-herdr) | 0 | Runs omac-sandboxed Claude Code and OpenCode agents in Herdr TUI, herdr-core, and the Herdr app while surfacing sandbox approval prompts inside Herdr, including over SSH. Keeps restored sessions inside the sandbox and marks sandboxed agents in the sidebar. |

### Automatic tab and workspace namers

*10 projects. Tools that rename Herdr tabs, panes, and workspaces from Git branches, processes, session titles, or AI summaries.*

| Project | Stars | What it does |
|---|--:|---|
| [**kryptamine/herdr-auto-title**](https://github.com/kryptamine/herdr-auto-title) | 324 | Derives Herdr tab and pane titles via a Go plugin from Git branches, processes, or agent topics for 6 agents with no LLM, keeping custom names. |
| [**iurysza/herdr-tab-smart-rename**](https://github.com/iurysza/herdr-tab-smart-rename) | 79 | Summarizes pane tasks to name local/remote tabs and workspaces via Pi, OpenCode, or OpenAI-compatible APIs and local rules in a Bun LaunchAgent. |
| [**JungleM0nkey/agent-roster**](https://github.com/JungleM0nkey/agent-roster) | 0 | Assigns bird names and session-derived roles to agents running under herdr-core. |
| [**exocognition-labs/herdr-autotitle**](https://github.com/exocognition-labs/herdr-autotitle) | 0 | Names Claude Code and Antigravity sessions while preserving explicit terminal titles. |
| [**vksir/pi-extensions**](https://github.com/vksir/pi-extensions) | 0 | Renames Herdr tabs when Pi sessions start, resume or change names. |
| [**mikakostoev/herdr-tab-title**](https://github.com/mikakostoev/herdr-tab-title) | 0 | Lets Pi name the active Herdr tab automatically during a session. |
| [**zee-sh/herdr-auto-rename**](https://github.com/zee-sh/herdr-auto-rename) | 0 | Renames single-agent Herdr tabs and pane border labels from Claude Code /rename session titles via Go hooks and a pane.updated socket watcher. |
| [**cokekitten/pi-recap**](https://github.com/cokekitten/pi-recap) | 0 | Generates AI recap titles on /recap or idle in a TypeScript Pi extension, syncing session, Herdr, hc, and tmux labels with 8s-backoff failover. |
| [**rstacruz/omp-rename-workspace**](https://github.com/rstacruz/omp-rename-workspace) | 0 | Renames unnamed Oh My Pi workspaces and tabs automatically after the first conversation turn across Paseo, the Herdr app, and Herdr TUI. Also adds a `/rename-workspace` slash command for on-demand renaming. |
| [**maloqab/neatstack**](https://github.com/maloqab/neatstack) | 0 | Provides an agent skill that inspects live terminal tabs, names generic default tabs, and sorts sessions into clean spaces across the Herdr app (herdr-app + hc), Herdr TUI, Rex, and tmux without interrupting running processes. Previews a Before-and-After table before applying changes. |

### Quota, context and system resource monitors

*12 projects. Sidebar meters, status bars, and panes track agent context, provider quotas, API spend, and system CPU, RAM, or disk.*

| Project | Stars | What it does |
|---|--:|---|
| [**senna-lang/herdr-agent-usage**](https://github.com/senna-lang/herdr-agent-usage) | 79 | Tracks pane context %, cache hit rates, 5h/7d/30d quotas, toast warnings, and PAYG API spend in Go from local logs every 15s or per turn. |
| [**ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay**](https://github.com/ezcorp-org/herdr-pc-ram-and-cpu-usage-overlay) | 36 | Measures per-space CPU% and RAM%, battery, and disk every 5s in Rust on Linux, macOS, and Windows, folding worktrees into parent totals. |
| [**wosonday/agmag**](https://github.com/wosonday/agmag) | 2 | Tracks context usage and subscription reset times across Herdr Core agent sessions. |
| [**EMRahman/herdr-context-monitor**](https://github.com/EMRahman/herdr-context-monitor) | 2 | Groups context into <25%/25–50%/>50% pills in a 32px panel with hover token counts and click-to-jump using Python stdlib dock.py. |
| [**mulatta/herdr-queue**](https://github.com/mulatta/herdr-queue) | 0 | Records prompt cache and usage snapshots for each Herdr terminal. |
| [**orlenko/aiq**](https://github.com/orlenko/aiq) | 0 | Routes long Claude Code and Codex sessions across subscriptions using the active Herdr terminal. |
| [**carteakey/curfew**](https://github.com/carteakey/curfew) | 0 | Watches usage limits across Herdr machines and queues agents until quotas reset. |
| [**h1w/herdr.dev-dots**](https://github.com/h1w/herdr.dev-dots) | 0 | Collects agent account quotas from Podman containers for display in Herdr. |
| [**EMRahman/herdr-usage-monitor**](https://github.com/EMRahman/herdr-usage-monitor) | 0 | Pins allowance % and reset badges, opening a Cmd+U modal with pace burndown and D/W/M/Y token charts from local logs in TypeScript/Bun. |
| [**CarlosPlasencia/agent-limits**](https://github.com/CarlosPlasencia/agent-limits) | 0 | Tracks Claude Code and Codex 5-hour and 7-day subscription limits and reset countdowns across a CLI, Herdr TUI plugin, Herdr app window mod, and macOS menu bar app. Sends macOS notifications when windows cross thresholds or reset. |
| [**gio1612/herdr-pitwall**](https://github.com/gio1612/herdr-pitwall) | 0 | Displays live Claude Code telemetry styled as an F1 pit-wall timing screen in a Herdr TUI plugin pane or Herdr app mod. Tracks context usage, prompt-cache warmth, 5-hour and weekly limits, token cost, subagents, and tool timings from local transcripts. |
| [**luongnv89/mcc-herdr-plugin**](https://github.com/luongnv89/mcc-herdr-plugin) | 0 | Shows the 5-hour and weekly Claude Code usage of every mcc account in a Herdr pane under the agent list. Includes a Herdr app mod. |

---

Filter these entries in the [Live Web Explorer](https://yigitkonur.github.io/awesome-herdr/?dom=5) or query [catalog/index.json](index.json). Classic Herdr v1 (TUI) plugins live in [catalog/v1/](v1/README.md) and the [README footer](../README.md#herdr-v1-tui-plugins).
