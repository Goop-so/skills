**Goop 0.3.0: Goop asks before restyling an app that already has its own style.**

How to update:
- **Claude Code:** `claude plugin marketplace update goop`, then `claude plugin update goop@goop`, then `/reload-plugins`
  (or in a session: `/plugin marketplace update goop`, then Installed → Update now). To update on its own, switch on
  auto-update for this marketplace under `/plugin` → Marketplaces.
- **Codex:** `codex plugin marketplace upgrade goop`.
- **Grok Build (formerly Cursor)**, as a local plugin: pull the repository again.
- **Gemini CLI:** `gemini extensions update goop`.
- **A skill copied by hand or with `npx skills add`:** add it again.

What changed:
- New apps, pages and screens get the Goop look; in a project with its own style, your agent asks you once first.
- The skill sits beside other skills and Claude's own artifact types: no "load first", and a built-in artifact type you
  picked keeps its own look. Both copies of the skill share one description.
- The starter page loads no Google font; only a Claude artifact loads Inter from Google Fonts.
- `goop.css`, `goop-tailwind.css` and the starter page start with their MIT licence comment.
- The skill leaves page planning to the Goop server's own instructions, which follow your plan.
- The unfinished themes note is no longer shipped.
- The README says what installs really show you, how to add the server alone, and how to update.

The Goop server changed the same day. It is hosted, so nothing to update on your side (reconnect if your app keeps an
old tool list):
- Slash commands: `start`, `plan-page` and `add-parts`.
- In an app that supports forms, a confirm (Install now / Not now) before your account's first Pro install, which ends
  the 14-day refund.
- Applying an update after your yes is its own tool, `goop_update_apply`, marked as one that overwrites files.
- The server names itself with its version, site and icon.

Every change: [CHANGELOG.md](https://github.com/Goop-so/skills/blob/main/CHANGELOG.md).
