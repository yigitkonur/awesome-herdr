---
name: Awesome Herdr
description: Japanese high-density hairline utility directory for searching, filtering, and copying agent install prompts across the Herdr v2 ecosystem.
world: "japanese-high-density-web"
colors:
  signal-red: "#d40011"
  signal-red-hover: "#b0000e"
  signal-red-text: "#c90010"
  signal-red-tint: "#fff1f2"
  signal-red-border: "#f0adb3"
  signal-red-dark: "#c81422"
  signal-red-dark-hover: "#e01a2a"
  signal-red-dark-text: "#ff5c66"
  signal-red-dark-tint: "#2b1315"
  signal-red-dark-border: "#7a262d"
  copy-confirm: "#0e763e"
  copy-confirm-dark: "#22b573"
  canvas-light: "#f2f2f2"
  paper-white: "#ffffff"
  paper-subtle: "#f9f9f9"
  paper-hover: "#f3f3f3"
  hairline-soft: "#e6e6e6"
  hairline: "#d4d4d4"
  ink-muted: "#5e5e5e"
  ink-secondary: "#3d3d3d"
  ink-primary: "#111111"
  canvas-dark: "#0e0e0e"
  sumi-surface: "#161616"
  sumi-subtle: "#1d1d1d"
  sumi-hover: "#242424"
  sumi-slab: "#262626"
  sumi-hairline-soft: "#232323"
  sumi-hairline: "#2e2e2e"
  sumi-line-strong: "#4e4e4e"
  ash-muted: "#969694"
  ash-secondary: "#c6c6c4"
  washi-ink: "#f0f0ee"
typography:
  display:
    fontFamily: "'Archivo Narrow', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "27px"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "-0.01em"
  brand:
    fontFamily: "'Archivo Black', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "'Archivo Narrow', 'Helvetica Neue', Arial, sans-serif"
    fontSize: "15.5px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.01em"
  repo-title:
    fontFamily: "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "13px"
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "0em"
  body:
    fontFamily: "'Noto Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "0em"
  label:
    fontFamily: "'Noto Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: "12px"
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "0em"
  mono-meta:
    fontFamily: "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "11px"
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: "0.03em"
rounded:
  none: "0px"
spacing:
  hairline: "1px"
  2xs: "4px"
  xs: "6px"
  sm: "8px"
  md: "12px"
  lg: "14px"
  xl: "18px"
  2xl: "24px"
components:
  button-primary:
    backgroundColor: "{colors.signal-red}"
    textColor: "{colors.paper-white}"
    rounded: "{rounded.none}"
    padding: "7px 14px"
  button-primary-hover:
    backgroundColor: "{colors.signal-red-hover}"
  button-secondary:
    backgroundColor: "{colors.paper-white}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.none}"
    padding: "7px 14px"
  button-secondary-hover:
    backgroundColor: "{colors.paper-hover}"
  card-action-copy:
    backgroundColor: "{colors.paper-subtle}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.mono-meta}"
    rounded: "{rounded.none}"
    padding: "0 10px"
    height: "32px"
  card-action-copy-hover:
    backgroundColor: "{colors.signal-red}"
    textColor: "{colors.paper-white}"
  card-action-copy-copied:
    backgroundColor: "{colors.copy-confirm}"
    textColor: "{colors.paper-white}"
  input-search:
    backgroundColor: "{colors.paper-white}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.none}"
    padding: "0 64px 0 34px"
    height: "36px"
  domain-tab:
    backgroundColor: "{colors.paper-subtle}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "9px 11px"
  domain-tab-active:
    backgroundColor: "{colors.ink-primary}"
    textColor: "{colors.paper-white}"
  filter-chip:
    backgroundColor: "{colors.signal-red-tint}"
    textColor: "{colors.signal-red-text}"
    typography: "{typography.mono-meta}"
    rounded: "{rounded.none}"
    padding: "3px 8px"
  module-card:
    backgroundColor: "{colors.paper-white}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.none}"
    padding: "12px 14px 0"
  inspector-drawer:
    backgroundColor: "{colors.paper-white}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.none}"
    width: "470px"
---

# Design System: Awesome Herdr

## Overview

Creative North Star: **"The Tokyo Technical Parts Index."**

Awesome Herdr treats a 2,122-project developer directory like a printed Japanese engineering catalog and station timetable translated to the browser. Instead of rounded cards floating in dark space, white paper panels sit cleanly framed over a cool neutral structural canvas (`#f2f2f2`) in light mode and a neutral sumi-charcoal canvas (`#0e0e0e`) in dark mode, subdivided by `1px` hairlines, `1px` dotted index rules, and `2px` structural ink anchors. Every pixel above the fold works to orient, filter, compare, and hand a verified install prompt directly to a coding agent.

Color and geometry stay severely disciplined so information density remains effortless to scan. Signal utility red is reserved strictly for taxonomy markers (`01`–`06` domain stamps, `V2` system badge), tabular star metrics, active states, focus rings, and primary copy actions. All surfaces share `0px` sharp corners, `1.5px` square-cap miter-join SVG iconography, and a three-voice typographic system pairing condensed grotesque display headers, compact humanist body copy, and tabular monospace telemetry.

Key Characteristics:

- **Hairline-ruled modularity:** Project cards fuse into a `1px`-gapped matrix inside a single framed results panel rather than scattering as detached rounded boxes.
- **Numbered taxonomy chrome:** A 7-slot domain strip (`ALL` plus `01`–`06`) and a persistent `264px` subcategory index rail keep location and counts visible at all times.
- **Surgical signal red:** One chromatic accent drives orientation, star counts, and copy-prompt actions; green appears exclusively as a transient clipboard-copied confirmation.
- **Keyboard-native dual density:** Instant switching between grid modules and dense table rows (`V`), search focus (`/`), domain jumps (`0`–`6`), and full light/dark parity.
- **Zero-build static craft:** All tokens, custom SVG icons, and interactions live cleanly in vanilla CSS custom properties and semantic HTML with no external runtime dependencies.

## Colors

A stark high-contrast monochrome paper-and-ink foundation punctuated by one disciplined signal utility red and a single clipboard confirmation green, mirrored across light (`data-theme="light"`, default) and sumi-charcoal dark (`data-theme="dark"`) themes.

### Primary

- **Signal Red** (`signal-red`, `#d40011` light / `signal-red-dark`, `#c81422` dark): Solid fill for numbered domain badges (`01`–`06`), the header `V2` total block, `v2` era tags, primary buttons, active sort/pagination pills, active domain tab bottom rules (`3px`), rail header underlines (`2px`), copy-button hover fills, text selection highlight, and the brand mark in dark mode.
- **Signal Red Hover** (`signal-red-hover`, `#b0000e` light / `signal-red-dark-hover`, `#e01a2a` dark): Hover fill for solid primary buttons (darker press in light mode, brighter lift in dark mode).
- **Signal Red Text** (`signal-red-text`, `#c90010` light / `signal-red-dark-text`, `#ff5c66` dark): High-contrast foreground red for star counts, hovered repository links, active subcategory labels, removable filter chips, card copy icons at rest, text-input carets, and dark-mode focus rings.
- **Signal Red Tint** (`signal-red-tint`, `#fff1f2` light / `signal-red-dark-tint`, `#2b1315` dark): Soft tinted fill for active subcategory rows, active quick-filter chips, and active removable filter tags.
- **Signal Red Border** (`signal-red-border`, `#f0adb3` light / `signal-red-dark-border`, `#7a262d` dark): `1px` perimeter and bottom border pairing with `signal-red-tint` on active chips and selected subcategory buttons.

### Secondary

- **Copy Confirm Green** (`copy-confirm`, `#0e763e` light / `copy-confirm-dark`, `#22b573` dark): Reserved exclusively for the `1300ms` `.copied` confirmation state on card and index copy-prompt buttons so clipboard success reads unmistakably distinct from red active controls.

### Neutral

- **Structural Canvas** (`canvas-light`, `#f2f2f2` light / `canvas-dark`, `#0e0e0e` dark): Outer workspace background framing the rail, context band, results matrix, pager, and sticky subcategory group headers.
- **Primary Surface** (`paper-white`, `#ffffff` light / `sumi-surface`, `#161616` dark): Background for header bar, sticky control bar, left rail, context band, project cards, table rows, pager, footer, modal Prompt Inspector, inputs, and selects.
- **Subtle Surface** (`paper-subtle`, `#f9f9f9` light / `sumi-subtle`, `#1d1d1d` dark): Secondary chrome fill for the domain strip, segmented control tracks, rail search box, card footers, table headers, prompt preview blocks, inspector header, evidence rows, and card hover state.
- **Hover Surface** (`paper-hover`, `#f3f3f3` light / `sumi-hover`, `#242424` dark): Interactive hover fill for utility nav links, theme button, domain tabs, subcategory rows, segmented buttons, inspect buttons, pagination buttons, secondary buttons, and loading skeleton bars.
- **Structural Hairline** (`hairline`, `#d4d4d4` light / `sumi-hairline`, `#2e2e2e` dark): Default `1px` panel frames, `1px` module-grid matrix grout, dotted subcategory/card dividers, control borders, and scrollbar thumbs.
- **Soft Hairline** (`hairline-soft`, `#e6e6e6` light / `sumi-hairline-soft`, `#232323` dark): Low-emphasis horizontal row dividers in the compact index table and evidence list.
- **Strong Structural Rule & Active Slab** (`ink-primary`, `#111111` light; `sumi-line-strong`, `#4e4e4e` and `sumi-slab`, `#262626` dark): `2px` header/footer/inspector anchor borders, `1.5px` search input and prompt-preview borders, active domain tab slabs, toast background, and dark ink-active segmented toggles.
- **Ink Hierarchy** (`ink-primary`, `#111111` / `ink-secondary`, `#3d3d3d` / `ink-muted`, `#5e5e5e` in light; `washi-ink`, `#f0f0ee` / `ash-secondary`, `#c6c6c4` / `ash-muted`, `#969694` in dark): Three calibrated foreground tiers separating repo titles and headings (primary), descriptions and nav links (secondary), and owner prefixes, relative dates, subcategory links, and hints (muted).

### Color Rules

**The Split Red Token Rule.** Never use the same red hex for both solid fills and text on paper across themes. Use `--red-fill` (`#d40011` / `#c81422`) exclusively for solid fills carrying white text, and `--red-text` (`#c90010` / `#ff5c66`) for red foreground ink on light or dark surfaces to maintain contrast in both themes.

**The Single-Chroma Discipline Rule.** Keep at least 90% of every viewport monochrome ink, paper, and hairline rules. Red marks taxonomy, telemetry, active controls, and primary copy actions; green appears solely during the transient clipboard-copied confirmation state.

## Typography

- **Brand Font:** `Archivo Black` (fallback `'Helvetica Neue', Arial, sans-serif`)
- **Display & Telemetry Font:** `Archivo Narrow` (weights `600`, `700`; fallback `'Helvetica Neue', Arial, sans-serif`)
- **Body & UI Font:** `Noto Sans` (weights `400`, `500`, `600`, `700`; fallback `-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif`)
- **Mono & Code Font:** `JetBrains Mono` (weights `400`, `500`, `600`, `700`; fallback `ui-monospace, SFMono-Regular, Menlo, monospace`)

**Character:** Compressed industrial grotesque headers and tall tabular numbers deliver high visual impact in tight horizontal tracks, while compact `Noto Sans` prose and crisp `JetBrains Mono` slugs keep multi-column project entries scannable at speed.

### Hierarchy

- **Display** (`Archivo Narrow`, weight `700`, `27px` desktop / `22px` mobile `<=640px`, line-height `1.08`, letter-spacing `-0.01em`, uppercase): Active view heading in the context band (`.context-title`); empty/error state headings run at `24px`.
- **Brand** (`Archivo Black`, weight `400`, `20px` desktop / `18px` mobile `<=640px`, line-height `1.05`, letter-spacing `-0.02em`, uppercase): Masthead wordmark (`AWESOME HERDR`) in the top header bar.
- **Headline & Numeric Telemetry** (`Archivo Narrow`, weight `700`, `12px`–`17px`, `font-variant-numeric: tabular-nums`): Card star counts (`15.5px`, line-height `1`), inspector stat figures (`17px`), header `V2` system badge and footer column titles (`15px`, uppercase), domain stamp and inspector section headers (`14px`), domain/rail counts (`13.5px` / `12.5px`), and rail/table column headers (`12px`–`13px`, uppercase, tracking `0.04em`–`0.05em`).
- **Title / Repository Slug** (`JetBrains Mono`, weight `700`, `13px` in grid cards / `12.5px` in index rows / `15px` in inspector header, line-height `1.35`): GitHub `owner/repo` identifiers, with the `owner/` prefix muted to weight `400` and `--ink-3` so the repository name leads visually.
- **Body** (`Noto Sans`, weight `400`, `14px` root / `12.5px` in card descriptions, context blurb, and index descriptions / `13.5px` in inspector description, line-height `1.48`–`1.55`): Plain-English project descriptions (clamped to 3 lines in grid cards) and domain/subcategory blurbs (`max-width: 74ch`).
- **Label** (`Noto Sans`, weight `600`–`700`, `12px`, line-height `1.35`): Domain tab titles, utility nav links, segmented control labels, selects, primary/secondary buttons, and subcategory rail items.
- **Mono Meta** (`JetBrains Mono`, weight `500`–`700`, `11px`–`12px`, line-height `1.35`, `font-variant-numeric: tabular-nums`): Era tags (`v2`, `both`, `unclear`), evidence tags (`app`, `mod`, `layout`, `hc`, `core`), domain numbers (`01`–`06`), relative push ages, active filter chips, keyboard shortcut hints, card copy actions, pager counts, and agent prompt code blocks (`12px`, line-height `1.55`).

### Typography Rules

**The Tabular Numerals Rule.** Every live count, star figure, rank index, domain number, page indicator, and timestamp sets `font-variant-numeric: tabular-nums` so columns align vertically and numbers never jitter during filtering or pagination.

**The Repo-First Split Rule.** Always render `owner/repo` identifiers in `JetBrains Mono` with `owner/` subdued in regular weight (`400`) and muted ink (`--ink-3`), leaving the repository name bold (`700`) in primary ink so developers scan tool names first.

**The 11px Floor Rule.** Never set visible UI text below `11px`; reserve `11px` strictly for compact monospace badges, timestamps, keyboard hints, and secondary chip labels, keeping prose at `12.5px`–`14px`.

## Layout

Awesome Herdr uses a full-bleed stacked chrome shell above a two-column framed workspace over the `#f2f2f2` (`#0e0e0e` dark) structural canvas:

- **Top Chrome Stack:**
  - **Header bar:** `min-height: 54px` (`48px` at `<=640px`), anchored by a `2px` bottom border (`--line-strong`), housing the `hc` brand mark + `Archivo Black` wordmark, subtle subtitle (`border-left: 1px solid`), 6 utility links, a `1px`-divided theme switch, and the flush full-height `V2 · 2,122` signal-red system block.
  - **7-Slot Domain Strip:** Full-width CSS Grid (`138px repeat(6, minmax(0, 1fr))`) on `--surface-subtle` with `1px` vertical dividers between `ALL` and domains `01`–`06`.
  - **Sticky Command & Filter Bar:** `position: sticky; top: 0; z-index: 30; padding: 8px 14px; gap: 8px` holding the flex-growing search field (`flex: 1 1 320px`), Stars/Updated segmented switch, Era select, Min Stars select, and Grid/Index view toggle.
- **Bilateral Workspace:** `display: grid; grid-template-columns: 264px minmax(0, 1fr); gap: 12px; padding: 12px 14px 16px` framing two crisp `1px`-bordered white/sumi zones:
  - **Persistent Left Subcategory Rail:** `264px` wide, `position: sticky; top: 63px; max-height: calc(100vh - 75px)`, internally scrolling (`overscroll-behavior: contain`) with sticky domain group headers, an inline subcategory filter input, and a 2×2 quick-filter grid.
  - **Right Content Column:** Vertical stack (`gap: 10px`) of three framed `1px`-bordered panels: Context Band (`padding: 12px 16px`), Results Frame (either `.module-grid` with `repeat(auto-fill, minmax(278px, 1fr))` and `gap: 1px` over `--line` grout, or full-width `.index-table` paginated at `60` items per page), and Pagination Bar (`padding: 12px 16px`).
- **Anchored Footer:** Full-width 3-column grid (`1.4fr 1fr 1fr`, `padding: 22px 24px`, `gap: 20px 32px`, `border-top: 2px solid var(--line-strong)`) outside the workspace with a copyable `brew install --cask herdr-app` command bar and dual-column resource link lists.
- **Responsive Breakpoints:**
  - **`<=1180px` (Compact Desktop):** Hides `.brand-sub` and `.kbd-hint`; wraps the 7-slot domain strip into a 4-column grid (`repeat(4, minmax(0, 1fr))`).
  - **`<=960px` (Tablet):** Hides `.utility-nav`; collapses the workspace to a single column (`minmax(0, 1fr)`) and footer to 1 column; converts the left rail into a fixed off-canvas drawer (`width: min(310px, 86vw)`, `180ms cubic-bezier(0.16, 1, 0.3, 1)`) toggled from the control bar.
  - **`<=640px` (Mobile):** Tightens header to `48px` with icon-only theme button; turns the domain strip into a horizontally scrollable single row with a `28px` right-edge fade mask; packs the control bar into two compact `32px`-height rows with icon-only Categories and Grid/Index buttons; sets the module grid to 1 column (`min-height: 152px`) and hides `.context-blurb` and `.search-kbd`.

Note on direction divergence: the built workspace ships a `54px` header, 7-slot domain strip (`ALL` + `01`–`06`), `264px` framed rail, native styled `<select>` controls for Era and Min Stars, and a modal `<dialog>` Prompt Inspector rather than the earlier surface-brief sketch of a `56px` header, 6-slot strip, `256px` flush rail, Era segmented buttons, and non-blocking sheet. This document records the shipped implementation as ground truth.

## Elevation & Depth

Awesome Herdr is **flat and structurally ruled at rest**. Every primary workspace panel—header, domain strip, command bar, subcategory rail, context band, project cards, table rows, pager, and footer—communicates hierarchy through `1px` hairlines (`--line`), `2px` ink anchors (`--line-strong`), and subtle tonal shifts between canvas (`--bg`), primary surface (`--surface`), and recessed chrome (`--surface-subtle`). Drop shadows appear exclusively on temporary floating overlays that break out of the document plane.

### Shadow Vocabulary

- **Prompt Inspector Drawer** (`box-shadow: -12px 0 36px rgba(17, 17, 17, 0.16)` light / `-16px 0 42px rgba(0, 0, 0, 0.65)` dark): Deep left-cast ambient shadow separating the right-docked `<dialog>` drawer from the dimmed `rgba(10, 10, 10, 0.5)` backdrop.
- **Clipboard Status Toast** (`box-shadow: 0 8px 24px rgba(17, 17, 17, 0.2)` light / `0 10px 28px rgba(0, 0, 0, 0.6)` dark): Compact lift beneath the fixed bottom-right confirmation toast (`18px` inset).
- **Mobile Off-Canvas Rail** (`box-shadow: 16px 0 40px rgba(0, 0, 0, 0.35)`): Right-cast shadow when the subcategory rail slides over content at `<=960px`.

### Elevation Rules

**The Flat-Workspace Rule.** Workspace panels, project module cards, inputs, and buttons carry zero drop shadow at rest or on hover. Convey containment with `1px` hairlines (`--line`) and `2px` structural anchors (`--line-strong`), reserving ambient box-shadow exclusively for overlay layers (drawer, mobile rail, toast).

## Shapes

Every element in the system—containers, buttons, inputs, selects, badges, chips, scrollbars, the modal drawer, and toasts—uses **strict `0px` sharp right-angle corners** (`border-radius: 0` is explicitly enforced on inputs and selects to override OS defaults).

- **Border Weight Grammar:**
  - `1px dotted var(--line)` marks internal secondary subdivisions (subcategory list rows and card subcategory footers).
  - `1px solid var(--line-soft)` separates dense horizontal table rows and evidence items.
  - `1px solid var(--line)` frames structural panels, cards (via `1px` grid grout), controls, and neutral tags.
  - `1.5px solid var(--line-strong)` emphasizes high-intent text zones (command search input and Prompt Inspector code block).
  - `2px solid var(--line-strong)` anchors primary architectural boundaries (site header bottom, site footer top, Prompt Inspector left edge and header divider).
  - `2px`–`3px solid var(--red-fill)` marks active orientation anchors (rail header bottom rule `2px`, active domain tab bottom bar `3px`, toast top stripe `3px`).
- **Iconography:** All icons are inline `16×16` viewBox SVGs rendered at `15px` (`.icon`) or `13px` (`.icon-sm`) with `stroke: currentColor`, `stroke-width: 1.5`, `fill: none`, `stroke-linecap: square`, and `stroke-linejoin: miter` to match the sharp rectilinear geometry.
- **Motion Grammar:** Micro-transitions stay crisp (`90ms`–`110ms ease` for color/background/border shifts, `140ms ease` for toast fade/translate, `160ms`–`180ms cubic-bezier(0.16, 1, 0.3, 1)` for drawer/rail motion). Under `@media (prefers-reduced-motion: reduce)`, all animation and transition durations collapse to `0.01ms`.

## Components

Every component feels **mechanical, hairline-crisp, and immediate**—built for rapid keyboard and pointer scanning with unmistakable active and hover states.

### Buttons

- **Shape:** Sharp rectangular silhouette (`0px` radius), single-line bold label, crisp `1px` border.
- **Primary (`.btn-primary`):** Solid signal red fill (`#d40011` light / `#c81422` dark), white text, `1px` matching border, `padding: 7px 14px`, `12px` weight `700`; darkens to `#b0000e` (light) or brightens to `#e01a2a` (dark) on hover. Used for empty/error recovery actions and the Prompt Inspector clipboard CTA (`padding: 9px 14px`).
- **Secondary (`.btn-secondary`, `.reset-btn`, `.foot-copy-btn`, `.insp-close`):** Primary surface fill (`--surface`), primary ink text, `1px solid var(--line-strong)` border; shifts to `--surface-hover` (or inverts to `--active-slab-bg` on `.reset-btn` / `.insp-close`, or fills `--red-fill` on `.foot-copy-btn` hover).
- **Split Card Action Footer (`.card-foot`):** Two-zone edge-to-edge bottom strip (`grid-template-columns: 1fr 1.35fr`, `height: 32px`, `28px` in compact index rows) separated by a `1px` vertical rule on `--surface-subtle`. Left zone (`Inspect`, `11.5px` weight `600`) opens the Prompt Inspector; right zone (`Copy prompt`, `11px` `JetBrains Mono` weight `700` with red copy icon) flashes solid `--red-fill` on hover and turns `--ok` green (`Copied` + checkmark icon) for `1300ms` upon click.
- **Focus:** Universal `2px solid var(--focus)` with `2px` `outline-offset` on `:focus-visible`.

### Chips & Badges

- **Era Badges (`.era-tag`):** `11px` uppercase `JetBrains Mono` weight `700`, `padding: 1px 6px`, `0px` radius. `v2` uses solid signal red with white ink; `both` uses primary ink (`#111111` light / `#2a2a2a` with `#555555` border dark) with high-contrast text; `unclear` uses muted neutral (`#ececec` / `#444444` light; `#262626` / `#c6c6c4` dark).
- **Evidence Tags (`.ev-tag`):** Up to 2 derived compatibility tags (`app`, `mod`, `layout`, `hc`, `core`) in `11px` `JetBrains Mono` weight `500`, `padding: 1px 6px`, `1px solid var(--line)`, `--surface-subtle` fill, `--ink-2` text.
- **Active Filter Chips (`.filter-chip`):** Removable `11px` `JetBrains Mono` weight `600` buttons (`padding: 3px 8px`) with `--red-tint` fill, `1px solid var(--red-border)`, `--red-text` ink, darkening to `--red-text` border on hover.
- **Quick-Filter Chips (`.quick-chip`):** 2×2 grid inside the left rail (`padding: 5px 7px`, `11px` weight `600`, `1px solid var(--line)`, `--surface-subtle`); pressed state switches to `--red-tint` / `--red-border` / `--red-text`.

### Cards & Containers

- **Corner Style:** Sharp `0px` corners throughout.
- **Hairline Module Grid & Cards (`.results-frame` + `.module-grid` + `.module-card`):** Outer `1px solid var(--line)` frame containing a CSS Grid (`repeat(auto-fill, minmax(278px, 1fr))`) whose `1px` gap over `background: var(--line)` draws razor-sharp interior grid dividers with zero doubled borders. Each card (`padding: 12px 14px 0`, `min-height: 176px`, `contain: layout style paint`) holds a top telemetry row (era + evidence tags left, relative push age + red `Archivo Narrow` star count right), `JetBrains Mono` repo link, 3-line clamped description, dotted-rule clickable subcategory jump row, and flush two-zone action footer. Hover tints card background to `--surface-subtle` and highlights the repo slug in `--red-text`.
- **Compact Index Table (`.index-table`):** Dense tabular alternate view (`padding: 9px 12px` cells, `--surface-subtle` uppercase `Archivo Narrow` `th` with `1px solid var(--line-strong)` bottom border, `--line-soft` row dividers, right-aligned tabular Updated/Stars/Actions columns).

### Inputs & Controls

- **Command Search Input (`.search-input`):** Full-width `36px` tall (`32px` mobile), `1.5px solid var(--line-strong)`, `0px` radius, `--surface` background, `13px` text, `padding: 0 64px 0 34px` accommodating a leading search icon, a conditional clear button (`.search-clear.visible`), and a trailing `/` monospace keycap hint. Caret uses `--red-text`.
- **Subcategory Rail Filter (`.rail-search`):** Compact `30px` tall input inside the rail (`1px solid var(--line)`, `0px` radius, `12px` text).
- **Segmented Controls (`.seg-group` + `.seg-btn`):** `36px` min-height track (`padding: 3px`, `gap: 3px`, `1px solid var(--line)`, `--surface-subtle`). Active sort toggles fill `--red-fill` with white text; active view-density toggles (`.ink-active`) fill `--active-slab-bg` with `--active-slab-fg`.
- **Filter Selects (`.ctl-select`):** `36px` tall (`32px` mobile), `1px solid var(--line)`, `0px` radius, custom inline SVG chevron (`background-position: right 9px center`), darkening border to `--line-strong` on hover.

### Navigation

- **Header Utility Nav (`.utility-nav`):** `12px` weight `600` links (`padding: 6px 9px`) with transparent `1px` resting border that reveals `--surface-hover` and `--line` border on hover; hidden below `960px` (all destinations remain accessible in the anchored footer).
- **7-Slot Numbered Domain Strip (`.domain-strip` + `.dom-tab`):** Edge-to-edge domain tabs (`padding: 9px 11px`) pairing a solid numbered stamp (`ALL` in ink/red, `01`–`06` in `--red-fill`) with bold `12px` label and right-aligned tabular count. Pressed tab inverts to `--active-slab-bg` (`#111111` light / `#262626` dark) with a `3px` bottom `--red-fill` indicator bar.
- **Pagination Bar (`.pager` + `.pg-btn`):** Left-aligned monospace range summary and right-aligned `30px`-tall square page buttons (`min-width: 32px`); current page (`aria-current="page"`) fills `--red-fill` with white text, disabled buttons drop to `opacity: 0.4`.

### Prompt Inspector Drawer

Right-docked modal `<dialog class="inspector">` (`width: min(470px, 100vw)`, `height: 100dvh`, `border-left: 2px solid var(--line-strong)`, `box-shadow: var(--shadow-drawer)`, backdrop `rgba(10, 10, 10, 0.5)`) opened via `showModal()` with Escape and backdrop-click dismissal. Contains a `--surface-subtle` header (`border-bottom: 2px solid var(--line-strong)`) with `15px` mono repo title, domain/subcategory breadcrumb, and `30×30px` close button; a 3-column bordered telemetry strip (GitHub Stars in `--red-text`, ISO Last Push date, Era); full plain-English description; a `herdr-app` vs `hc CLI` prompt mode switcher above a `1.5px`-bordered `<pre class="prompt-pre">` block; primary Copy Prompt + secondary GitHub action row; and a complete Verified v2 Signals list pairing human-readable labels with raw evidence tokens.

## Do's and Don'ts

### Do

- **Do** keep corners strictly sharp (`0px` radius) across every surface, input, button, badge, drawer, and toast, explicitly setting `border-radius: 0` on native form controls.
- **Do** separate workspace modules with `1px` hairlines (`--line`), `1px` dotted secondary rules, and `2px` structural ink borders (`--line-strong`) instead of card drop shadows.
- **Do** pair `Archivo Narrow` (`tabular-nums`) for counts/headings, `Noto Sans` for compact prose, and `JetBrains Mono` for repo slugs, evidence tags, timestamps, and agent prompts.
- **Do** use `--red-fill` for solid red backgrounds with white text and `--red-text` for red ink on paper/sumi surfaces so both light and dark modes maintain accessible contrast.
- **Do** preserve full keyboard operability (`/` search, `0`–`6` domain jump, `V` view toggle, `Escape` clear/close, visible `2px solid var(--focus)` outlines) and `@media (prefers-reduced-motion: reduce)` motion collapse.
- **Do** draw all icons as `1.5px`-stroke square-cap miter-join inline SVGs inheriting `currentColor`.

### Don't

- **Don't** introduce rounded corners (`border-radius > 0`), glassmorphic blur panels, or floating card drop shadows inside the main workspace.
- **Don't** spread signal red across decorative backgrounds, long body copy, or inactive containers; keep it restricted to taxonomy stamps, active states, star counts, focus outlines, and primary copy actions.
- **Don't** reuse the green confirmation token (`--ok`) for badges, links, or status chrome outside transient clipboard-copied feedback.
- **Don't** use emoji, icon fonts, or rounded-cap icon sets in place of `1.5px` square-cap inline SVGs.
- **Don't** drop readable prose below `12.5px` or metadata labels below `11px`, and never omit `tabular-nums` on dynamic counters or star columns.
- **Don't** add inline `style=""` overrides or un-tokenized shadow values when extending components; promote recurring styling to CSS classes and `:root` / `[data-theme="dark"]` custom properties.
