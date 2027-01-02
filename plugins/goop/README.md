# Goop

Goop is a library of real websites and web apps, rebuilt as working React and Tailwind code, for your AI to build from.
This plugin connects Claude to it. Claude shows you real designs as pictures, you pick one, and it builds yours from that
design's code.

It holds two things, which work together:

- **The Goop server** (`https://mcp.goop.so`), where the designs and their code are. You need a free Goop account.
- **The Goop skills**, which have Claude use that server step by step, and look at the result before you see it.

Without the server the skills do nothing of their own: Claude says that Goop is not connected, and where to sign in.

## Sign in

Open the list of connected servers, pick **goop** and sign in there: a Goop page opens, you enter your email and the code
it sends. There is no password. The steps for each app: [goop.so/docs/connect](https://goop.so/docs/connect?ref=plugin-claude).

## Ask for it

| You want | For example | Skill |
|---|---|---|
| A website, a page or one part of it | "Make me a website for my app that previews every deploy, in Clerk's design." "Show me hero sections for my uptime app." | `website` |
| Your own page, better | "My homepage looks boring. Show me designs for it and keep my words." | `redesign` |
| A screen of your app | "A screen where my team sees today's failed builds and who is on them." | `app-screen` |
| A drawing, a small animation or copy | "A small animation in Ramp's style for my release notes app." | `artwork` |
| To know what Goop can do | "What can Goop do?" | `start` |

You need not name a skill: ask in your own words. In a project that already has its own style, Claude asks once before it
restyles anything.

## What needs which plan

- **Free:** look at every design, build from single sections and components within a daily count, and one finished page, once.
- **Starter:** a larger daily count, and finished pages out of it.
- **Goop Pro:** no daily count, whole websites, effects, plans for app screens, and new drawings, animations and copy.

Goop's tools say so before the work starts. Plans: [goop.so/pricing](https://goop.so/pricing?ref=plugin-claude).

Goop is independent and not affiliated with the companies whose designs it rebuilds.

## Ready-made requests

The Goop server also offers requests of its own, in the menu that opens when you type a slash:

- **start**: shows real websites to pick from, and asks whether to make a new React + Tailwind app or work in yours.
- **pick-section**: shows one kind of section (a hero, pricing, a footer) from real websites, and waits for your pick.
- **plan-page**: plans the app screen you name (a dashboard, a list, a profile page).
- **add-parts**: adds the parts you name in plain words, such as "button and dialog", showing you the files first.
- **status**: checks the connection: your account, your plan, what is left today and what comes next.
- **update**: updates the Goop parts in your app, or the ones you name, overwriting only after your yes.

## What it sends and fetches

- The server: once you sign in, Claude's Goop requests go to `mcp.goop.so`. Goop keeps your account and its plan and
  counts what you build from each day; it never sees your app's files. Parts come from `registry.goop.so`. Goop has
  Claude show you the files each part writes, and wait for your yes before your account's first Goop Pro part (it ends
  the 14-day refund), before overwriting a file and before adding parts you did not ask for. Privacy:
  [goop.so/privacy](https://goop.so/privacy).
- The skills: instructions only, as text. They hold no code and fetch nothing.

## If something is off

- Claude says that Goop is not connected, or asks you to sign in again: open the list of connected servers, pick **goop**
  and sign in.
- Two sets of Goop tools: Goop is connected twice (say this plugin and a Goop connector); turn one off.
- Claude built something without Goop: say "use Goop" in the chat, and name the website whose design you want.

Problems and questions: [goop.so/support](https://goop.so/support). The plugin's source, with how to add and update it
in Claude Code: [github.com/goop-so/skills](https://github.com/goop-so/skills).

The skills are MIT-licensed. Goop's parts are under Goop's own terms: [goop.so/terms](https://goop.so/terms).
