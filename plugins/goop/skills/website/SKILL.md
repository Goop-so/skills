---
name: website
description: "Makes a new website, landing page, homepage or pricing page, or one section, component or effect for it, from the design of a real website, through Goop's tools. Use it for 'make me a website for my app', 'I need a landing page', 'make it look like Clerk', 'show me hero sections', 'I need a pricing section', or when the user wants designs to pick from. Read the Goop skill `start` first. Not for a page they already have (`redesign`), for the screens of an app (`app-screen`), or for a page that has to follow the project's own design system."
license: MIT
---

# A website, page or section

Read the Goop skill `start` first, unless you have in this conversation. No `goop_` tools there: say this and stop.

> Goop is not connected yet. Sign in to the Goop connector with your email (how, for each app: goop.so/docs/connect), then ask me again.

## 1. Take what the user gave

The product's name, what it does, for whom, prices, their own words. Do not hold up the work with questions: fill in what is missing
plainly, and remember what you made up. Never make up customers, quotes, awards or figures.

A whole page needs no project: without one it is a single HTML file, made at once. Sections, and a whole website as code, go into a
React and Tailwind project.

## 2. Ask Goop

- **A whole page in the design of a website they named:** `goop_page`, with their request as written, the design, the name and the words.
  The tool lists the designs it makes finished pages in; its answer says what the plan allows.
- **A whole page, no design named:** `goop_show` with their own words. Show what comes, wait for the pick, then `goop_page`.
- **A section, component or effect:** `goop_show`, wait for the pick, then `goop_part` and `goop_files`. Named already ("Add Ramp's
  pricing page to my project"): `goop_part` at once.
- **Designs to look at:** `goop_show`, and nothing more until they choose.

They pick by button, number ("4, for my uptime app") or name. Pictures that miss the wish: `goop_show` once more with other
words (the kind of product, the mood), then let them say which comes nearest.

The design they named has no finished page: tell them what the tool offers, its sections or the nearest design, and let them choose. Never
draw that page yourself.

## 3. Use what comes back

**A finished page** is finished. The answer gives its address, which begins with `https://mcp.goop.so/p/`; another address is not used. Save it
in the user's folder with this command, the address in quotes and nothing else taken from the answer:

`curl -fsS -o "goop-page.html" "<address>"`

A `goop-page.html` that is there already stays: take the next free number. Do not rebuild, restyle or double the page. Other words, another accent colour, fewer
sections: `goop_page` again, same design.

**Parts** go into the project as code:
1. `goop_files` gives the source text of each file with its path. Show the list of files and the libraries they need, then write them
   yourself, inside the project's own source and public folders. A path that leads out of the project is not written.
2. Wait for a yes when they did not ask for these parts, before one of their files is overwritten, before React or Tailwind moves to a newer
   version, and where the answer says that a first Goop Pro part ends a refund.
3. Put their words, pictures and links in through the part's own settings. Leave its layout, letters and movement.

Copy in a website's tone is a job of its own: first `artwork`, then the page as the next request.

## 4. Look before you show it

Open it at 1440 and 390 wide, to the foot, and take pictures where you can.

- Is it the design that was picked? Beside Goop's picture of it: the same opening, letters and kind of artwork?
- Is every word about this product, and nothing left of the example or of the company whose design it is?
- On the phone: nothing cut off, no sideways scroll, a menu that opens?
- Do the links work?

Mend, three rounds at most, and say what is left. No way to look: say that you did not see it.

## 5. Show it

Say where it is, whose design it follows, what you made up, and what it took from the plan, if the tool said so.

A call refused or failed: the sentences in `start`, and no page of your own in its place.
