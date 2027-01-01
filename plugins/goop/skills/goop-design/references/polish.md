# Polish an existing app

Restyle an app that has its own style only when the user asked for it or said yes once (the ask-first rule in SKILL.md).
Then keep its features, data, routes and copy; change only the look, and make the whole app use it, not one screen.
1. Read the app first: its main stylesheet, its layout shell (sidebar, top bar, page) and its shared components.
2. Set up the look once: in a React + Tailwind project, steps 1, 2 and 4 of SKILL.md and the light/dark switch; in a
   plain HTML page, the code block of `assets/goop-css.md` in its `<style>` and `class="goop"` on `<body>`.
3. Restyle the shared components first, so every screen follows: a button becomes `g-btn`, a card `g-card`, a list row
   `g-row`, a table `g-table` in a `g-table-wrap`, a field `g-input` with a `g-label`, a status `g-badge`, a nav link
   `g-nav-item`.
4. Then screen by screen: replace the default palette (`bg-gray-100`, `text-gray-500`, `bg-blue-500`), raw hex values,
   bold or all-caps labels, thick borders and big shadows with the `g-` classes and the mapped names, and move the
   layout to frame → sidebar → panel → top bar → page → cards.
5. A narrower request ("make the sidebar nicer"): restyle that part the same way and leave the rest.
6. Finish with light and dark and the phone width.
