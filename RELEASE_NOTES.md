**Goop 0.3.1: the words match what the Goop server does, and the slash commands are documented.**

How to update:
- **Claude Code:** `claude plugin marketplace update goop`, then `claude plugin update goop@goop`, then `/reload-plugins`
  (or in a session: `/plugin marketplace update goop`, then Installed → Update now). To update on its own, switch on
  auto-update for this marketplace under `/plugin` → Marketplaces.
- **Codex:** `codex plugin marketplace upgrade goop`.
- **Grok Build (formerly Cursor)**, as a local plugin: pull the repository again.
- **Gemini CLI:** `gemini extensions update goop`.
- **A skill copied by hand or with `npx skills add`:** add it again.

What changed:
- Your agent waits for your yes before your account's first Goop Pro install, which ends the 14-day refund, not before
  every Pro install. The confirm form (Install now / Not now) appears in apps that support MCP forms on the newest
  protocol version; elsewhere your agent asks you in the chat.
- The READMEs list the slash commands, `start`, `plan-page`, `add-parts`, `status` and `update`, and how to find them in
  Claude Code (`/goop:start (MCP)` in the `/` menu, or type `/goop` and pick).
- The try-it prompt is goop.so's: "Add Trail's button and dialog to this app."
- DESIGN.md carries its MIT licence line.

The Goop server changed the same day. It is hosted, so nothing to update on your side (reconnect if your app keeps an
old tool list):
- `goop_status` and a `status` command: whether Goop is connected, your plan, today's installs left and what is next.
- An `update` command; `add-parts` takes the parts in plain words.
- `goop_part` with no part named lists the parts, free or Pro.
- On a free plan, an install of free and Pro parts installs the free ones and names the Pro ones left out.
- `goop_install` takes a part's bare name when only one part fits it.
- The once-per-app setup is said once, so repeat installs answer much shorter.
- Applying an update waits for your yes before your account's first Goop Pro install, as an install does.
- Files mode (apps with no terminal, such as ChatGPT) leaves out the files your agent says your app already holds,
  sends the optional stylesheets only on request, can check for updates by each file's fingerprint alone, and waits
  for your yes before the first Goop Pro install.

Every change: [CHANGELOG.md](https://github.com/Goop-so/skills/blob/main/CHANGELOG.md).
