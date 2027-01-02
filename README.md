<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/banner-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/readme/banner-light.png">
  <img alt="A page in the Goop look: a calm overview page with a sidebar, four stat cards, a balance chart and a list of bills." src="assets/readme/banner-light.png" width="100%">
</picture>

# Goop

Goop (goop.so) is a library of beautifully designed websites and apps, rebuilt as working code that Claude Code and other AI tools build from. Take a component, a section or a whole page, and your AI builds yours from its code. Single components and sections are free; whole website pages and designs come with Goop Pro. The code is React and Tailwind CSS.

[![MIT licence for the skill](https://img.shields.io/badge/skill-MIT-123fe3?style=flat-square)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/Goop-so/skills?style=flat-square&color=123fe3&label=release)](https://github.com/Goop-so/skills/releases/latest)
[![Works in Claude Code, Grok Build (formerly Cursor) and Codex](https://img.shields.io/badge/works%20in-Claude%20Code%20%C2%B7%20Grok%20Build%20%C2%B7%20Codex-5e5e60?style=flat-square)](#install)

[Install](#install) · [Try it](#try-it) · [Slash commands](#slash-commands) · [What is inside](#what-is-inside) · [FAQ](#faq) · [goop.so](https://goop.so/?ref=plugin-readme)

</div>

The Goop plugin connects your agent to that library. It adds the Goop server, and skills that go with it:

- **The Goop server** (`https://mcp.goop.so/mcp`). Your agent looks up Goop's designs, reads any part's page and
  installs parts into your app; with Goop Pro it also installs whole designs, updates them and plans a page or a whole
  app. You sign in with your email the first time a Goop tool is used. The sections and pages of the
  [website library](https://goop.so/sites?ref=plugin-readme) come through the same server;
  [the whole library](https://goop.so/library?ref=plugin-readme) has the apps too.
- **In Claude: five skills that lead Claude to the server.** You name a design or pick one from pictures, and Claude builds
  the website, section, redesign, app screen or artwork from it. Not connected, Claude says so and where to sign in.
- **In Codex and Grok Build: the Goop design skill**, MIT-licensed: the look as rules and plain CSS, so even a single HTML page comes back in it,
  before you sign in too. New apps and screens get the look; in an app that already has its own style, it asks first.

```
/plugin install goop --marketplace goop-so/skills
```

That is Claude Code. Grok Build (formerly Cursor) and Codex are under [Install](#install).

## Without Goop, and with it

Left: the usage-analytics dashboard Claude Sonnet 5.5 built on its own. Right: a usage-analytics dashboard built
from Goop's parts.

<table>
  <tr>
    <th width="50%">Without Goop</th>
    <th width="50%">With Goop</th>
  </tr>
  <tr>
    <td><img src="assets/readme/usage-analytics-without-goop.jpg" alt="Sonnet's own look: a sidebar, a row of range tabs, four stat cards with sparklines and four charts." width="100%"></td>
    <td><img src="assets/readme/usage-analytics-with-goop.jpg" alt="Goop's usage-analytics showcase app: a trial notice, range tabs and a date range, four stat cards with sparklines, and a daily chart of active accounts and interviews." width="100%"></td>
  </tr>
  <tr>
    <td>Sonnet's own look, a tidy dashboard of its own making.</td>
    <td>Built from Goop's parts: its app frame, date range, cards and charts.</td>
  </tr>
</table>

## At a glance

| | |
|---|---|
| **What it is** | The Goop server and its skills in one plugin: five for Claude, the Goop design skill for Codex and Grok Build. |
| **Who it is for** | People who build websites, apps and tools with an AI coding agent and want every screen to look like one product. |
| **Works with** | Claude Code, Grok Build (formerly Cursor) and Codex. In the Claude app and ChatGPT, add Goop as a connector: [goop.so/docs/connect](https://goop.so/docs/connect?ref=plugin-readme). |
| **Account** | A Goop account, made the first time you sign in. On a free account your agent installs any single component or website section, a few a day; whole designs, whole website pages, effects, page plans and updates come with Goop Pro ([goop.so/pricing](https://goop.so/pricing?ref=plugin-readme)). |
| **Licence** | The skills: MIT. Goop's parts: Goop's terms ([goop.so/terms](https://goop.so/terms)). |
| **Made by** | Goop ([goop.so](https://goop.so/?ref=plugin-readme)), independent and not affiliated with Anthropic, Anysphere or OpenAI. |

## Install

<details open>
<summary><b>Claude Code</b>: as a plugin from Goop's own marketplace</summary>
<br>

One step on Claude Code 2.1.275 or later:

```
/plugin install goop --marketplace goop-so/skills
```

or in two steps from the terminal:

```bash
claude plugin marketplace add goop-so/skills
```

```bash
claude plugin install goop@goop
```

Then `/mcp`, pick **goop**, Authenticate, and sign in with your email.

</details>

<details>
<summary><b>Codex</b>: from the same repository</summary>
<br>

```bash
codex plugin marketplace add goop-so/skills
```

Then install **Goop** from the Goop marketplace in Codex's plugin list, and sign in when Codex asks (or
`codex mcp login goop`).

</details>

<details>
<summary><b>Grok Build (formerly Cursor)</b>: from the Grok Build Marketplace, or as a local plugin</summary>
<br>

Install **Goop** from the Grok Build Marketplace once it is listed, or clone this repository into
`~/.cursor/plugins/local/goop` (the folder keeps its old name) and reload the window. Grok Build shows "Needs login"
beside goop: click it and sign in.

</details>

<details>
<summary><b>Gemini CLI</b>: as an extension</summary>
<br>

```bash
gemini extensions install https://github.com/Goop-so/skills
```

Restart Gemini CLI, then run `/mcp auth goop` and sign in. The extension adds the Goop server and the design skill.

</details>

<details>
<summary><b>Any agent that reads SKILL.md</b>: the design skill alone, with the skills CLI</summary>
<br>

```bash
npx skills add goop-so/skills
```

This adds the MIT design skill only (`skills/goop-design`), with no server and no sign-in, to Claude Code, Codex,
Grok Build and the other agents the skills CLI supports. For Goop's parts and page plans, add the plugin above.

</details>

## How to update

- **Claude Code:** `claude plugin marketplace update goop`, then `claude plugin update goop@goop`, then `/reload-plugins`
  (or in a session: `/plugin marketplace update goop`, then Installed → Update now). To update on its own, switch on
  auto-update for this marketplace under `/plugin` → Marketplaces.
- **Codex:** `codex plugin marketplace upgrade goop`.
- **Grok Build (formerly Cursor)**, as a local plugin: pull this repository again.
- **Gemini CLI:** `gemini extensions update goop`.
- **A skill copied by hand or with `npx skills add`:** add it again.

What changed in each version: [CHANGELOG.md](CHANGELOG.md).

## Try it

| | Prompt |
|---|---|
| 1 | "Show me the Goop design systems." |
| 2 | "Add Goop's button and dialog to this app." |
| 3 | "Plan an invoices list page with a table and filters, then build it." |
| 4 | "Make me a dashboard to track my freelance work: hours this week, unpaid invoices and upcoming deadlines." |

## Slash commands

The Goop server offers five commands:

| Command | What it does |
|---|---|
| `start` | Shows Goop's design systems, asks which one to use, and asks whether to make a new React + Tailwind app or work in your own. |
| `plan-page` | Plans the screen you name (a dashboard, a list, settings …): a page plan with Goop Pro; on a free plan, the look and single parts to build it from. |
| `add-parts` | Adds the parts you name in plain words, such as "button and dialog": it finds them, shows you the files the install writes, then installs them. |
| `status` | Checks the connection: your account, your plan, today's installs left and what comes next. |
| `update` | With Goop Pro, updates the Goop parts in your app, or the ones you name: it shows what would change and overwrites only after your yes. |

In Claude Code they are in the `/` menu as `/goop:start (MCP)`, `/goop:plan-page (MCP)` and so on, and can be typed as
`/mcp__goop__start`. When Goop comes through the plugin, the server's name in the command may carry the plugin's name
too, so type `/goop` or `/mcp__` and pick from the menu. Other apps show the commands in their own way.

## What is inside

| File | What it is |
|---|---|
| [`plugins/goop/.mcp.json`](plugins/goop/.mcp.json), [`mcp.json`](mcp.json), [`.mcp.json`](.mcp.json) | The Goop server's address for Claude Code, Grok Build and Codex. No key or token: you sign in. |
| [`gemini-extension.json`](gemini-extension.json) | The same server and skill as a Gemini CLI extension. |
| [`SKILL.md`](skills/goop-design/SKILL.md) | The skill: when to load it, how to build, and the rules for colour, surfaces, type, density, buttons, lists, choices, charts, motion, light and dark, and phone width. |
| [`goop.css`](skills/goop-design/assets/goop.css) | The look: every token for light and dark, and the core parts as plain CSS classes. Scoped to `.goop`, so it also works inside a host page. |
| [`goop-tailwind.css`](skills/goop-design/assets/goop-tailwind.css) | For Tailwind CSS v4: gives Tailwind the look's names (`bg-background`, `text-muted-foreground`, `rounded-card` …). Names only; the values stay in `goop.css`. |
| [`starter.html`](skills/goop-design/assets/starter.html) | A working overview page built from those classes, with a light/dark switch. The banner at the top of this page is a picture of it. |
| [`icons.md`](skills/goop-design/assets/icons.md) | 33 outline icons from an open icon pack, copied unchanged. |
| [`DESIGN.md`](DESIGN.md) | The same look as a DESIGN.md file (tokens in YAML front matter, rules in prose), for tools that read that format. |

Two variants of the same skill ship here, written from one source (`tools/SKILL.src.md`, built by
`python3 tools/build.py`): `skills/goop-design/` is provider-neutral (Grok Build and Codex), and `plugins/goop/` adds one
line for Claude's artifacts (Claude Code).

## What it runs, sends and fetches

- **The server:** once you sign in, your agent's Goop requests go to `mcp.goop.so`. Goop keeps your account and its plan
  and counts the day's installs; it never sees your app's files. Install commands fetch the parts from
  `registry.goop.so`. The Goop server asks your agent to show you the files each install writes and to wait for your
  yes before your account's first Goop Pro install (it ends the 14-day refund), an overwrite or parts you did not ask
  for; your tool's own permission settings may ask as well. Privacy: [goop.so/privacy](https://goop.so/privacy).
- **The skill:** instructions and stylesheets only. In a project it has your agent self-host Inter or use the system
  font, because a court has held that loading Google Fonts without the visitor's consent breaches the GDPR. Only where a
  platform allows no other font host (a Claude artifact) do pages load Inter from Google Fonts. Pages may also load one
  charting library at a pinned version from jsDelivr when they are viewed.

## FAQ

<details>
<summary><b>Do I need an account?</b></summary>
<br>

For the server, yes: a Goop account, made the first time you sign in with your email. The skill works without one.

</details>

<details>
<summary><b>What is free?</b></summary>
<br>

The skill (MIT), and on a free Goop account any single component or website section, a few a day. Goop Pro is the rest:
a whole design in one go, whole website pages, every effect, page plans and updates; those tools say so when asked.
Plans: [goop.so/pricing](https://goop.so/pricing?ref=plugin-readme).

</details>

<details>
<summary><b>Will Goop restyle the app I already have?</b></summary>
<br>

Goop asks before restyling an app that already has its own style; new apps and screens get the look. Say no and your
agent keeps your app's own style for the rest of the conversation.

</details>

<details>
<summary><b>Can I add only the server, not the skill?</b></summary>
<br>

Yes. In Claude Code:

```bash
claude mcp add --transport http goop https://mcp.goop.so/mcp
```

If the plugin is installed, turn it off with `claude plugin disable goop@goop`, so Goop is not connected twice.

</details>

<details>
<summary><b>Does it need Tailwind?</b></summary>
<br>

Goop's parts are React + Tailwind CSS v4. The skill alone also works for a single HTML page with the plain CSS classes in
`goop.css`.

</details>

<details>
<summary><b>I see two sets of Goop tools.</b></summary>
<br>

Goop is connected twice, say this plugin and a Goop connector in claude.ai. Turn one off.

</details>

<details>
<summary><b>A page came back in a different style. What now?</b></summary>
<br>

Say "use the Goop look" in the chat, or check that the plugin is switched on in your tool.

</details>

## Support

Questions and problems: [open an issue](https://github.com/goop-so/skills/issues) or see
[goop.so/support](https://goop.so/support). More about Goop: [goop.so](https://goop.so/?ref=plugin-readme).

## Licence

The skill and this repository: MIT, see [LICENSE](LICENSE). The icon paths come from an open icon pack under the MIT
licence and the Inter font is under the SIL Open Font License; both are credited in [NOTICE](NOTICE). Goop's parts,
installed through the server, are under Goop's own terms: [goop.so/terms](https://goop.so/terms).
