# Goop

Goop gives your AI coding agent a design system to build with, so every screen it makes looks finished and matches the
last one. This plugin adds two things to Claude Code:

- **The Goop server** (`https://mcp.goop.so/mcp`): your agent reads the Goop look and Goop's themes, reads any part's
  page, installs parts into a React + Tailwind app, updates them, and plans a page or a whole app. You sign in with your
  email the first time a Goop tool is used.
- **The Goop design skill**: the Goop look as rules and plain CSS, which your agent uses for new apps and screens, before
  you sign in too. In an app that already has its own style, it asks before restyling it.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install goop --marketplace goop-so/skills
```

Or add the marketplace first: `claude plugin marketplace add goop-so/skills`, then `claude plugin install goop@goop`.
Then run `/mcp`, pick **goop** and choose Authenticate: a Goop page opens, you enter your email and the code it sends.

Only the server, not the skill: `claude mcp add --transport http goop https://mcp.goop.so/mcp`, and turn this plugin off
with `claude plugin disable goop@goop`.

## How to update

`claude plugin marketplace update goop`, then `claude plugin update goop@goop`, then `/reload-plugins` (or in a session:
`/plugin marketplace update goop`, then Installed → Update now). To update on its own, switch on auto-update for this
marketplace under `/plugin` → Marketplaces. Codex: `codex plugin marketplace upgrade goop`. Grok Build (formerly
Cursor), as a local plugin: pull the repository again. Gemini CLI: `gemini extensions update goop`. A skill copied by
hand or with `npx skills add`: add it again.

## Try it

1. "Show me the Goop themes."
2. "Add Trail's button and dialog to this app." (Name the theme you want; any of Goop's themes works the same way.)
3. "Plan an invoices list page with a table and filters, then build it."

On a free Goop account the look, the themes and the free parts work; page plans and most parts need a paid Goop plan,
and those tools say so when asked. Plans: [goop.so/pricing](https://goop.so/pricing?ref=plugin-claude).

## Slash commands

The Goop server offers five commands, in the `/` menu as `/goop:start (MCP)` and so on:

- `start`: shows Goop's themes, asks which one to use, and whether to make a new React + Tailwind app or work in yours.
- `plan-page`: plans the screen you name (a dashboard, a list, settings …); on a free plan, the look and the free parts
  to build it from.
- `add-parts`: adds the parts you name in plain words, such as "button and dialog", showing you the files first.
- `status`: checks the connection: your account, your plan, today's installs left and what comes next.
- `update`: updates the Goop parts in your app, or the ones you name, overwriting only after your yes.

Typed, they read `/mcp__goop__start`. As this plugin brings the server, its name in the command may carry the plugin's
name too: type `/goop` or `/mcp__` and pick from the menu.

## What it runs, sends and fetches

- The server: once you sign in, your agent's Goop requests go to `mcp.goop.so`. Goop keeps your account and its plan and
  counts the day's installs; it never sees your app's files. Install commands fetch the parts from `registry.goop.so`.
  The Goop server asks your agent to show you the files each install writes and to wait for your yes before your
  account's first Goop Pro install (it ends the 14-day refund), an overwrite or parts you did not ask for; your tool's
  own permission settings may ask as well. Privacy: [goop.so/privacy](https://goop.so/privacy).
- The skill: instructions and stylesheets only. In a project it has Claude self-host Inter or use the system font,
  because a court has held that loading Google Fonts without the visitor's consent breaches the GDPR; only artifacts,
  which allow no other font host, load Inter from Google Fonts. Pages may also load one pinned charting library from
  jsDelivr when they are viewed.

## Troubleshooting

- Goop's tools ask you to sign in again: run `/mcp`, pick **goop**, Authenticate.
- Two sets of Goop tools: Goop is connected twice (say this plugin and a Goop connector in claude.ai); turn one off.
- A page came back in a different style: say "use the Goop look" in the chat. Goop asks before restyling an app that
  already has its own style; new apps and screens get the look.

Problems and questions: https://github.com/goop-so/skills/issues or https://goop.so/support

The skill is MIT-licensed; credits in NOTICE. Goop's parts are under Goop's own terms: [goop.so/terms](https://goop.so/terms).
