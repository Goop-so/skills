---
name: redesign
description: "Improves a website, page or section the user already has, with Goop's real designs as the reference, or puts it into the design of a real website. Use it for 'redesign my landing page', 'my homepage looks boring, make it nicer', 'make my page look like Sentry', 'can Goop make my current page look better?', or when the user hands over a page's code to make it look professional. Keeps their words, links and what works, finds the design before changing anything, and shows before and after. Read the Goop skill `start` first. Not for a new page (`website`), a bug, or a small change in the page's own style."
license: MIT
---

# Redesign something the user has

Read the Goop skill `start` first, unless you have in this conversation. No `goop_` tools there: say this and stop.

> Goop is not connected yet. Sign in to the Goop connector with your email (how, for each app: goop.so/docs/connect), then ask me again.

## 1. The target, and what must survive

Read the page's code and take its picture at 1440 and 390 wide. Write down in a few lines:

- what it is for, and the one thing it asks people to do;
- what survives: every word, price, link, form and address, and whatever works;
- what is wrong, each with its place: "three buttons of one size in the first screen", not "looks dated".

Did they ask to keep their own style? Then their colours, letters and logo survive too, and Goop's designs only show how to arrange
things. Otherwise the ask-first rule in `start` holds for a project with a style of its own.

## 2. The reference, before any change

- **A design named:** that one.
- **None named:** `goop_show`, with what the page is and the mood they want. Show the pictures and wait.
- **One weak part** (the prices, the top): `goop_show` for that kind of section, and wait.

Take one design, whole. Change nothing in the page before this is done.

## 3. One job at a time

Tidying a page and putting it into a design are two jobs. Done as one they gave thin pages; one after the other, whole ones.

- **Both asked:** tidy first, in the page's own style: what stands there twice, buttons that compete, what breaks on a phone, words
  that say nothing. Show it, say this, and wait:

> The page is tidied. Say "go on" and I put it in the new design next.

- **One asked:** do that one. Faults beyond it go into the report.

## 4. Put it into the design

- **A page that can be one HTML file:** `goop_page` in that design, with the page's own words, prices and name. Save it beside the old one, the way the skill `website` says.
- **A page in a React and Tailwind project:** the design's parts, one by one: `goop_part`, then `goop_files`. Show the list of files
  first; wait for a yes before one of theirs is overwritten. Move their words, links and logic in.
- **Their own style stays:** the picked section's arrangement, in their own code, colours and letters.

Every change answers a fault from step 1 or comes with the design. The rest stays as it was.

## 5. Check, three rounds at most

Compare the words with the old page line by line: nothing lost, nothing added as a fact. Press every button, link and field. Look again,
beside Goop's picture of the design and your picture from step 1. Mend.

## 6. Before and after, then a short report

Show both pictures side by side, the first screens at the same width. No way to take pictures: say so, and name both files. Then six
lines at most:

- what stayed;
- the changes that matter, each with its source: "Prices in three columns: Clerk's pricing section", "One button at the top: there were
  three";
- what you made up, could not check or left;
- where the old version is.

A call refused or failed: the sentences in `start`. The page stays as it was, and no imitation of the design.
