---
name: artwork
description: "Makes one new piece for the user's own product in the style of a real website: an illustration or drawing, a small moving UI animation, or copy (a headline, an opening, a rewrite of a page's words). Use it for 'make me a small animation in Clerk's style for my app that previews every deploy', 'draw a small robot with a checklist in Sentry's style', 'make our copy sound like Ramp', or for a picture or animation on a page Goop made. Read the Goop skill `start` first. Not for a whole page (`website`), for ready-made sections or effects to pick from (`website`), or for photographs, logos and icons."
license: MIT
---

# One drawing, animation or piece of copy

Read the Goop skill `start` first, unless you have in this conversation. No `goop_` tools there: say this and stop.

> Goop is not connected yet. Sign in to the Goop connector with your email (how, for each app: goop.so/docs/connect), then ask me again.

## 1. Settle the piece

- **Which kind:** an illustration, an animation, or words.
- **Whose style.** `goop_artwork` lists the websites it has for each kind. None named: the one the page already follows, else
  name those on the list and let the user choose. Theirs is not on it: say so, name what is, and wait.
- **What about:** the product and one moment in it. "It does everything" is no moment; "the last check turns green and the page goes live"
  is. None given: the moment in which the product has just done its work.

## 2. Ask Goop

`goop_artwork`, with the website, the kind, and the product and its moment in the user's words. It needs Goop Pro: where the
account has none, the answer says so. Use the sentence in `start`, and offer `goop_show` for ready-made parts to pick from.

The answer holds that website's rules for this kind. Read it to the end: a long one comes in parts, and each names the call for the
next. Goop draws nothing itself: you make the piece, by those rules alone.

## 3. Make it

**An illustration.** One thing, recognised at a glance without its title, in the materials, lines, colours and light the rules give. All their
musts are in it. A new subject in the same hand, never one of the website's own pictures.

**An animation.** One object and one change, in the steps and the time the rules give, then still. It starts when it is seen; the last picture
holds the answer. Its words are real and can be read. For somebody who asked for less motion it stands still at the end.

**Copy.** The words alone, no page around them. No figure, customer or quote the user did not give. In a rewrite every fact of the old words is
still there. Say that it sounds like that website, never that it sells better.

A drawing or animation is one file that opens by itself, or a component in their project if they ask for that. The website's name, logo and
sentences are never in it.

## 4. Look before you show it

- A drawing, large and small, its title covered: would a stranger name the thing, and the website whose hand it is?
- An animation at the start, the middle and the end, then once through: does anything jump, cover a word or leave its frame?
- Copy, read aloud: does each sentence do its work?
- At 390 wide, and on the ground it will stand on.

Go through the checks in the rules. Mend each "no", three rounds at most, and say what is left.

## 5. Show it

The piece, whose style it is in, the moment it shows, and what you made up.

**A page with this copy** is the next request, through `website`: asked at once, the words lose their tone.

A call refused or failed: the sentences in `start`, and no piece of your own in its place.
