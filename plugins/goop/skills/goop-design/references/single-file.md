# A single-file page

1. Start from the page in the code block of `assets/starter-html.md` (a worked page: frame, stats, a chart, rows, the
   light/dark switch, the phone tab bar). Put the code block of `assets/goop-css.md` into its `<style>` where the comment
   says, whole and unchanged: move it with a command where you can; where you cannot, write it out exactly as it is. Put everything inside
   `<body class="goop">`, then build the user's page from the classes.
2. Keep the structure: `.g-app` → `.g-sidebar` (only for 2+ sections) → `.g-panel` → `.g-topbar` → `.g-page` →
   `.g-page-header` → grids of `.g-card`, then a `.g-tabbar` for five places or fewer. A single tool or form: one
   `.g-panel` in a `.g-app.solo`, 720 px at most.
3. Fonts: the starter loads no font, so the system stack in `goop.css` applies. In a page that is saved and served,
   self-host Inter or leave it to the system stack. Only in a Claude artifact, which allows no other font host, is the
   Inter link from Google Fonts added (a court has held that loading Google Fonts without the visitor's consent
   breaches the GDPR).
4. One HTML file: all CSS in a `<style>` tag; outside stylesheets may not load. Scripts only from cdn.jsdelivr.net,
   unpkg.com or cdnjs.cloudflare.com with an exact version. React: `react@19.1.0` and `react-dom@19.1.0` from
   `https://cdn.jsdelivr.net/npm/...+esm` through an import map, with the same class names (`className="g-card"`).
