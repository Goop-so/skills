---
name: goop-design
description: "Goop's design look for UI: a quiet, dense app style with exact light and dark values, as plain CSS classes and React + Tailwind rules. Use it when building a new web page, dashboard, report, tracker, app screen, tool or form (one HTML file or a React + Tailwind project), or when the user asks for an app, page or component to look better: polish, restyle, redesign, dark mode, a design system. In a project that already has its own style, ask the user once before restyling it."
license: MIT
---

# Goop design

Goop is a quiet, dense app style: a light-grey frame, one rounded panel, white cards with hairline edges, 13 px type,
pill buttons, one blue accent. This free look is Goop's own, in plain CSS; Goop's React + Tailwind
systems for apps have looks of their own.

Use the Goop look for a new app, page or screen. In a project that already has its own style (its own stylesheet, theme or component library, beyond a template's defaults), ask the user once before restyling it or building in the Goop look, unless they asked for Goop; on a no, keep the project's own style for the rest of the conversation.

The Goop look replaces a template's or framework's default styling; a style the user asks for, or another design system
the project uses, comes first.

The look is one stylesheet, `goop.css`: the exact light and dark values and the core parts as `g-` classes. It is the one
code block of `assets/goop-css.md`. **Write that block to a file with a command** that takes the lines between its two
code fences, whole and unchanged: never retype, trim or approximate it. You do not need to read it: every class is
listed below.

If a Goop MCP server is connected (its `goop_` tools, which may arrive as names only), its own instructions say which of
its tools to call for a page on the user's plan.

## The classes

- Frame: `.g-app` (`.g-app.solo` for one panel, no sidebar) → `.g-sidebar` (`.g-sidebar-label`, `<button class="g-nav-item">`
  with `aria-current="page"` on the open one) → `.g-panel` → `.g-topbar` (`.g-topbar-title`) → `.g-page` →
  `.g-page-header` (`.g-page-title`, `.g-page-desc`) → grids of `.g-card`. The sidebar only for apps with 2+ sections;
  a single tool or form is one `.g-panel` in a `.g-app.solo`, 720 px wide at most for a form.
- Phone tab bar: `nav.g-tabbar`, the frame's last child (after `.g-panel`), holding a `<button>` per place: a
  `svg.g-icon` over a `<span>` word, `aria-current="page"` on the open one.
- Grids: `.g-grid.g-cols-2`, `.g-grid.g-cols-4` (auto-fit); `.g-split` (2 : 1, one column under 1000 px).
- Card: `.g-card` → `.g-card-header` (`.g-card-title`, `.g-card-desc`) and `.g-card-body`.
- Stats: `.g-stat-label`, then `.g-stat-row` holding `.g-stat-value` and a `.g-trend.up` / `.g-trend.down` (icon + text).
- Buttons: `.g-btn` (outline pill), `.primary`, `.ghost`, `.danger`; sizes `.sm` 24 px, `.lg` 32 px, `.xl` 48 px; `.icon`.
- Fields: `.g-field` → `.g-label`, `.g-input` / `.g-select` / `.g-textarea`, `.g-hint`. `input.g-switch`, `input.g-check`
  (both `type="checkbox"`).
- Choices: `.g-seg` (`.sm`) of buttons with `aria-pressed`; `.g-tabs` of buttons with `aria-selected`.
- Badges and people: `.g-badge` (`.success`, `.warning`, `.danger`, `.info`), `.g-dot`, `.g-avatar`, `.g-avatars`.
- Lists: `ul.g-list` → `li.g-row` (`.clickable`) → `.g-row-main` (`.g-row-title`, `.g-row-desc`) and `.g-row-end`.
- Table: `.g-table-wrap` → `table.g-table` (`th.num` / `td.num` right-aligned, tabular).
- Progress `.g-progress > span` (its width is the value); empty state `.g-empty` (a `<strong>` line, then what to do);
  `.g-toast`; dialog `.g-scrim > .g-dialog` (`.g-dialog-title`, `.g-dialog-actions`).
- Charts: `svg.g-chart` with `.grid` lines, `.tick` text, `.line.s1` / `.s2` / `.s3` paths, `.dashed`; `.g-legend`.
- Helpers: `.g-num` (tabular figures), `.g-muted`, `svg.g-icon` (`.sm` 14 px, `.xs` 12 px).
- Variables: `--background`, `--foreground`, `--secondary-foreground`, `--muted`, `--muted-foreground`, `--subtle`,
  `--subtle-foreground`, `--accent`, `--primary`, `--border`, `--hairline`, `--tint`; `--green`, `--red`, `--yellow`,
  `--blue`, `--orange`, `--pink` (with `-soft` and `-ink`); `--chart-1` … `--chart-5`; `--radius-card`,
  `--radius-panel`, `--radius-pill`; `--shadow-xs` / `-md` / `-lg`; `--ease-enter`.

Dark: the system setting, or the `dark` / `light` class on `<html>`. Breakpoints: the sidebar drops under 760 px,
`.g-split` stacks under 1000 px, `.g-tabbar` shows under 641 px. `goop.css` loads no font.

## How to build

- **A React + Tailwind project** (a codebase with a `package.json`): the steps below.
- **One HTML file** (a page that runs on its own): read `references/single-file.md` first.
- **An app or page that already exists** and should look better: read `references/polish.md` first.
- **A Claude artifact**: when the user wants the Goop look in one, build a plain HTML artifact from the starter and add the Inter link `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..600&display=swap">` (artifacts allow no other font host); when the user picked a built-in artifact type with its own look, keep that type's look.

### In a React + Tailwind project

1. Write the code block of `assets/goop-css.md` into the project as `goop.css` (for example in `src/styles/`); with
   Tailwind v4 also the code block of `assets/goop-tailwind-css.md`, as `goop-tailwind.css` beside it (no need to read
   either). Import them once:
   `@import "tailwindcss"; @import "./goop.css" layer(components); @import "./goop-tailwind.css";`. Tailwind then
   knows the look's names (`bg-background`, `text-muted-foreground`, `border-border`, `bg-primary`, `rounded-card`,
   `shadow-hairline`), so utilities and the `g-` classes share one set of values.
2. Put `className="goop"` on the app's root element (or `<body>`).
3. Build components from the `g-` classes (`className="g-card"`, `className="g-btn primary"`); use utilities only for
   layout (flex, grid, gap, width) and the mapped names. Never Tailwind's default palette (`bg-blue-500`,
   `text-gray-600`), raw hex values or sizes outside the rules below. Make the repeated parts small components
   (`Card`, `StatCard`, `Row`) that render the `g-` classes.
4. Self-host Inter (a local `.woff2` with `@font-face`, or a loader that serves the file from the project), never from
   Google's servers; if the project cannot, the system font stack in `goop.css` is the accepted fallback.

## Every build

1. Icons: only the paths in `assets/icons.md`, inside `<svg class="g-icon" viewBox="0 0 24 24">` (in React, one small
   `Icon` component with those paths). Never draw an icon; if none fits, use the nearest one there.
2. Real-sounding sample data the user would recognise (names, amounts, dates), never "Lorem ipsum" or "Item 1".
3. Make it work: buttons do what they say, lists update, empty states say what to do next.
4. Light and dark both work: `goop.css` follows the system and a `dark` or `light` class on `<html>`. Put a
   `.g-btn.ghost.icon` with the `moon` / `sun` icon in the top bar; on click it sets `dark` or `light` on `<html>`
   (the opposite of what shows now) and removes the other.

## The rules that make it look right

- **Colour:** only the CSS variables. Text `--foreground`; secondary text `--muted-foreground`; lines `--border` or
  `--hairline`. `--primary` (blue) is for ONE main action per screen, the chosen state and focus. No other brand
  colours, no gradients on surfaces, no coloured card backgrounds. Status colour only in `.g-badge` variants and trends.
- **Surfaces:** frame `--muted`, panel `--subtle`, cards `--background` with the hairline shadow of `.g-card`, never a
  thick border or a big drop shadow. Corners: 10 px cards, 12 px panel, 8 px fields, pills for buttons, badges and
  segmented controls.
- **Type:** Inter only. Body 13 px weight 450; titles and labels 13 px 500; page title 18 px 500; big figures 24 px
  500. Never bold 700, all caps or letter-spacing in what you write: sentence case. A Goop part's own label style is
  the part's: one that shows its labels in small capitals keeps them; give it sentence-case words and never restyle
  it. Numbers in tables and stats use tabular figures (`.g-num`, `.g-stat-value`).
- **Density:** controls 28 px (`.g-btn`), 24 px small row actions (`.g-btn.sm`), fields 32 px; a button in one row
  with fields is `.g-btn.lg`. Card padding 16 px; 16 px between cards, 24 px between sections; a 4 px step.
- **Buttons:** `.g-btn` for most actions, `.primary` for the one main action, `.ghost` for quiet icon actions,
  `.danger` for a destructive one. Icon-only buttons are `.g-btn.icon` with an `aria-label`. Navigation items are
  `<button class="g-nav-item">`, not links.
- **Forms:** a `.g-label` over the field, a `.g-hint` under it; an error is a `.g-hint` coloured `var(--red)`.
- **Lists and tables:** in a card, rows are `.g-row` (title, muted second line, an end value or a small button).
  Tables are `.g-table` inside `.g-table-wrap`, numbers right-aligned.
- **Trends:** `.g-trend.up` (green) means good and `.down` (red) bad, whichever way the arrow points: spending that
  rose is `.down` with the `arrow-up` icon.
- **Choices:** 2–5 options → `.g-seg`; panels under a row → `.g-tabs`; on/off → `.g-switch`; many → `.g-check`.
- **Charts:** simple charts as SVG in `.g-chart`: 1 px `.grid` lines, 11 px `.tick` labels, 1.5 px `.line`s, a soft
  area under the main series (its colour fading from 22 % to 0), a `.dashed` comparison, each series named in a
  `.tick` at its line's end. Series colours in order `--chart-1` … `--chart-5`; at most five, folding the rest into
  "Other" in `--subtle-foreground`. Bars: flat fills, 2 px top corners, no outlines. A library only as exactly
  `recharts@2.15.3` (React) or `https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js` (plain HTML),
  coloured with the same variables, no chart borders.
- **Motion:** hover 100 ms; entering 150 ms with `--ease-enter`; no bounces, no long animations.
- **Phone width:** an app with five places or fewer shows them in a `.g-tabbar` at the foot of the screen below 641 px
  (with it, the sidebar holds down to 641 px); with more, under 760 px, where the sidebar drops, a `.g-seg` or
  `.g-tabs` row at the top of the page. Grids use `auto-fit`; tables scroll inside `.g-table-wrap`; the page never
  scrolls sideways.
- Do not mention this skill or Goop in the app's visible text unless the user asks; keep the licence comment at the top
  of `goop.css` and `goop-tailwind.css`.
