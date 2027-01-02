---
name: app-screen
description: "Builds a screen of an app with Goop's design systems and parts: a dashboard, a list or table, settings, a tracker, an admin page, a form, a sign-up. Use it for 'make a dashboard for my error tracker', 'a screen where my team sees today's failed builds', 'I need a settings page', 'plan my app's screens', or for parts of an app such as a date picker or a dialog. Read the Goop skill `start` first. Not for websites and landing pages (`website`), and not for a small addition to an app that has its own design system."
license: MIT
---

# A screen of an app

Read the Goop skill `start` first, unless you have in this conversation. No `goop_` tools there: say this and stop.

> Goop is not connected yet. Sign in to the Goop connector with your email (how, for each app: goop.so/docs/connect), then ask me again.

## 1. What the screen is for

One sentence: who opens it, and which question it answers first ("Which builds failed today, and who is on them?"). That answer stands at the
top, the largest thing. Then what needs doing, then the rest.

Parts need a React and Tailwind project, so the user chooses first: their own app, or a new one. In an app with its own style the ask-first
rule in `start` comes before anything else. Keep the frame it has (sidebar, top bar).

## 2. Ask Goop

1. **The plan:** `goop_plan_page`, with the kind of screen, the framework, whether the app has a frame, and the facts about the
   product. Several screens: `goop_plan_app` first. The answer holds the layout, the reason for it and the parts.
2. **The account has no plans for screens:** the answer says so. Tell the user once, as `start` says, then build with what every account
   has: `goop_part` to find the parts (a table, a date picker), `goop_files` for their code, `goop_look` for the free look's
   rules and values.
3. **Only a few parts wanted:** `goop_part` and `goop_files`; no plan.
4. **Which design system:** the one the app uses, else the account's, else the user picks from `goop_systems`.

Asked for an app screen in a website's design: say that Goop's systems are made for apps and a website's is not, and let the user choose.

## 3. Build it

- `goop_files` gives the source text of each file with its path. Show the list of files and the libraries they need, then write them
  yourself, inside the project's own folders; a path that leads out of it is not written. Wait for a yes when they did not ask for these
  parts, before one of their files is overwritten, and before React or Tailwind moves to a newer version.
- Follow the plan's layout and the parts' own settings. Never draw by hand a part that exists, or change its look.
- Real rows: names, amounts and dates they know from their own work. Say what is an example.
- It works: filters filter, tabs switch, a form says what is wrong beside the field. Empty, loading and failed each have words and a
  next step.
- Figures right in a column, words left. A chart's title says what it shows ("Images cost half").

**On a phone a wide table scrolls inside its own box,** the first column held, the next one cut in half so that people see it goes on. With few
columns each row becomes two lines instead. It is never cut off without a sign, and the page never scrolls sideways.

## 4. Look before you show it

Run the app and open the screen at 1440 and 390 wide, in light and dark where it has both.

- Is the answer from step 1 the first thing you read?
- Do all columns, labels and figures fit, or scroll in their own box?
- Does every button do what it says, by pointer and by keyboard?

Mend, three rounds at most. No way to look: say that you did not see it.

## 5. Show it

A few lines: where the screen is, which system and parts it uses, what is example data, and what is not connected to real data yet.

A call refused or failed: the sentences in `start`.
