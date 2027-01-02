# Changelog

## 0.5.1, the Claude plugin

- **Nothing the Goop server sends is ever run.** Code arrives as source text: Claude shows you the list of files and writes them itself,
  inside your project. A finished page is saved with one fixed download line that stands in the plugin; the server gives only the address.

## 0.5.0, the Claude plugin

The Claude plugin now works through Goop's server alone. The other packages stay at 0.3.5.

- **Five skills take the place of the design skill:** `start`, read first, says what Goop can do, what each plan allows and what
  to say when a call does not work; `website`, `redesign`, `app-screen` and `artwork` each lead Claude through one kind of work with
  Goop's tools: the design first, then the building, then a look at the result on a wide screen and a phone.
- **Not connected, Claude says so and where to sign in, and stops.** It makes no page of its own in place of a Goop design.
- **A redesign** keeps your words and links, goes one job at a time, and ends with before and after and where each change comes from.
- **The free look is gone from the Claude plugin,** its stylesheets, starter page and icons too. The design skill keeps it, and is still
  there on its own.
- **You need a free Goop account** to use the plugin.

## 0.3.5

- **The Claude plugin's starter page holds no script,** because Claude's directory takes no code from a plugin. Its rows
  and chart are written out and the page looks the same; what the buttons do stands in words beside it.

## 0.3.4

- **The Claude plugin's own files hold no commands,** because Claude's directory takes none from a plugin: its README says
  what it adds, sends and fetches, and how to sign in; how to add and update it in Claude Code stays in this repository's
  README. Nothing changes in what the plugin does.
- **The starter page draws its chart with plain strings** instead of template strings; the page looks the same.

## 0.3.3

- **The README and DESIGN.md say what Goop is today:** a library of websites and apps as code, with single components
  and website sections free and whole designs and website pages on Goop Pro.
- **The Claude plugin carries the look's stylesheets and its starter page inside Markdown files,** each with one code block
  that holds the file whole, because Claude's directory takes no other kind of file from a community plugin. What Claude
  writes into your project is the same as before. The skill for other agents (`skills/goop-design/`) keeps the plain files.
- **The Claude plugin's README says what Goop is today,** with today's commands.

## 0.3.1

- **The words match what the Goop server does.** Your agent waits for your yes before your account's first Goop Pro
  install, which ends the 14-day refund, not before every Pro install. The confirm form (Install now / Not now) appears
  in apps that support MCP forms on the newest protocol version; elsewhere your agent asks you in the chat.
- **The slash commands are in the READMEs:** `start`, `plan-page`, `add-parts`, `status` and `update`, what each does,
  and how to find them in Claude Code.
- **DESIGN.md carries its MIT licence line**, as the stylesheets and the starter page do.
- **The Goop server, updated the same day** (it is hosted, so it needs no update on your side; reconnect if your app
  keeps an old tool list):
  - `goop_status` and the `status` command: whether Goop is connected, your account and plan (and when a lapsed plan
    ended), today's installs left and what comes next.
  - A new `update` command, and `add-parts` takes the parts in plain words, such as "a button and a date picker".
  - `goop_part` with no part named lists the parts, each with one line and whether it is free or Pro.
  - On a free plan, an install that names free and Pro parts installs the free ones and names the Pro ones it left out,
    instead of refusing the whole install.
  - `goop_install` takes a part's bare name when only one part fits it.
  - The once-per-app setup is said once, so a repeat install's answer is much shorter.
  - Applying an update waits for your yes before your account's first Goop Pro install, as an install does.
  - Files mode, for apps with no terminal such as ChatGPT: your agent can name the files your app already holds, and
    they are left out of the answer; the optional stylesheets come only when asked for; an update check can return each
    file's fingerprint alone; and the first Goop Pro install there waits for your yes too.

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
  the files each install writes and to wait for your yes before your account's first Goop Pro install, an overwrite or
  parts you did not ask for. It also shows how to add the server alone, and how to update.
- **The Goop server, updated the same day** (it is hosted, so it needs no update on your side; reconnect if your app
  keeps an old tool list): slash commands `start`, `plan-page` and `add-parts`; in apps that support MCP forms on the
  newest protocol version, a confirm (Install now / Not now) before your account's first Pro install, which ends the
  14-day refund (elsewhere your agent asks you in the chat); a separate `goop_update_apply` tool, marked as one that
  overwrites files, for applying an update after you said yes; and the server now names itself with its version, site
  and icon.

## 0.2.0

One plugin, Goop: the Goop server and the Goop design skill together, for Claude Code, Codex, Grok Build (formerly
Cursor) and Gemini CLI.
