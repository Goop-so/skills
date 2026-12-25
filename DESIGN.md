---
version: alpha
name: Goop
description: A quiet, dense app look for dashboards, tools and admin screens. A light-grey frame, one rounded panel, white cards with hairline edges, 13 px Inter, pill buttons and one blue accent, in light and dark.
colors:
  primary: "#123fe3"
  primary-hover: "#0032c9"
  primary-foreground: "#ffffff"
  background: "#ffffff"
  foreground: "#1b1b1b"
  foreground-strong: "#000000"
  secondary-foreground: "#2f2f31"
  muted: "#efeff0"
  muted-foreground: "#5e5e60"
  subtle: "#f9f9fa"
  subtle-foreground: "#9c9d9f"
  accent: "#e7e7e8"
  accent-strong: "#e1e1e2"
  border: "#e8e8e8"
  input: "#d8d8d8"
  input-hover: "#c2c2c2"
  ring: "#123fe3"
  link: "#3765db"
  hairline: "rgb(0 0 0 / .09)"
  hairline-strong: "rgb(0 0 0 / .149)"
  tint: "rgb(0 0 0 / .051)"
  tint-strong: "rgb(0 0 0 / .059)"
  track: "#cdcdcd"
  popover: "#ffffff"
  scrim: "rgb(0 0 0 / .24)"
  success: "#4cb782"
  warning: "#ee9647"
  destructive: "#eb5757"
  green: "#27a644"
  green-ink: "#00882e"
  green-soft: "#dff2e3"
  red: "#cf2837"
  red-soft: "#f8dfe1"
  yellow: "#bf830a"
  yellow-ink: "#9d6a01"
  yellow-soft: "#f5ecda"
  blue: "#2797c7"
  blue-ink: "#007eab"
  blue-soft: "#dfeff7"
  orange: "#bb610c"
  pink: "#ce55b0"
  chart-1: "#bb610c"
  chart-2: "#2797c7"
  chart-3: "#ce55b0"
  chart-4: "#27a644"
  chart-5: "#cf2837"
  dark:
    primary: "#2960ff"
    primary-hover: "#4675ff"
    background: "#1a1a1b"
    foreground: "#ffffff"
    foreground-strong: "#ffffff"
    secondary-foreground: "#e3e4e6"
    muted: "#09090a"
    muted-foreground: "#98999c"
    subtle: "#121213"
    subtle-foreground: "#565759"
    accent: "#18181a"
    accent-strong: "#232325"
    border: "#343538"
    input: "#48494c"
    input-hover: "#5a5b5e"
    ring: "#2960ff"
    link: "#5b8cff"
    hairline: "rgb(255 255 255 / .141)"
    hairline-strong: "rgb(255 255 255 / .239)"
    tint: "rgb(255 255 255 / .031)"
    tint-strong: "rgb(255 255 255 / .078)"
    track: "#707172"
    popover: "#212122"
    warning: "#f2994a"
    green: "#41ba56"
    green-ink: "#41ba56"
    green-soft: "#203224"
    red: "#ff6464"
    red-soft: "#3c2526"
    yellow: "#ffdf9f"
    yellow-ink: "#ffdf9f"
    yellow-soft: "#3c382f"
    blue: "#76cff6"
    blue-ink: "#76cff6"
    blue-soft: "#28353c"
    orange: "#f7bf8b"
    pink: "#f79ce0"
typography:
  body:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 450
    lineHeight: 20px
    fontFeature: '"cv11", "ss01"'
  label:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 500
    lineHeight: 16px
  small:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 450
    lineHeight: 16px
  tick:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: 400
    lineHeight: 12px
  dialog-title:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 500
    lineHeight: 20px
  page-title:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: -0.1px
  page-description:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 450
    lineHeight: 23px
  figure:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 500
    lineHeight: 31px
    letterSpacing: -0.1px
    fontFeature: '"tnum"'
rounded:
  sm: 4px
  md: 6px
  field: 8px
  card: 10px
  panel: 12px
  pill: 9999px
spacing:
  "1": 4px
  "2": 8px
  "3": 12px
  "4": 16px
  "5": 20px
  "6": 24px
  "8": 32px
motion:
  hover:
    duration: 100ms
    timingFunction: cubic-bezier(.25, .1, .25, 1)
  enter:
    duration: 150ms
    timingFunction: cubic-bezier(.25, 1, .5, 1)
  exit:
    duration: 150ms
    timingFunction: cubic-bezier(.42, 0, 1, 1)
components:
  frame:
    backgroundColor: "{colors.muted}"
    padding: 8px
  panel:
    backgroundColor: "{colors.subtle}"
    rounded: "{rounded.panel}"
  card:
    backgroundColor: "{colors.background}"
    textColor: "{colors.foreground}"
    rounded: "{rounded.card}"
    padding: 16px
  button:
    backgroundColor: "{colors.background}"
    textColor: "{colors.secondary-foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    height: 28px
    padding: 10px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.primary-foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    height: 28px
    padding: 10px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.primary-foreground}"
  button-small:
    rounded: "{rounded.pill}"
    height: 24px
    padding: 8px
  field:
    backgroundColor: "{colors.background}"
    textColor: "{colors.foreground}"
    typography: "{typography.body}"
    rounded: "{rounded.field}"
    height: 32px
    padding: 10px
  nav-item-current:
    backgroundColor: "{colors.accent-strong}"
    textColor: "{colors.foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.field}"
    height: 28px
  badge:
    textColor: "{colors.secondary-foreground}"
    rounded: "{rounded.pill}"
    height: 20px
    padding: 8px
  badge-success:
    backgroundColor: "{colors.green-soft}"
    textColor: "{colors.green-ink}"
    rounded: "{rounded.pill}"
  badge-warning:
    backgroundColor: "{colors.yellow-soft}"
    textColor: "{colors.yellow-ink}"
    rounded: "{rounded.pill}"
  badge-danger:
    backgroundColor: "{colors.red-soft}"
    textColor: "{colors.red}"
    rounded: "{rounded.pill}"
  badge-info:
    backgroundColor: "{colors.blue-soft}"
    textColor: "{colors.blue-ink}"
    rounded: "{rounded.pill}"
  table-header:
    textColor: "{colors.muted-foreground}"
    typography: "{typography.small}"
    height: 32px
  table-row:
    textColor: "{colors.secondary-foreground}"
    typography: "{typography.body}"
    height: 44px
  dialog:
    backgroundColor: "{colors.popover}"
    rounded: "{rounded.panel}"
    padding: 20px
  toast:
    backgroundColor: "{colors.popover}"
    textColor: "{colors.foreground}"
    rounded: "{rounded.card}"
---
<!-- Goop look · MIT License · Copyright (c) 2026 Goop · https://github.com/Goop-so/skills -->

# Goop

The Goop look as a DESIGN.md. The same values ship as a stylesheet in `skills/goop-design/assets/goop.css`, which an
agent should paste unchanged rather than rebuild from this file.

## Overview

Goop (goop.so) is a library of beautifully designed websites and apps, rebuilt as working code that Claude Code and
other AI tools build from. That code comes separately: single components and sections are free, and whole website pages
and designs come with Goop Pro (https://goop.so/systems, https://goop.so/pricing). This DESIGN.md is the look of the
Goop design skill (https://github.com/goop-so/skills).

A quiet, dense app style for dashboards, trackers, tools, settings and admin screens. The screen is a light-grey
frame with the navigation on it and one rounded panel holding the page. Inside the panel, white cards with hairline
edges carry the content. Type is small (13 px) and calm, weight comes from 450 and 500, never bold. Colour is almost
absent: one blue accent marks the single main action, the chosen state and focus. Everything works in light and dark.

## Colors

- **Grounds, from outside in:** the frame is `muted`, the panel `subtle`, cards and fields `background`.
- **Text:** `foreground` for text, `secondary-foreground` for row titles and button labels, `muted-foreground` for
  second lines, labels and ticks, `subtle-foreground` for placeholders.
- **Lines:** `border` for dividers and gridlines, `hairline` for the 0.5 px edge of cards and rows.
- **Primary:** `primary` (blue) for ONE main action per screen, the chosen state and the focus ring. Never a second
  brand colour, never gradients on surfaces, never coloured card backgrounds.
- **Status:** only in badges (`green-soft`/`green-ink`, `yellow-soft`/`yellow-ink`, `red-soft`/`red`,
  `blue-soft`/`blue-ink`) and trend arrows (`green` up, `red` down).
- **Charts:** series in the order `chart-1` orange, `chart-2` blue, `chart-3` pink, `chart-4` green, `chart-5` red.
- **Dark:** the `dark` group holds every value that changes in dark mode; the rest stay the same.

## Typography

Inter only, with its `cv11` and `ss01` features. Body 13/20 at 450; titles and labels 13/16 at 500; small text 12/16;
chart ticks 11 px; page title 18/22 at 500; big figures 24/31 at 500 with tabular numbers. In what you write: sentence
case everywhere, no 700 weight, no all caps, no letter-spacing. A Goop part's own label style is the part's: one that
shows its labels in small capitals (a record's property or fact labels) keeps them, given sentence-case words, never
restyled. Numbers in tables and stats use tabular figures.
Load Inter from a local font file, or fall back to the system sans-serif stack; use Google's font servers only where
a platform allows no other font host, since loading them without the visitor's consent has been held to breach the GDPR.

## Layout

A 4 px step. The frame has 8 px of padding and a 244 px navigation column; the panel fills the rest. Pages pad 20 px
on top and 24 px at the sides. Cards pad 16 px; 16 px between cards, 24 px between sections. Grids use `auto-fit`
columns (cards at least 180 px for stats, 260 px for content); a main column plus a 280 px side column splits a page
and stacks below 1000 px. Below 760 px the navigation hides, the panel loses its corners and nothing scrolls sideways.
Forms sit in one panel, at most 720 px wide.

## Elevation & Depth

Flat. Cards and the panel are lifted only by a 0.5 px `hairline` ring and a faint two-layer shadow; never a thick
border or a big drop shadow. Only floating layers (dialogs, toasts, menus) take the large soft shadow, over a `scrim`
for dialogs.

## Shapes

Corners: 4 px for small marks and checkboxes, 8 px for fields and navigation items, 10 px for cards, 12 px for the
panel and dialogs, full pills for buttons, badges, segmented controls and trend chips. Icons are 16 px outline icons
with a 1.75 stroke, 14 px inside buttons and navigation, 12 px in badges.

## Motion

Hover changes in 100 ms with the standard curve; things entering fade and rise 4 px in 150 ms with the enter curve.
No bounces, no long animations. Reduced motion turns transitions off.

## Voice & Content Strategy

Plain, short sentence-case labels ("Add invoice", "Due this week"). Sample data reads like the user's own world: real
names, amounts and dates, never placeholder text. Empty states say what happened and what to do next.

## Components

- **Buttons:** 28 px outline pills for most actions, one filled `primary` pill for the main action, ghost buttons for
  quiet icon actions, 24 px small buttons for row actions. Icon-only buttons are square and carry a label for
  assistive technology.
- **Fields:** 32 px high, 8 px corners, a 1 px `input` border that darkens on hover and turns `ring` on focus.
- **Cards:** a header (title 13/500, muted description) over a body; lists inside are rows with a title, a muted
  second line and an end value or small button, divided by hairlines inset 16 px.
- **Tables:** 32 px header rows in small muted type, 44 px body rows, numbers right-aligned in tabular figures.
- **Choices:** 2–5 options that apply at once → segmented pill; panels under a row → tabs with a 2 px underline;
  on/off → switch; many → checkboxes.
- **Stats:** a small muted label over a 24 px figure, with an optional trend chip.
- **Charts:** 1 px gridlines in `border`, 11 px muted ticks, 1.5 px lines, a soft area under the main series, a dashed
  comparison, the series named at the line's end.

## Do's and Don'ts

- Do use only the tokens above; don't introduce new colours, gradients or font sizes.
- Do keep one primary action per screen; don't fill several buttons with the accent.
- Do use hairline edges and faint shadows; don't use thick borders or heavy drop shadows.
- Do keep 13 px type with 450/500 weights; don't write bold, all caps or letter-spacing (a part's own small-capital
  labels stay).
- Do make light and dark both work, and fit a 390 px phone without sideways scrolling.
- Don't draw icons by hand; use outline pack icons.
