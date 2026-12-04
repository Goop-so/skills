# Goop

Goop gives your AI coding agent a design system to build with, so every screen it makes looks finished and matches the
last one. This plugin adds two things to Claude Code:

- **The Goop server** (`https://mcp.goop.so/mcp`): your agent reads the Goop look and Goop's themes, reads any part's
  page, installs parts into a React + Tailwind app, updates them, and plans a page or a whole app. You sign in with your
  email the first time a Goop tool is used.
- **The Goop design skill**: the Goop look as rules and plain CSS, which your agent uses for any page, before you sign in
  too.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install goop --marketplace goop-so/skills
```

Or add the marketplace first: `claude plugin marketplace add goop-so/skills`, then `claude plugin install goop@goop`.
Then run `/mcp`, pick **goop** and choose Authenticate: a Goop page opens, you enter your email and the code it sends.

## Try it

1. "Show me the Goop themes."
2. "Add Goop's button and dialog to this app."
3. "Plan an invoices list page with a table and filters, then build it."

On a free Goop account the look, the themes and the free parts work; page plans and most parts need a paid Goop plan,
and those tools say so when asked. Plans: [goop.so/pricing](https://goop.so/pricing?ref=plugin-claude).

## What it runs, sends and fetches

- The server: once you sign in, your agent's Goop requests go to `mcp.goop.so`. Goop keeps your account and its plan and
  counts the day's installs; it never sees your app's files. Install commands fetch the parts from `registry.goop.so`,
  each command shown to you before it runs. Privacy: [goop.so/privacy](https://goop.so/privacy).
- The skill: instructions and stylesheets only. In a project it has Claude self-host Inter or use the system font,
  because a court has held that loading Google Fonts without the visitor's consent breaches the GDPR; only artifacts,
  which allow no other font host, load Inter from Google Fonts. Pages may also load one pinned charting library from
  jsDelivr when they are viewed.

## Troubleshooting

- Goop's tools ask you to sign in again: run `/mcp`, pick **goop**, Authenticate.
- Two sets of Goop tools: Goop is connected twice (say this plugin and a Goop connector in claude.ai); turn one off.
- A page came back in a different style: say "use the Goop look" in the chat.

Problems and questions: https://github.com/goop-so/skills/issues or https://goop.so/support

The skill is MIT-licensed; credits in NOTICE. Goop's parts are under Goop's own terms: [goop.so/terms](https://goop.so/terms).
