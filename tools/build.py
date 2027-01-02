#!/usr/bin/env python3
"""Build the two variants of the Goop design skill from one source, check them, and pack the upload zips.

  python3 tools/build.py            write both variants, run every check, pack dist/
  python3 tools/build.py --release  the same, and also refuse while the licence still has its placeholder

The source is tools/SKILL.src.md plus skills/goop-design/assets/. Blocks between <!-- claude --> and <!-- /claude -->
go only into the Claude variant (plugins/goop/), blocks between <!-- agents --> and <!-- /agents --> only into
the provider-neutral variant (skills/goop-design/, used by `npx skills`, Cursor and Codex). The one plugin, `goop`,
carries the Goop server and the skill. Claude's directory takes no stylesheet or page file from a community plugin, so
the Claude variant carries those three files as Markdown, each with one code block that holds the file whole. The OpenAI directory ZIP gets a
root plugin.json in the Agent Plugins format, made here from .codex-plugin/plugin.json, and its own mcp.json. Never edit a generated
SKILL.md by hand: edit the source and run this again. Needs only Python 3; it fetches nothing.
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "SKILL.src.md"
NEUTRAL = ROOT / "skills" / "goop-design"
CLAUDE_PLUGIN = ROOT / "plugins" / "goop"
CLAUDE = CLAUDE_PLUGIN / "skills" / "goop-design"
DIST = ROOT / "dist"
VERSION = "0.3.5"
PLUGIN = "goop"
MCP_URL = "https://mcp.goop.so/mcp"
# OpenAI's listing uses files mode (no token in any tool answer; apps/pro-server/README.md, "The two paths").
OPENAI_MCP_URL = "https://mcp.goop.so/mcp/files"
OPENAI_AUTH_ISSUER = "https://seamless-affection-61.authkit.app"  # production WorkOS AuthKit
OPENAI_WEBSITE = "https://goop.so/?ref=openai-plugins"
# The demo video of the five test cases for OpenAI's review; the OpenAI ZIP is packed only once it is set.
DEMO_VIDEO_URL = "https://youtu.be/t9A_QLgLA1M"

# Words that must never appear in a public file: Goop's theme names, its sample brand, the reference products.
FORBIDDEN = ["trail", "meadow", "obsidian", "pebble", "pumice", "timber", "ember", "fieldwork", "amie", "linear"]
# The skill's own text names the two release themes: the free look is Trail's, and Meadow is another look. Only the skill's words may; the CSS, the starter, the manifests and the READMEs still may not.
THEME_NAMES = {"trail", "meadow"}
SKILL_TEXT = {"SKILL.md", "SKILL.src.md"}
ALLOWED_PHRASES = ["linear-gradient", "linear gradient"]  # CSS words, not names
PLACEHOLDER = "[[COPYRIGHT HOLDER"
# Words for internal notes about people, never in a public file (this line is the one place build.py may hold them).
INTERNAL_WORDS = ["the owner", "owner's"]
# The ask-first rule, word for word as the Goop server's instructions say it; both skill variants carry it.
ASK_FIRST = ("Use the Goop look for a new app, page or screen. In a project that already has its own style (its own "
             "stylesheet, theme or component library, beyond a template's defaults), ask the user once before restyling "
             "it or building in the Goop look, unless they asked for Goop; on a no, keep the project's own style for the "
             "rest of the conversation.")
# The first line of both stylesheets: the MIT notice travels with every copy pasted into an app.
LICENCE_COMMENT = "/* Goop look · MIT License · Copyright (c) 2026 Goop · https://github.com/Goop-so/skills */"

# The files Claude's directory does not take as they are: the Markdown file that carries each in the Claude variant, the
# code block's language, and the line that says what it is.
CARRIED = {
    "goop.css": ("goop-css.md", "css", "The Goop look's stylesheet: the code block below is `goop.css`, whole."),
    "goop-tailwind.css": ("goop-tailwind-css.md", "css", "The look's names for Tailwind v4: the code block below is "
                          "`goop-tailwind.css`, whole."),
    "starter.html": ("starter-html.md", "html", "A worked page in the Goop look: the code block below is the page, whole."),
}
# The words that point at those files, as the Claude variant says them; each must be in the text it replaces.
CARRIED_WORDS = {
    "SKILL.md": [
        ("""The look is `assets/goop.css`: the exact light and dark values and the core parts as `g-` classes. **Copy the file with
a command** (`cp`, or `node -e "require('fs').copyFileSync('<from>','<to>')"`): never retype, trim or approximate it.
You do not need to read it: every class is listed below.""",
         """The look is one stylesheet, `goop.css`: the exact light and dark values and the core parts as `g-` classes. It is the one
code block of `assets/goop-css.md`. **Write that block to a file with a command** that takes the lines between its two
code fences, whole and unchanged: never retype, trim or approximate it. You do not need to read it: every class is
listed below."""),
        ("""1. Copy `assets/goop.css` into the project (for example `src/styles/goop.css`); with Tailwind v4 also copy
   `assets/goop-tailwind.css` (copy it, no need to read it). Import them once:""",
         """1. Write the code block of `assets/goop-css.md` into the project as `goop.css` (for example in `src/styles/`); with
   Tailwind v4 also the code block of `assets/goop-tailwind-css.md`, as `goop-tailwind.css` beside it (no need to read
   either). Import them once:"""),
        ("(a codebase with a `package.json`)", "(a codebase that already uses React)"),
        ("""A library only as exactly
  `recharts@2.15.3` (React) or `https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js` (plain HTML),
  coloured with the same variables""", """A library only as exactly
  Recharts 2.15.3 (React) or Chart.js 4.4.7, its one-file build from jsDelivr (plain HTML), coloured with the same
  variables"""),
    ],
    "references/single-file.md": [
        ("""1. Start from `assets/starter.html` (a worked page: frame, stats, a chart, rows, the light/dark switch, the phone tab
   bar). Put `assets/goop.css` into its `<style>` where the comment says, whole and unchanged: copy it with a command
   where you can; where you cannot, write it out exactly as the file has it.""",
         """1. Start from the page in the code block of `assets/starter-html.md` (a worked page: frame, stats, a chart, rows, the
   light/dark switch, the phone tab bar). Put the code block of `assets/goop-css.md` into its `<style>` where the comment
   says, whole and unchanged: move it with a command where you can; where you cannot, write it out exactly as it is."""),
        ("""then build the user's page from the classes.
""", """then build the user's page from the classes. The page holds
   no script; write a small one of your own for what the user's page does. The round button in the top bar puts the
   class `dark` or `light` on the root element. A press in the range moves `aria-pressed`, one in the sidebar or the tab
   bar moves `aria-current` and the title in the top bar. A row's button changes its list and the number that counts it,
   and says so for a moment in a `.g-toast`. The chart fits its card by itself: each point runs from 0 to 100 across, and
   down from the top in px.
"""),
        ("""React: `react@19.1.0` and `react-dom@19.1.0` from
   `https://cdn.jsdelivr.net/npm/...+esm` through an import map, with the same class names (`className="g-card"`).""",
         """React: version 19.1.0 of React and of React DOM,
   jsDelivr's ES modules, through an import map, with the same class names (`className="g-card"`)."""),
    ],
    "references/polish.md": [
        ("""plain HTML page, `assets/goop.css` in its `<style>`""", """plain HTML page, the code block of `assets/goop-css.md` in its `<style>`"""),
    ],
}
# Claude's directory refuses a plugin whose text holds commands, package managers, variables or names of settings files
# (1 January 2027: 0.3.3 came back for it). Its check matches words, so these stay out of every text file of the plugin;
# how to add and update it stands in the repo's own README.
REFUSED_WORDS = re.compile(
    r"\b(?:npm|npx|pnpm|yarn|pip|brew|curl|wget|bash|sudo)\b|\binstall\w*|\bmarketplace\b|\bcredentials?\b|\bhooks?\b|"
    r"\.mcp\.json|package\.json|settings\.json|CLAUDE\.md|AGENTS\.md|claude (?:plugin|mcp)|(?<!-)--(?:scope|transport|marketplace|allowed)\w*|"
    r"\$\{|\$[A-Z]|&#\w+;|(?<!/)/(?:mcp|plugin)\b", re.I)
# The starter page as Claude's plugin carries it, drawn without a script: 0.3.4 came back for the script's code (2 January
# 2027, "shell command, variable, or character code"). Its rows and chart are written out; what the script did stands in
# words in references/single-file.md. Change starter.html, then this one; check_carried compares their first parts.
CLAUDE_STARTER = ROOT / "tools" / "claude-starter.html"

problems: list[str] = []


def fail(msg: str) -> None:
    problems.append(msg)


def variant(text: str, keep: str) -> str:
    drop = "agents" if keep == "claude" else "claude"
    # Whole-line blocks first (marker lines and their newline), then inline blocks.
    text = re.sub(rf"^<!-- {drop} -->\n.*?^<!-- /{drop} -->\n", "", text, flags=re.S | re.M)
    text = re.sub(rf"<!-- {drop} -->.*?<!-- /{drop} -->", "", text, flags=re.S)
    text = re.sub(rf"^<!-- /?{keep} -->\n", "", text, flags=re.M)
    text = re.sub(rf"<!-- /?{keep} -->", "", text)
    if "<!--" in text:
        fail(f"{keep}: a marker was left in the skill text")
    return text


def frontmatter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail("SKILL.md has no front matter")
        return {}
    out = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        if len(v) > 1 and v[0] == v[-1] == '"':
            v = v[1:-1]
        elif ": " in v:
            fail(f"front matter: {k.strip()} holds ': ' unquoted, which a YAML reader refuses")
        out[k.strip()] = v
    return out


def carried_block(name: str) -> str:
    """The file as its code block holds it."""
    return CLAUDE_STARTER.read_text() if name == "starter.html" else (NEUTRAL / "assets" / name).read_text()


def carry_files(folder: Path) -> None:
    """Put the stylesheets and the starter page into Markdown files, and say so where the skill names them."""
    for name, (md, lang, line) in CARRIED.items():
        (folder / "assets" / name).unlink()
        (folder / "assets" / md).write_text(f"# {name}\n\n{line}\n\n```{lang}\n{carried_block(name).rstrip()}\n```\n")
    for rel, pairs in CARRIED_WORDS.items():
        text = (folder / rel).read_text()
        for old, new in pairs:
            if text.count(old) != 1:
                fail(f"claude: {rel} no longer holds the words that name a carried file: {old[:50]}…")
            text = text.replace(old, new)
        (folder / rel).write_text(text)


def check_carried(folder: Path) -> None:
    page, whole = CLAUDE_STARTER.read_text(), (NEUTRAL / "assets" / "starter.html").read_text()
    if "<script" in page:
        fail("claude: tools/claude-starter.html holds a script, which the check of Claude's directory refuses")
    first = page.split('<div role="img"')[0].split("</style>")[1]
    if first != whole.replace(' id="unpaid"', "").split('<svg class="g-chart"')[0].split("</style>")[1]:
        fail("claude: tools/claude-starter.html no longer starts as starter.html does")
    for name, (md, lang, _) in CARRIED.items():
        blocks = re.findall(r"^```(\w+)\n(.*?)^```$", (folder / "assets" / md).read_text(), re.S | re.M)
        if blocks != [(lang, carried_block(name).rstrip() + "\n")]:
            fail(f"claude: {md} does not hold {name} whole, in one code block")
    for f in sorted(CLAUDE_PLUGIN.rglob("*")):
        if f.is_file() and f.suffix not in {".md", ".json", ".svg", ".png"} and f.name not in {"LICENSE", "NOTICE"}:
            fail(f"claude: {f.relative_to(ROOT)} is a kind of file Claude's directory does not take")
        if f.name not in {".mcp.json", "LICENSE", "NOTICE"} and f.suffix in {".md", ".json"}:
            for bad in REFUSED_WORDS.findall(f.read_text()):
                fail(f"claude: {f.relative_to(ROOT)} holds {bad!r}, which the check of Claude's directory refuses")
        if f.suffix == ".md" and re.search(r"`assets/[a-z-]+\.(?:css|html)`", f.read_text()):
            fail(f"claude: {f.relative_to(ROOT)} names a stylesheet or page file that is not there")


def check_skill(folder: Path, label: str) -> str:
    text = (folder / "SKILL.md").read_text()
    fm = frontmatter(text)
    name, desc = fm.get("name", ""), fm.get("description", "")
    if set(fm) - {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}:
        fail(f"{label}: front matter keys outside the open spec: {sorted(set(fm))}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64 or name != folder.name:
        fail(f"{label}: skill name {name!r} breaks the spec or does not match its folder")
    if not 1 <= len(desc) <= 1024:
        fail(f"{label}: description is {len(desc)} characters (1-1024)")
    if re.search(r"\bclaude\b|\banthropic\b", name, re.I):
        fail(f"{label}: the skill name names a provider")
    if len(text.splitlines()) > 500:
        fail(f"{label}: SKILL.md is over 500 lines")
    if label == "neutral" and re.search(r"\bclaude\b|\banthropic\b|artifact", text, re.I):
        fail("neutral: the provider-neutral skill names a provider or its artifacts")
    if "ALWAYS" in desc:
        fail(f"{label}: the description says ALWAYS; it is a plain trigger beside other skills")
    if ASK_FIRST not in text:
        fail(f"{label}: SKILL.md does not carry the ask-first rule word for word")
    for ref in re.findall(r"`((?:assets|references)/[^`]+)`", text):
        if not (folder / ref).exists():
            fail(f"{label}: SKILL.md names {ref}, which is not there")
    return desc


def check_assets(folder: Path, label: str) -> None:
    a = folder / "assets"
    css = (a / "goop.css").read_text()
    for name in ("goop.css", "goop-tailwind.css"):
        if not (a / name).read_text().startswith(LICENCE_COMMENT + "\n"):
            fail(f"{label}: {name} does not start with the MIT licence comment")
    starter = (a / "starter.html").read_text()
    # The starter is the page alone: goop.css goes where its comment says, so the agent never reads a second copy.
    style = re.search(r"<style>\n?(.*?)\n?</style>", starter, re.S)
    if not style or "Put assets/goop.css here" not in style.group(1) or ".g-app {" in style.group(1):
        fail(f"{label}: starter.html should hold the comment where goop.css goes, never a copy of it")
    # Every icon drawn in the starter must be one of the pack paths in icons.md.
    pack = set(re.findall(r'd="([^"]+)"', (a / "icons.md").read_text()))
    for d in re.findall(r'<path d="([^"]+)"', starter):
        if d not in pack and "${" not in d:  # chart lines drawn by the page's script are data, not icons
            fail(f"{label}: starter.html draws an icon path that is not in icons.md: {d[:40]}…")
    for f in a.iterdir():
        t = f.read_text()
        if re.search(r'(?<![A-Za-z0-9_-])t-[a-z]', t) or ".trail" in t:
            fail(f"{label}: {f.name} still carries the old class names")
    # The Tailwind mapping holds names only: every value is a var() of goop.css or a shadow built from them.
    tw = (a / "goop-tailwind.css").read_text()
    for var in re.findall(r"var\((--[a-z0-9-]+)\)", tw):
        if not re.search(rf"{var}\s*:", css):
            fail(f"{label}: goop-tailwind.css uses {var}, which goop.css does not define")


def check_public_tree() -> None:
    for f in ROOT.rglob("*"):
        rel = f.relative_to(ROOT)
        if not f.is_file() or rel.parts[0] in {".git", "dist"} or rel.parts[:1] == ("tools",) and f.suffix == ".pyc":
            continue
        if f.name in {".DS_Store", "Thumbs.db", "desktop.ini"} or f.is_symlink():
            fail(f"{rel}: not allowed in the repo")
        if f.suffix not in {".png", ".svg"} and f.stat().st_size > 256 * 1024:
            fail(f"{rel}: over 256 KiB")
        if f.suffix in {".png"}:
            continue
        text = f.read_text(errors="replace").lower()
        if rel == Path("tools/build.py"):
            # This file lists the words it looks for: only its word-list line may hold the internal words.
            notes = "\n".join(l for l in text.splitlines() if not l.startswith("internal_words = "))
            for word in INTERNAL_WORDS:
                if word in notes:
                    fail(f"{rel}: a comment says {word!r} (comments say what the code does)")
            continue
        for word in INTERNAL_WORDS:
            if word in text:
                fail(f"{rel}: says {word!r} (an internal note in a public file)")
        for phrase in ALLOWED_PHRASES:
            text = text.replace(phrase, "")
        skill_text = f.name in SKILL_TEXT or rel.parent.name == "references"
        for word in FORBIDDEN:
            if skill_text and word in THEME_NAMES:
                continue
            if re.search(rf"\b{word}\b", text):
                fail(f"{rel}: names {word!r}")


def check_manifests() -> None:
    def load(p):
        return json.loads((ROOT / p).read_text())

    claude = load("plugins/goop/.claude-plugin/plugin.json")
    market = load(".claude-plugin/marketplace.json")
    cursor = load(".cursor-plugin/plugin.json")
    codex = load(".codex-plugin/plugin.json")
    cmarket = load(".agents/plugins/marketplace.json")
    for label, m in [("claude", claude), ("cursor", cursor), ("codex", codex)]:
        if m.get("name") != PLUGIN:
            fail(f"{label} manifest: name is not {PLUGIN}")
        if m.get("version") != VERSION:
            fail(f"{label} manifest: version is not {VERSION}")
        for key in ("description", "author", "license"):
            if not m.get(key):
                fail(f"{label} manifest: {key} missing")
    gemini = load("gemini-extension.json")  # Gemini CLI's gallery reads it at the root (geminicli.com)
    if gemini.get("name") != PLUGIN or gemini.get("version") != VERSION or "httpUrl" not in gemini["mcpServers"][PLUGIN]:
        fail("gemini manifest: name, version or server address is off")
    if market["plugins"][0]["version"] != VERSION or market["plugins"][0]["name"] != PLUGIN:
        fail("claude marketplace: entry name or version is off")
    reserved = {"claude-code-marketplace", "claude-plugins-official", "anthropic-marketplace", "anthropic-plugins",
                "agent-skills", "claude-community", "claude-plugins-community", "healthcare"}
    if market["name"] in reserved or re.match(r"claude|anthropic", market["name"]):
        fail("claude marketplace: a reserved name")
    for entry in market["plugins"]:
        src = entry["source"]
        if not src.startswith("./") or ".." in src or not (ROOT / src / ".claude-plugin/plugin.json").exists():
            fail(f"claude marketplace: source {src} does not resolve")
    for p in (claude.get("icon"),):
        if p and not (CLAUDE_PLUGIN / p).exists():
            fail(f"claude manifest: {p} missing")
    if cursor.get("logo") and not (ROOT / cursor["logo"]).exists():
        fail("cursor manifest: logo missing")
    if ".." in cursor.get("logo", "") or cursor.get("logo", "").startswith("/"):
        fail("cursor manifest: logo path must be relative")
    ui = codex["interface"]
    if len(ui["displayName"]) > 30 or len(ui["shortDescription"]) > 30 or len(ui["longDescription"]) > 4000:
        fail("codex manifest: an interface text is over its limit")
    if len(ui["defaultPrompt"]) > 3 or any(len(p) > 128 for p in ui["defaultPrompt"]):
        fail("codex manifest: default prompts over the limit")
    if re.search(r"plugin|mcp", ui["displayName"], re.I):
        fail("codex manifest: displayName appends Plugin or MCP")
    for k in ("logo", "composerIcon"):
        if not (ROOT / ui[k]).exists():
            fail(f"codex manifest: {ui[k]} missing")
    if not (ROOT / codex["skills"] / "goop-design" / "SKILL.md").exists():
        fail("codex manifest: skills path does not hold the skill")
    blob = json.dumps(codex).lower()
    for word in ("price", "pricing", "subscription", "free trial", "discount", "pro plan", "claude", "anthropic"):
        if word in blob:
            fail(f"codex manifest: says {word!r} (pricing, promotion or another provider)")
    e = cmarket["plugins"][0]
    if not {"policy", "category"} <= set(e) or not {"installation", "authentication"} <= set(e["policy"]):
        fail("codex marketplace: entry lacks policy or category")
    for f in ("README.md", "LICENSE", "NOTICE"):
        if not (CLAUDE_PLUGIN / f).exists():
            fail(f"claude plugin folder: {f} missing")
    for n in (ROOT / "NOTICE", CLAUDE_PLUGIN / "NOTICE"):
        t = n.read_text()
        if "Paweł Kuna" not in t or "Permission is hereby granted" not in t:
            fail(f"{n.relative_to(ROOT)}: Tabler's copyright line or MIT permission text is missing")
    # Every route carries the same server: Claude Code's plugin, Cursor's root mcp.json, Codex's .mcp.json.
    for rel, want_type in (("plugins/goop/.mcp.json", "http"), ("mcp.json", None), (".mcp.json", None)):
        try:
            srv = load(rel)["mcpServers"]["goop"]
        except (FileNotFoundError, KeyError):
            fail(f"{rel}: no mcpServers.goop")
            continue
        if srv.get("url") != MCP_URL or srv.get("type") != want_type or set(srv) - {"url", "type"}:
            fail(f"{rel}: the goop server is not {MCP_URL} alone (no headers, no token)")
    if codex.get("mcpServers") != "./.mcp.json":
        fail("codex manifest: mcpServers does not name ./.mcp.json")
    words = len(re.sub(r"```.*?```", "", (CLAUDE_PLUGIN / "README.md").read_text(), flags=re.S).split())
    if words < 40:
        fail("claude plugin folder: README under 40 words")


AGENT_PLUGINS_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
# The top-level keys the Agent Plugins 1.0.0 schema allows (it sets additionalProperties: false).
AGENT_PLUGINS_KEYS = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license",
                      "keywords", "extensions"}


def openai_manifest() -> dict:
    """The root plugin.json of the OpenAI directory ZIP, in the portable Agent Plugins format.

    OpenAI's plugin docs (developers.openai.com/plugins/build/plugins and /deploy/submission) make
    a root plugin.json with the Agent Plugins $schema the format for new packages, with OpenAI's settings under
    extensions.com.openai; .codex-plugin/plugin.json is kept only "as a compatibility fallback". Skills are found in
    the root skills/ folder, so the manifest names no skills path. It is made from .codex-plugin/plugin.json, which
    stays in the repo for Codex installs straight from GitHub; the repo root gets no plugin.json, because Cursor reads
    a root plugin.json as its other format and does not document what happens when both are present.
    """
    codex = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())
    out = {"$schema": AGENT_PLUGINS_SCHEMA}
    for key in ("name", "version", "description", "author", "homepage", "repository", "license", "keywords"):
        out[key] = codex[key]
    # A plugin with an MCP server: the review block holds exactly 5 positive and 3 negative test cases and the demo
    # video (developers.openai.com/plugins/deploy/submission). No credentials here: the review sign-in is entered in the
    # portal's Review details, never in the package. No hooks, no apps.
    # The OpenAI listing's website link carries its own ref tag, so its visitors are counted apart.
    out["homepage"] = OPENAI_WEBSITE
    interface = {**codex["interface"], "websiteURL": OPENAI_WEBSITE}
    out["extensions"] = {"com.openai": {"interface": interface, "review": {
        "test_cases": {"positive": POSITIVE, "negative": NEGATIVE},
        "demo_recording_url": DEMO_VIDEO_URL,
    }}}
    return out


def openai_mcp() -> dict:
    """The ZIP's mcp.json: one remote server, files mode, OAuth through the client's metadata document (CIMD)."""
    return {"$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "mcpServers": {"goop": {
        "type": "streamable-http", "url": OPENAI_MCP_URL,
        "extensions": {"com.openai": {"auth": {
            # The portal refuses an OAuth block without both endpoints; the production AuthKit's own
            # metadata (mcp.goop.so's protected-resource document points to it) gives them.
            "type": "oauth", "authorizationUrl": f"{OPENAI_AUTH_ISSUER}/oauth2/authorize",
            "tokenUrl": f"{OPENAI_AUTH_ISSUER}/oauth2/token", "client": {"mode": "cimd"}}}},
    }}}


POSITIVE = [
    # Each prompt works in a plain ChatGPT chat with no project open (the review's setting): ChatGPT reads
    # files but cannot write them or run commands, so no case asks it to change "this app".
    {"description": "Lists the Goop themes", "prompt": "Show me the Goop themes.", "tools_triggered": "goop_themes",
     "expected_behavior": "The three Goop themes (Goop, Trail, Meadow), one line each with what it fits and a link to "
                          "its page."},
    {"description": "Builds a small page in the Goop look",
     "prompt": "Make me a small HTML settings page in the Goop look, light and dark.", "tools_triggered": "goop_look",
     "expected_behavior": "Reads the Goop design rules and exact light and dark values, then writes one HTML page that "
                          "uses them."},
    {"description": "Reads a part's page", "prompt": "What props does Trail's Select take?",
     "tools_triggered": "goop_part",
     "expected_behavior": "The Select's import, an example and its props with their values and defaults."},
    {"description": "Gets the files of two parts",
     "prompt": "Get me the files for Trail's button and dialog so I can add them to my React app.",
     "tools_triggered": "goop_files",
     "expected_behavior": "Each file's path and content, the npm packages and the stylesheet lines to add; no token "
                          "in the answer."},
    {"description": "Plans a page", "prompt": "Plan an invoices list page for my React app in Trail, with a table and "
                                              "filters.",
     "tools_triggered": "goop_plan_page",
     "expected_behavior": "The page's layout and why, Trail's recipe for it and the parts to use, with how to get "
                          "their files."},
]
NEGATIVE = [
    {"description": "Weather is not a design task", "prompt": "What's the weather in Amsterdam today?"},
    {"description": "A script with no UI", "prompt": "Write a Python script that renames my holiday photos by date."},
    {"description": "A booking with no UI", "prompt": "Book me a table for two in Amsterdam tonight."},
]


def check_openai_manifest(m: dict) -> None:
    if m.get("$schema") != AGENT_PLUGINS_SCHEMA:
        fail("openai manifest: $schema is not the Agent Plugins 1.0.0 schema")
    if set(m) - AGENT_PLUGINS_KEYS:
        fail(f"openai manifest: keys the Agent Plugins schema does not allow: {sorted(set(m) - AGENT_PLUGINS_KEYS)}")
    if not re.fullmatch(r"(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?", m["name"]) or len(m["name"]) > 64:
        fail("openai manifest: name breaks the Agent Plugins pattern")
    if set(m["author"]) - {"name", "email", "url"}:
        fail("openai manifest: author has keys outside name, email, url")
    oa = m["extensions"]["com.openai"]
    if set(oa) - {"interface", "onboardingSkill", "publication", "review"}:
        fail(f"openai manifest: extensions.com.openai holds keys it may not: {sorted(oa)}")
    cases = oa.get("review", {}).get("test_cases", {})
    if len(cases.get("positive", [])) != 5 or len(cases.get("negative", [])) != 3:
        fail("openai manifest: an MCP plugin needs exactly 5 positive and 3 negative test cases")
    for c in cases.get("positive", []):
        if not all(c.get(k) for k in ("description", "prompt", "tools_triggered", "expected_behavior")):
            fail(f"openai manifest: positive case {c.get('description')!r} lacks a field")
        if not isinstance(c["tools_triggered"], str):
            fail(f"openai manifest: positive case {c.get('description')!r}: tools_triggered must be one string (the portal refuses a list)")
    for c in cases.get("negative", []):
        if not (c.get("description") and c.get("prompt")):
            fail("openai manifest: a negative case lacks a field")
    if any(len(c["prompt"]) > 500 for c in cases.get("positive", []) + cases.get("negative", [])):
        fail("openai manifest: a test prompt is over 500 characters")
    if len(m["keywords"]) > 25 or len(m["description"]) > 4000:
        fail("openai manifest: keywords over 25 or description over 4000 characters")
    for k in ("logo", "composerIcon"):
        p = oa["interface"].get(k, "")
        if not p.startswith("./assets/") or not (ROOT / p).exists():
            fail(f"openai manifest: {k} {p!r} must be a ./assets/ path that is packed")


def pack() -> None:
    DIST.mkdir(exist_ok=True)
    def zipdir(zip_path: Path, base: Path, arc_root: str, include, extra=None) -> None:
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for name, text in (extra or {}).items():
                z.writestr(f"{arc_root}/{name}", text)
            for f in sorted(base.rglob("*")):
                if f.is_file() and include(f.relative_to(base)):
                    z.write(f, f"{arc_root}/{f.relative_to(base)}")
    for old in DIST.glob("*.zip"):
        old.unlink()  # no zip of an earlier layout is left to upload by mistake
    # OpenAI directory upload (the server and the skill; it serves Codex and ChatGPT): the neutral skill under a root plugin.json in
    # the Agent Plugins format. No .codex-plugin/ folder: with extensions.com.openai present, OpenAI ignores it.
    keep = lambda r: r.parts[0] == "skills" or str(r) in {
        "assets/logo.png", "assets/icon.png", "README.md", "LICENSE", "NOTICE"}
    if not DEMO_VIDEO_URL:
        print("· goop-openai.zip not packed: DEMO_VIDEO_URL is empty (the demo video is recorded first)")
    else:
        manifest = json.dumps(openai_manifest(), indent=2, ensure_ascii=False) + "\n"
        mcp = json.dumps(openai_mcp(), indent=2) + "\n"
        zipdir(DIST / "goop-openai.zip", ROOT, PLUGIN, keep, {"plugin.json": manifest, "mcp.json": mcp})
        names = zipfile.ZipFile(DIST / "goop-openai.zip").namelist()
        if {f"{PLUGIN}/plugin.json", f"{PLUGIN}/mcp.json"} - set(names) or any("/.codex-plugin/" in n for n in names):
            fail("goop-openai.zip: plugin.json or mcp.json is missing, or the .codex-plugin/ folder is in it")
    for z in DIST.glob("*.zip"):
        names = zipfile.ZipFile(z).namelist()
        for f in ("LICENSE", "NOTICE"):
            if not any(n.endswith("/" + f) for n in names):
                fail(f"{z.name}: {f} is not in the zip")


def main() -> None:
    # The Claude plugin is 0.5.0 (five skills that lead to the Goop server); this script still writes the 0.3.5 one over it.
    if (ROOT / "plugins/goop/skills/website").exists():
        sys.exit("✗ plugins/goop is 0.5.0 and this script writes 0.3.5: bring in the next build script first")
    src = SRC.read_text()
    (NEUTRAL / "SKILL.md").write_text(variant(src, "agents"))
    if CLAUDE.exists():
        shutil.rmtree(CLAUDE)
    CLAUDE.mkdir(parents=True)
    shutil.copytree(NEUTRAL / "assets", CLAUDE / "assets")
    shutil.copytree(NEUTRAL / "references", CLAUDE / "references")  # read on demand
    (CLAUDE / "SKILL.md").write_text(variant(src, "claude"))
    carry_files(CLAUDE)
    # Every installed or uploaded copy of the skill folder carries the licences: MIT asks that the notice goes with
    # every copy, and the icon paths are Tabler's (their full MIT text is in NOTICE).
    for folder in (NEUTRAL, CLAUDE):
        for f in ("LICENSE", "NOTICE"):
            shutil.copyfile(ROOT / f, folder / f)
    # One description for both variants, so the two copies never drift apart.
    if check_skill(NEUTRAL, "neutral") != check_skill(CLAUDE, "claude"):
        fail("the two variants' descriptions differ")
    check_assets(NEUTRAL, "neutral")
    check_carried(CLAUDE)
    check_manifests()
    check_openai_manifest(openai_manifest())
    check_public_tree()
    if "--release" in sys.argv:
        for f in (ROOT / "LICENSE", CLAUDE_PLUGIN / "LICENSE"):
            if PLACEHOLDER in f.read_text():
                fail(f"{f.relative_to(ROOT)}: the copyright holder is still the placeholder")
    if problems:
        print("\n".join("✗ " + p for p in problems))
        sys.exit(1)
    pack()
    if problems:
        print("\n".join("✗ " + p for p in problems))
        sys.exit(1)
    print("✓ both variants written, every check passed, dist/ packed")


if __name__ == "__main__":
    main()
