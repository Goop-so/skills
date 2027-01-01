# Goop

Goop is a library of real websites and web apps, rebuilt as working React and Tailwind code, for your AI to build from.
This plugin adds two things to Claude:

- **The Goop server** (`https://mcp.goop.so`): Claude shows you real designs as pictures, you pick one, and it builds
  your page from that design's code. It also adds single sections and components to a React + Tailwind app and updates
  them. You sign in with your email the first time a Goop tool is used.
- **The Goop design skill**: Goop's own free look for app screens, as rules and plain CSS. Claude uses it for new apps and
  screens, before you sign in too. In an app that already has its own style, it asks before restyling it.

## Sign in

Ask for something from Goop, or open the list of connected servers, pick **goop** and sign in there: a Goop page opens,
you enter your email and the code it sends.

## Try it

1. "Show me hero sections for my uptime app."
2. "Add Goop's button and dialog to this app."
3. "Build a dashboard for my uptime monitor in the Goop look."

Looking is free and never counts. A free Goop account builds from single sections and components, within a daily limit.
Whole pages, whole websites and whole app designs need Goop Pro, and those tools say so when asked. Plans:
[goop.so/pricing](https://goop.so/pricing?ref=plugin-claude).

Goop is independent and not affiliated with the companies whose designs it rebuilds.

## Ready-made requests

The Goop server offers six, in the menu that opens when you type a slash:

- **start**: shows real websites to pick from, and asks whether to make a new React + Tailwind app or work in yours.
- **pick-section**: shows one kind of section (a hero, pricing, a footer) from real websites, and waits for your pick.
- **plan-page**: plans the app screen you name (a dashboard, a list, a profile page) in the Goop look.
- **add-parts**: adds the parts you name in plain words, such as "button and dialog", showing you the files first.
- **status**: checks the connection: your account, your plan, what is left today and what comes next.
- **update**: updates the Goop parts in your app, or the ones you name, overwriting only after your yes.

## What it sends and fetches

- The server: once you sign in, Claude's Goop requests go to `mcp.goop.so`. Goop keeps your account and its plan and
  counts what you build from each day; it never sees your app's files. Parts come from `registry.goop.so`. Goop has
  Claude show you the files each part writes, and wait for your yes before your account's first Goop Pro part (it ends
  the 14-day refund), before overwriting a file and before adding parts you did not ask for. Privacy:
  [goop.so/privacy](https://goop.so/privacy).
- The skill: instructions and stylesheets only. In a project it has Claude self-host Inter or use the system font,
  because a court has held that loading Google Fonts without the visitor's consent breaches the GDPR; only artifacts,
  which allow no other font host, load Inter from Google Fonts. Pages may also load one pinned charting library from
  jsDelivr when they are viewed.

## If something is off

- Goop's tools ask you to sign in again: open the list of connected servers, pick **goop** and sign in.
- Two sets of Goop tools: Goop is connected twice (say this plugin and a Goop connector); turn one off.
- A page came back in a different style: say "use the Goop look" in the chat. Goop asks before restyling an app that
  already has its own style; new apps and screens get the look.

Problems and questions: [goop.so/support](https://goop.so/support). The plugin's source, with how to add and update it
in Claude Code: [github.com/goop-so/skills](https://github.com/goop-so/skills).

The skill is MIT-licensed; credits in NOTICE. Goop's parts are under Goop's own terms: [goop.so/terms](https://goop.so/terms).
