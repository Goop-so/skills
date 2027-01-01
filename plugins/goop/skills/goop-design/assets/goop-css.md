# goop.css

The Goop look's stylesheet: the code block below is `goop.css`, whole.

```css
/* Goop look · MIT License · Copyright (c) 2026 Goop · https://github.com/Goop-so/skills */
/* Goop look — the look's tokens and core parts as plain CSS classes, light and dark.
   Paste this whole file, unchanged, into the page's <style>, and put everything inside an element with class="goop"
   (on a plain page: <body class="goop">). Everything is scoped to .goop, so it also works inside a host page.
   Dark mode follows the system; class="dark" (or "light") on <html> or on the .goop element forces one. */

.goop {
  color-scheme: light;
  --background: #ffffff; --foreground: #1b1b1b; --foreground-strong: #000000;
  --secondary-foreground: #2f2f31; --muted: #efeff0; --muted-foreground: #5e5e60;
  --subtle: #f9f9fa; --subtle-foreground: #9c9d9f;
  --accent: #e7e7e8; --accent-strong: #e1e1e2;
  --primary: #123fe3; --primary-hover: #0032c9; --primary-foreground: #ffffff;
  --border: #e8e8e8; --input: #d8d8d8; --input-hover: #c2c2c2; --ring: #123fe3; --link: #3765db;
  --hairline: rgb(0 0 0 / .09); --hairline-strong: rgb(0 0 0 / .149);
  --tint: rgb(0 0 0 / .051); --tint-strong: rgb(0 0 0 / .059);
  --track: #cdcdcd; --popover: #ffffff; --scrim: rgb(0 0 0 / .24);
  --success: #4cb782; --warning: #ee9647; --destructive: #eb5757;
  --green: #27a644; --green-ink: #00882e; --green-soft: #dff2e3;
  --red: #cf2837; --red-soft: #f8dfe1;
  --yellow: #bf830a; --yellow-ink: #9d6a01; --yellow-soft: #f5ecda;
  --blue: #2797c7; --blue-ink: #007eab; --blue-soft: #dfeff7;
  --orange: #bb610c; --pink: #ce55b0;
  --chart-1: var(--primary); --chart-2: #00ab2e; --chart-3: #00a79a; --chart-4: #ff5c58; --chart-5: #e47600;
  --shadow-xs: 0 3px 6px -2px rgb(0 0 0 / .02), 0 1px 1px 0 rgb(0 0 0 / .04);
  --shadow-md: 0 6px 18px 0 rgb(0 0 0 / .02), 0 3px 9px 0 rgb(0 0 0 / .04), 0 1px 1px 0 rgb(0 0 0 / .04);
  --shadow-lg: 0 9px 48px 0 rgb(0 0 0 / .08), 0 6px 24px 0 rgb(0 0 0 / .1), 0 1px 1px 0 rgb(0 0 0 / .04);
  --font-sans: InterVariable, Inter, ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
  --radius: 8px; --radius-sm: 4px; --radius-md: 6px; --radius-card: 10px; --radius-panel: 12px; --radius-pill: 9999px;
  --ease-standard: cubic-bezier(.25, .1, .25, 1); --ease-enter: cubic-bezier(.25, 1, .5, 1); --ease-exit: cubic-bezier(.42, 0, 1, 1);
}
@media (prefers-color-scheme: dark) {
  :root:not(.light) .goop:not(.light) {
    color-scheme: dark;
    --background: #1a1a1b; --foreground: #ffffff; --foreground-strong: #ffffff;
    --secondary-foreground: #e3e4e6; --muted: #09090a; --muted-foreground: #98999c;
    --subtle: #121213; --subtle-foreground: #656668; --accent: #18181a; --accent-strong: #232325;
    --primary: #2960ff; --primary-hover: #1c4eed; --border: #343538; --input: #48494c; --input-hover: #5a5b5e; --ring: #2960ff; --link: #5b8cff;
    --hairline: rgb(255 255 255 / .141); --hairline-strong: rgb(255 255 255 / .239);
    --tint: rgb(255 255 255 / .031); --tint-strong: rgb(255 255 255 / .078); --track: #707172; --popover: #212122;
    --warning: #f2994a;
    --green: #41ba56; --green-ink: #41ba56; --green-soft: #203224; --red: #ff6464; --red-soft: #3c2526;
    --yellow: #ffdf9f; --yellow-ink: #ffdf9f; --yellow-soft: #3c382f; --blue: #76cff6; --blue-ink: #76cff6; --blue-soft: #28353c;
    --orange: #f7bf8b; --pink: #f79ce0;
    --chart-2: #00ec43; --chart-3: #00e2d0; --chart-4: #ffaba3; --chart-5: #ffaf78;
    --shadow-xs: 0 .5px 1px 1px rgb(0 0 0 / .3);
  }
}
:root.dark .goop:not(.light), .goop.dark {
  color-scheme: dark;
  --background: #1a1a1b; --foreground: #ffffff; --foreground-strong: #ffffff;
  --secondary-foreground: #e3e4e6; --muted: #09090a; --muted-foreground: #98999c;
  --subtle: #121213; --subtle-foreground: #656668; --accent: #18181a; --accent-strong: #232325;
  --primary: #2960ff; --primary-hover: #1c4eed; --border: #343538; --input: #48494c; --input-hover: #5a5b5e; --ring: #2960ff; --link: #5b8cff;
  --hairline: rgb(255 255 255 / .141); --hairline-strong: rgb(255 255 255 / .239);
  --tint: rgb(255 255 255 / .031); --tint-strong: rgb(255 255 255 / .078); --track: #707172; --popover: #212122;
  --warning: #f2994a;
  --green: #41ba56; --green-ink: #41ba56; --green-soft: #203224; --red: #ff6464; --red-soft: #3c2526;
  --yellow: #ffdf9f; --yellow-ink: #ffdf9f; --yellow-soft: #3c382f; --blue: #76cff6; --blue-ink: #76cff6; --blue-soft: #28353c;
  --orange: #f7bf8b; --pink: #f79ce0;
  --chart-2: #00ec43; --chart-3: #00e2d0; --chart-4: #ffaba3; --chart-5: #ffaf78;
  --shadow-xs: 0 .5px 1px 1px rgb(0 0 0 / .3);
}

/* ---- base ---------------------------------------------------------------------------------------------------- */
.goop, .goop *, .goop *::before, .goop *::after { box-sizing: border-box; }
.goop { font: 450 13px/20px var(--font-sans); color: var(--foreground); background: var(--muted);
  -webkit-font-smoothing: antialiased; font-feature-settings: "cv11", "ss01"; }
.goop :where(h1, h2, h3, p) { margin: 0; }
.goop :where(button, input, select, textarea) { font: inherit; color: inherit; }
.goop [hidden] { display: none !important; } /* the hidden attribute always wins over a part's own display */
.goop button { cursor: pointer; }
:where(.goop) a { color: inherit; text-decoration: none; } /* a classed link (a nav item, a row title) keeps its part's colour */
:where(.goop) a:not([class]) { color: var(--link); }
.goop :focus-visible { outline: 1px solid var(--ring); outline-offset: -1px; }
.g-num { font-variant-numeric: tabular-nums; }
.g-muted { color: var(--muted-foreground); }
.g-icon { width: 16px; height: 16px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.75; stroke-linecap: round; stroke-linejoin: round; }
.g-icon.sm { width: 14px; height: 14px; } .g-icon.xs { width: 12px; height: 12px; }

/* ---- app frame: a grey frame, the nav on it, one rounded panel ----------------------------------------------- */
.g-app { display: grid; grid-template-columns: 244px minmax(0, 1fr); min-height: 100vh; background: var(--muted); padding: 8px 8px 8px 0; }
.g-sidebar { display: flex; flex-direction: column; gap: 2px; padding: 7px 12px; }
.g-sidebar-label { font: 500 12px/16px var(--font-sans); color: var(--muted-foreground); padding: 14px 8px 6px; }
.g-nav-item { display: flex; align-items: center; gap: 6px; height: 28px; padding: 0 8px; border-radius: var(--radius);
  font: 500 13px/16px var(--font-sans); color: var(--foreground); background: none; border: 0; text-align: left; width: 100%;
  transition: background-color 100ms var(--ease-standard); }
.g-nav-item .g-icon { width: 14px; height: 14px; color: var(--muted-foreground); }
.g-nav-item:hover { background: var(--tint-strong); }
.g-nav-item[aria-current] { background: var(--accent-strong); }
.g-panel { background: var(--subtle); border-radius: var(--radius-panel); box-shadow: 0 0 0 .5px var(--hairline), var(--shadow-xs);
  display: flex; flex-direction: column; min-width: 0; overflow: hidden; }
.g-topbar { height: 44px; flex: none; display: flex; align-items: center; gap: 8px; padding: 0 16px 0 14px; border-bottom: 1px solid var(--border); }
.g-topbar-title { font: 500 13px/16px var(--font-sans); color: var(--secondary-foreground); padding-left: 10px; }
.g-page { padding: 20px 24px 32px; display: flex; flex-direction: column; gap: 24px; overflow: auto; }
.g-page-header { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 16px; }
.g-page-title { font: 500 18px/22px var(--font-sans); color: var(--foreground); letter-spacing: -.1px; }
.g-page-desc { font: 450 15px/23px var(--font-sans); color: var(--muted-foreground); margin-top: 2px; }
.g-app.solo { grid-template-columns: minmax(0, 1fr); padding: 8px; } /* one panel, no sidebar */
@media (max-width: 760px) { .g-app, .g-app.solo { grid-template-columns: 1fr; padding: 0; } .g-sidebar { display: none; } .g-panel { border-radius: 0; } .g-page { padding: 16px; } }

/* ---- phone tab bar: an app's five places or fewer at the foot of the screen below 641 px, the frame's last child --- */
.g-tabbar { display: none; }
.g-tabbar button { flex: 1 1 0; min-width: 44px; min-height: 48px; padding: 8px 0; border: 0; background: none; border-radius: var(--radius);
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px;
  font: 500 12px/13px var(--font-sans); color: var(--muted-foreground); transition: color 100ms var(--ease-standard); }
.g-tabbar button:hover, .g-tabbar button:active { color: var(--secondary-foreground); }
.g-tabbar button[aria-current="page"] { color: var(--foreground); }
.g-tabbar .g-icon { width: 40px; height: 24px; padding: 2px 10px; border-radius: var(--radius-pill); transition: background-color 100ms var(--ease-standard); }
.g-tabbar button:active .g-icon { background: var(--tint); }
.g-tabbar button[aria-current="page"] .g-icon { background: var(--accent-strong); }
.g-tabbar button span { max-width: 100%; padding: 0 4px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
@media (max-width: 640px) {
  .g-app:has(> .g-tabbar) { grid-template-rows: 1fr auto; }
  .g-tabbar { display: flex; position: sticky; bottom: 0; z-index: 30; padding: 0 8px env(safe-area-inset-bottom, 0px);
    background: var(--subtle); border-top: .5px solid var(--accent-strong); }
}
/* with a tab bar, the sidebar holds down to 641 px, so the bar takes over where it leaves */
@media (min-width: 641px) and (max-width: 760px) {
  .g-app:has(> .g-tabbar) { grid-template-columns: 244px minmax(0, 1fr); padding: 8px 8px 8px 0; }
  .g-app:has(> .g-tabbar) > .g-sidebar { display: flex; }
  .g-app:has(> .g-tabbar) > .g-panel { border-radius: var(--radius-panel); }
  .g-app:has(> .g-tabbar) .g-page { padding: 20px 24px 32px; }
}

/* ---- grids ------------------------------------------------------------------------------------------------------ */
.g-grid { display: grid; gap: 16px; }
.g-cols-2 { grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }
.g-cols-4 { grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); }
.g-split { display: grid; gap: 24px; grid-template-columns: minmax(0, 2fr) minmax(280px, 1fr); align-items: start; }
@media (max-width: 1000px) { .g-split { grid-template-columns: 1fr; } }

/* ---- card ------------------------------------------------------------------------------------------------------- */
.g-card { background: var(--background); border-radius: var(--radius-card); box-shadow: 0 0 0 .5px var(--hairline), var(--shadow-xs);
  display: flex; flex-direction: column; min-width: 0; }
.g-card-body { padding: 16px; display: flex; flex-direction: column; gap: 12px; }
.g-card-header { padding: 16px; display: flex; align-items: flex-start; justify-content: space-between; gap: 16px; border-bottom: .5px solid var(--hairline); }
.g-card-title { font: 500 13px/16px var(--font-sans); color: var(--foreground); }
.g-card-desc { font: 450 12px/18px var(--font-sans); color: var(--muted-foreground); margin-top: 2px; }

/* ---- stat ------------------------------------------------------------------------------------------------------- */
.g-stat-label { font: 450 12px/18px var(--font-sans); color: var(--muted-foreground); }
.g-stat-row { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.g-stat-value { font: 500 24px/31px var(--font-sans); letter-spacing: -.1px; color: var(--foreground); font-variant-numeric: tabular-nums; }
.g-trend { display: inline-flex; align-items: center; gap: 2px; height: 24px; padding: 0 8px; border-radius: var(--radius-pill);
  box-shadow: inset 0 0 0 1px var(--hairline); font: 450 12px/16px var(--font-sans); color: var(--secondary-foreground); }
.g-trend .g-icon { width: 12px; height: 12px; stroke-width: 2; }
.g-trend.up .g-icon { color: var(--green); } .g-trend.down .g-icon { color: var(--red); }

/* ---- buttons: pills; primary is the one blue fill on a screen ------------------------------------------------- */
.g-btn { display: inline-flex; align-items: center; justify-content: center; gap: 6px; height: 28px; padding: 0 10px; border-radius: var(--radius-pill);
  border: 0; font: 500 13px/16px var(--font-sans); white-space: nowrap; background: var(--background); color: var(--secondary-foreground);
  box-shadow: inset 0 0 0 1px var(--hairline-strong), var(--shadow-xs); transition: background-color 100ms var(--ease-standard), box-shadow 100ms var(--ease-standard); }
.g-btn:hover { background: color-mix(in srgb, var(--background), var(--foreground) 4%); }
.g-btn:active { background: color-mix(in srgb, var(--background), var(--foreground) 7%); }
.g-btn.primary { background: var(--primary); color: var(--primary-foreground); box-shadow: none; }
.g-btn.primary:hover { background: var(--primary-hover); }
.g-btn.ghost { background: transparent; box-shadow: none; }
.g-btn.ghost:hover { background: var(--tint-strong); }
.g-btn.danger { color: var(--red); }
.g-btn.sm { height: 24px; padding: 0 8px; font-size: 12px; gap: 4px; }
.g-btn.lg { height: 32px; padding: 0 12px; }
.g-btn.xl { height: 48px; padding: 0 18px; font-size: 15px; }
.g-btn.icon { width: 28px; padding: 0; } .g-btn.icon.sm { width: 24px; }
.g-btn:disabled { opacity: .5; cursor: not-allowed; }
.g-btn .g-icon { width: 14px; height: 14px; }

/* ---- fields ------------------------------------------------------------------------------------------------------ */
.g-field { display: flex; flex-direction: column; gap: 6px; }
.g-label { font: 500 12px/16px var(--font-sans); color: var(--secondary-foreground); }
.g-input, .g-select, .g-textarea { height: 32px; padding: 0 10px; border-radius: var(--radius); border: 1px solid var(--input);
  background: var(--background); color: var(--foreground); font: 450 13px/20px var(--font-sans); width: 100%; transition: border-color 100ms var(--ease-standard); }
.g-textarea { height: auto; min-height: 80px; padding: 6px 10px; resize: vertical; }
.g-input:hover, .g-select:hover, .g-textarea:hover { border-color: var(--input-hover); }
.g-input:focus, .g-select:focus, .g-textarea:focus { outline: 1px solid var(--ring); outline-offset: -1px; border-color: var(--ring); }
.g-input::placeholder, .g-textarea::placeholder { color: var(--subtle-foreground); }
.g-hint { font: 450 12px/16px var(--font-sans); color: var(--muted-foreground); }

/* ---- switch, checkbox -------------------------------------------------------------------------------------------- */
.g-switch { appearance: none; width: 28px; height: 16px; border-radius: var(--radius-pill); background: var(--track); position: relative; margin: 0;
  cursor: pointer; flex: none; transition: background-color 150ms var(--ease-standard); }
.g-switch::after { content: ""; position: absolute; top: 2px; left: 2px; width: 12px; height: 12px; border-radius: 50%; background: #fff;
  box-shadow: 0 1px 2px rgb(0 0 0 / .2); transition: transform 150ms var(--ease-enter); }
.g-switch:checked { background: var(--primary); } .g-switch:checked::after { transform: translateX(12px); }
.g-check { appearance: none; width: 14px; height: 14px; border-radius: var(--radius-sm); border: 1px solid var(--input); background: var(--background);
  margin: 0; flex: none; cursor: pointer; display: inline-grid; place-content: center; }
.g-check:checked { background: var(--primary); border-color: var(--primary); }
.g-check:checked::after { content: ""; width: 7px; height: 4px; border: solid #fff; border-width: 0 0 1.5px 1.5px; transform: translateY(-1px) rotate(-45deg); }

/* ---- segmented control (2–5 short options) and tabs --------------------------------------------------------------- */
.g-seg { display: inline-flex; padding: 0; gap: 2px; border-radius: var(--radius-pill); box-shadow: inset 0 0 0 1px var(--hairline); height: 28px; }
.g-seg button { border: 0; background: none; height: 28px; padding: 0 10px; border-radius: var(--radius-pill); font: 500 13px/16px var(--font-sans);
  white-space: nowrap; color: var(--muted-foreground); transition: background-color 100ms var(--ease-standard), color 100ms var(--ease-standard); }
.g-seg button:hover { color: var(--foreground); }
.g-seg button[aria-pressed="true"] { background: var(--accent); color: var(--foreground); }
:root.dark .goop:not(.light) .g-seg button[aria-pressed="true"], .goop.dark .g-seg button[aria-pressed="true"] { background: rgb(255 255 255 / .1); }
@media (prefers-color-scheme: dark) { :root:not(.light) .goop:not(.light) .g-seg button[aria-pressed="true"] { background: rgb(255 255 255 / .1); } }
.g-seg.sm, .g-seg.sm button { height: 24px; font-size: 12px; }
.g-tabs { display: flex; gap: 2px; border-bottom: 1px solid var(--border); }
.g-tabs button { border: 0; background: none; padding: 8px 10px; font: 500 13px/16px var(--font-sans); color: var(--muted-foreground);
  box-shadow: inset 0 -2px 0 transparent; }
.g-tabs button[aria-selected="true"] { color: var(--foreground); box-shadow: inset 0 -2px 0 var(--foreground); }

/* ---- badge, avatar ------------------------------------------------------------------------------------------------ */
.g-badge { display: inline-flex; align-items: center; gap: 4px; height: 20px; padding: 0 8px; border-radius: var(--radius-pill);
  box-shadow: inset 0 0 0 1px var(--hairline); font: 500 12px/16px var(--font-sans); color: var(--secondary-foreground); white-space: nowrap; }
.g-badge .g-icon { width: 12px; height: 12px; }
.g-badge.success { background: var(--green-soft); color: var(--green-ink); box-shadow: none; }
.g-badge.warning { background: var(--yellow-soft); color: var(--yellow-ink); box-shadow: none; }
.g-badge.danger { background: var(--red-soft); color: var(--red); box-shadow: none; }
.g-badge.info { background: var(--blue-soft); color: var(--blue-ink); box-shadow: none; }
.g-trend:empty, .g-badge:empty { display: none; } /* a chip with nothing to say draws no box */
.g-dot { width: 8px; height: 8px; border-radius: 50%; flex: none; display: inline-block; }
.g-avatar { width: 24px; height: 24px; border-radius: 50%; display: inline-grid; place-content: center; flex: none;
  font: 500 10px/1 var(--font-sans); color: var(--background); background: var(--blue-ink); }
.g-avatars { display: inline-flex; } .g-avatars .g-avatar { box-shadow: 0 0 0 2px var(--background); } .g-avatars .g-avatar + .g-avatar { margin-left: -6px; }

/* ---- list rows inside a card -------------------------------------------------------------------------------------- */
.g-list { list-style: none; margin: 0; padding: 0; }
.g-row { display: flex; align-items: center; gap: 12px; padding: 16px; position: relative; }
.g-row + .g-row::before { content: ""; position: absolute; top: 0; left: 16px; right: 16px; border-top: .5px solid var(--hairline); }
.g-row-main { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px; }
.g-row-title { font: 500 13px/16px var(--font-sans); color: var(--secondary-foreground); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.g-row-desc { font: 450 12px/16px var(--font-sans); color: var(--muted-foreground); }
.g-row-end { font: 450 13px/16px var(--font-sans); color: var(--secondary-foreground); font-variant-numeric: tabular-nums; white-space: nowrap; }
.g-row.clickable { cursor: pointer; } .g-row.clickable:hover { background: var(--tint); }

/* ---- table -------------------------------------------------------------------------------------------------------- */
.g-table-wrap { overflow-x: auto; position: relative; } /* only the table scrolls on a phone; hidden labels stay inside */
.g-table { width: 100%; border-collapse: collapse; font: 450 13px/16px var(--font-sans); }
.g-table th { height: 32px; padding: 0 12px; text-align: left; font: 500 12px/16px var(--font-sans); color: var(--muted-foreground); border-bottom: .5px solid var(--hairline); white-space: nowrap; }
.g-table td { height: 44px; padding: 0 12px; border-bottom: .5px solid var(--hairline); color: var(--secondary-foreground); }
.g-table tr:last-child td { border-bottom: 0; }
.g-table .num { text-align: right; font-variant-numeric: tabular-nums; }
.g-table tbody tr:hover td { background: var(--tint); }

/* ---- progress, meter ---------------------------------------------------------------------------------------------- */
.g-progress { height: 4px; border-radius: var(--radius-pill); background: var(--accent); overflow: hidden; }
.g-progress > span { display: block; height: 100%; background: var(--primary); border-radius: inherit; }

/* ---- empty state, toast, dialog ---------------------------------------------------------------------------------- */
.g-empty { padding: 32px 16px; text-align: center; color: var(--muted-foreground); font: 450 13px/20px var(--font-sans); }
.g-empty strong { display: block; color: var(--foreground); font-weight: 500; margin-bottom: 2px; }
.g-toast { position: fixed; right: 16px; bottom: 16px; background: var(--popover); border-radius: var(--radius-card); padding: 12px 14px; display: flex; gap: 10px; align-items: center;
  box-shadow: 0 0 0 .5px var(--hairline), var(--shadow-lg); font: 500 13px/16px var(--font-sans); animation: g-in 150ms var(--ease-enter); z-index: 600; }
.g-scrim { position: fixed; inset: 0; background: var(--scrim); display: grid; place-items: center; z-index: 300; animation: g-fade 150ms var(--ease-enter); }
.g-dialog { width: min(440px, calc(100vw - 32px)); background: var(--popover); border-radius: var(--radius-panel); box-shadow: 0 0 0 .5px var(--hairline), var(--shadow-lg);
  display: flex; flex-direction: column; gap: 16px; padding: 20px; animation: g-in 150ms var(--ease-enter); }
.g-dialog-title { font: 500 15px/20px var(--font-sans); }
.g-dialog-actions { display: flex; justify-content: flex-end; gap: 8px; }
@keyframes g-in { from { opacity: 0; transform: translateY(4px) scale(.98); } }
@keyframes g-fade { from { opacity: 0; } }

/* ---- charts (hand-drawn SVG) ------------------------------------------------------------------------------------ */
.g-chart { width: 100%; display: block; overflow: visible; }
.g-chart .grid { stroke: var(--border); stroke-width: 1; }
.g-chart .tick { fill: var(--muted-foreground); font: 400 11px/12px var(--font-sans); }
.g-chart .s1 { stroke: var(--chart-1); } .g-chart .s2 { stroke: var(--chart-2); } .g-chart .s3 { stroke: var(--chart-3); }
.g-chart .line { fill: none; stroke-width: 1.5; stroke-linejoin: round; stroke-linecap: round; }
.g-chart .dashed { stroke-dasharray: 4 3; }
.g-legend { display: flex; gap: 16px; font: 450 12px/16px var(--font-sans); color: var(--secondary-foreground); }
.g-legend span { display: inline-flex; align-items: center; gap: 6px; }

@media (prefers-reduced-motion: reduce) { .goop *, .goop *::before, .goop *::after { transition-duration: .01ms !important; animation-duration: .01ms !important; } }
```
