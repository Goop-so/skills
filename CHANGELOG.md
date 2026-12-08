# Changelog

## 0.3.0

- **Goop asks before restyling an app that already has its own style.** New apps, pages and screens still get the Goop
  look; in a project with its own stylesheet, theme or component library, your agent asks you once first, and on a no it
  keeps your project's own style for the rest of the conversation.
- **It sits beside other skills and Claude's own artifact types.** The skill no longer asks to be loaded before
  everything else, and a built-in artifact type you picked keeps its own look. When you want the Goop look in a Claude
  artifact, your agent builds a plain HTML artifact.
- **One description for both copies of the skill**, the plugin's and the one `npx skills add` installs, so they say the
  same thing.
- **No Google Fonts in your pages.** The starter page loads no font and falls back to the system font; in a project your
  agent self-hosts Inter or uses the system font. Only a Claude artifact, which allows no other font host, loads Inter
  from Google Fonts.
- **The MIT notice travels with the stylesheets.** `goop.css`, `goop-tailwind.css` and the starter page start with a
  one-line licence comment; keep it in your app.
- **Free accounts are not sent to the page planner.** The skill leaves it to the Goop server's own instructions which tool
  to call for a page on your plan.
- **The unfinished themes note is gone** from the shipped skill.
- **Plain words about installs.** The README now says what really happens: the Goop server asks your agent to show you
  the files each install writes and to wait for your yes before a Pro install, an overwrite or parts you did not ask
  for. It also shows how to add the server alone, and how to update.
- **The Goop server, updated the same day** (it is hosted, so it needs no update on your side; reconnect if your app
  keeps an old tool list): slash commands `start`, `plan-page` and `add-parts`; in an app that supports forms, a
  confirm (Install now / Not now) before your account's first Pro install, which ends the 14-day refund; a separate
  `goop_update_apply` tool, marked as one that overwrites files, for applying an update after you said yes; and the
  server now names itself with its version, site and icon.

## 0.2.0

One plugin, Goop: the Goop server and the Goop design skill together, for Claude Code, Codex, Grok Build (formerly
Cursor) and Gemini CLI.
