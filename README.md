<div align="center">

<sub><code>T-100</code> · TINTA STUDIO · TOOLS</sub>

# Tinta Nib

**A browser-based builder for Claude Agent Skills: write a skill, check it against Anthropic's authoring rules as you type, and export a folder that's ready to install.**

![HTML](https://img.shields.io/badge/HTML%20%2B%20CSS%20%2B%20JS-vanilla-161B26?style=flat-square)
![Dependencies](https://img.shields.io/badge/dependencies-none-C4432D?style=flat-square)
![Build](https://img.shields.io/badge/build-Python%203-161B26?style=flat-square)
![Runs](https://img.shields.io/badge/runs-100%25%20in%20browser-C4432D?style=flat-square)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/nib-dark.png">
  <img src="docs/nib-light.png" alt="Tinta Nib: the skill editor on the left, live checks with a score of 100 and a token meter on the right, and the Inkwell templates across the top." width="100%">
</picture>

</div>

---

## Overview

Claude can learn new abilities through **Agent Skills**: folders that contain a `SKILL.md` file of instructions, plus optional reference docs and scripts. Claude always sees each skill's name and description, and reads the rest only when a task calls for it. When a skill is written well, Claude follows your process, your conventions and your tools without being reminded.

Skills are easy to write badly, though. A vague description means the skill never triggers. A bloated body wastes the context window. A broken file link sends Claude looking for a file that doesn't exist. Anthropic publishes authoring rules for all of this, but nothing checks a skill against them while you write.

**Tinta Nib is that check.** It's a focused editor for Agent Skills that:

1. gets you from an idea to a first draft, even if you've never written a skill: answer a few plain questions, have Claude write it, or start from a template,
2. checks every keystroke against Anthropic's skill rules and explains each problem in plain language,
3. shows how much of Claude's context the skill will use, and
4. exports the finished skill as a correctly structured `.zip` or folder, ready for Claude Code, claude.ai or the Claude API.

It runs entirely in the browser: no account, no server, and no data leaves the page.

## How it works

| Step | What you do | What Nib does |
|:----:|-------------|---------------|
| **1. Start** | Answer a few plain questions, describe the idea for Claude, or pick a template from the Inkwell | Builds a complete first draft from your answers, loads Claude's draft, or loads the template |
| **2. Write** | Edit the name, the description, the instructions, and any reference files or scripts | Formats the `SKILL.md` frontmatter for you and turns the name into a valid folder name |
| **3. Check** | Watch the Checks panel | Scores the skill from 0 to 100, lists errors and warnings with fixes, and measures its token cost |
| **4. Ship** | Download the `.zip`, save to a folder, or copy `SKILL.md` | Builds the folder structure and shows install steps for each Claude product |

## Start from an idea: no experience needed

Most people who want a skill know *what* they want Claude to do, not how a skill file is written. Nib's **Start from an idea** panel offers two ways in.

### Answer questions (works everywhere, no AI)

Nib asks what a beginner can answer without knowing the format:

| # | Question | Becomes |
|---|----------|---------|
| 01 | What should Claude do? | The skill's **name** (e.g. `turning-meeting-notes-action-items`) and the first line of its **description** |
| 02 | What would you say to Claude when you need this? | The **trigger phrases** in the description, the words Claude matches to decide when to use the skill |
| 03 | What are the steps, in order? | A numbered **Workflow** |
| 04 | What should the result look like? | The **Output** section, and a "Produces…" line in the description |
| 05 | Any rules or things to avoid? *(optional)* | A **Rules** list |
| 06 | Paste an example of a good result *(optional)* | `reference/example.md`, linked from the instructions so Claude reads it only when needed |

Nib turns the answers into a skill that follows the rules: it writes the description in third person ("Turns the user's meeting notes…" rather than "my notes"), makes the name a hyphenated gerund, adds a "Use when…" clause, and numbers the steps. A typical set of answers scores **100** on the first try.

### Ask Claude to write it (works everywhere)

- **Inside claude.ai**, Claude drafts the skill directly in the page, using the viewer's own Claude plan.
- **On the public site**, Nib uses a three-step copy-and-paste flow that needs no API key:
  1. **Copy prompt**: Nib builds a prompt containing the idea plus every skill-authoring rule.
  2. **Send it to Claude** in any Claude chat or app.
  3. **Paste Claude's reply**: Nib finds the skill in it, whether Claude answered with JSON (bare, fenced, or surrounded by chat text) or with a plain `SKILL.md`.

The same flow can also **improve an existing skill**: Nib sends the current skill to Claude to tighten it and fix rule violations.

Either path ends in the same editor, where the live checks show anything left to fix.

## Features

| | Feature | Details |
|---|---------|---------|
| ◇ | **Guided mode** | Six plain-language questions build a complete, rule-following skill; no AI and no prior knowledge needed |
| ✓ | **Live rule checks** | Around 20 checks based on Anthropic's [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), re-run on every keystroke |
| ◎ | **Quality score** | A 0–100 score with errors and warnings ranked by severity, so you know what to fix first |
| ▤ | **Token meter** | Splits the skill's cost into what is *always loaded*, what loads *when the skill triggers*, and what sits *in extra files* until needed |
| ✎ | **Ask Claude** | Claude drafts or improves the skill: directly inside claude.ai, or through copy prompt → paste reply on any host |
| ▦ | **Multi-file skills** | Add reference docs, scripts and assets; Nib checks that each one is linked from `SKILL.md` |
| ⇩ | **Export** | `.zip` download, direct save to a skills folder (Chrome and Edge), or copy `SKILL.md` to the clipboard |
| ◐ | **Light and dark themes** | Follows the system setting |
| ↺ | **Autosave** | Your draft is saved in the browser on your device |

### What the checks catch

| Severity | Rule |
|----------|------|
| **Error** | Name missing, over 64 characters, invalid characters, or uses the reserved words `claude` / `anthropic` |
| **Error** | Description missing, over 1,024 characters, or containing XML/HTML tags |
| **Error** | Instruction body empty or over 500 lines |
| **Error** | Links to reference files that don't exist; duplicate file paths; Windows-style `\` paths |
| Warning | Description written in first or second person ("I can…", "You can…") instead of third person |
| Warning | Description doesn't say *when* to use the skill, is too short, or uses vague wording ("helps with", "various") |
| Warning | Generic filler Claude doesn't need ("You are an expert…", "be thorough") |
| Warning | Wording that will go out of date ("as of 2025", "currently", "the latest version") |
| Warning | Extra files that `SKILL.md` never mentions, so Claude would never open them |
| Warning | Files nested more than one folder deep, or reference files that link to other reference files |
| Warning | Reference files over 100 lines without a table of contents; scripts without a usage line |

## The Inkwell

Nib comes with five ready-to-use skills. Each one is a real, installable skill and also a template in the app. Like everything from Tinta Studio, each tool is named after something on an ink-and-drafting desk and numbered like a drawing sheet.

| Sheet | Skill | What it does | The name |
|-------|-------|--------------|----------|
| T-101 | **Flipbook** · `flipbook-pitch-videos` | Plans, animates and renders pitch and promo videos with Remotion, and edits footage with FFmpeg: storyboard, scene build, keyframe review, final MP4 | Ink drawings that move, frame by frame |
| T-102 | **Redline** · `redline-code-review` | Reviews a diff against your team's checklist and reports issues by severity, with file and line references | The red marks on a draft |
| T-103 | **Blotter** · `blotter-web-scraper` | Collects structured data from websites into CSV or JSON; checks robots.txt and waits between requests | Blotting paper soaks up ink; Blotter soaks up data |
| T-104 | **Signature** · `signature-writing-voice` | Drafts emails, posts and messages in your own writing style | Your own hand, in ink |
| T-105 | **Gridline** · `gridline-flutter-setup` | Starts Flutter apps and features with a fixed stack and folder structure | Every app drawn on the same ruled grid |

## Getting started

### Run locally

Requires Python 3 (used only to bundle the templates and serve the page).

```bash
git clone https://github.com/neckolescano/Tinta-Nib.git
cd Tinta-Nib
python app/build.py                              # bundle the Inkwell into the page
python -m http.server 8765 --directory site      # open http://localhost:8765
```

### Deploy

`site/index.html` is one self-contained file. Deploy the `site/` folder to any static host: on Vercel or Netlify, set the output directory to `site`; on GitHub Pages, use a Pages workflow that uploads `site/`.

### Install a skill you made

| Where | How |
|-------|-----|
| **Claude Code** | Unzip to `~/.claude/skills/<skill-name>/` (all projects) or `.claude/skills/<skill-name>/` (one project), then start a new session |
| **claude.ai and the Claude apps** | Settings → Capabilities → Skills → **Upload skill**, and choose the `.zip` |
| **Claude API / Agent SDK** | Upload the zip through the Skills API, or place the folder in your agent's `.claude/skills/` |

To test it, ask for the task the way you normally would, without naming the skill. If it doesn't trigger, add the words you used to its description.

### Add your own skill to the Inkwell

1. Create `skills/<your-skill>/SKILL.md` (plus any `reference/` or `scripts/` files).
2. Give it the next sheet number and a short blurb in `META` in `app/build.py`.
3. Run `python app/build.py`.

## Project structure

```
Tinta-Nib/
├── app/
│   ├── nib.src.html      # the app: HTML, CSS and vanilla JavaScript
│   ├── build.py          # bundles skills/ into the page as templates
│   └── nib.html          # build output for publishing as a Claude artifact
├── site/
│   └── index.html        # build output: standalone page for static hosting
├── skills/               # the Inkwell: five installable Agent Skills
│   ├── flipbook-pitch-videos/
│   ├── redline-code-review/
│   ├── blotter-web-scraper/
│   ├── signature-writing-voice/
│   └── gridline-flutter-setup/
└── docs/                 # README screenshots
```

## Technical notes

- **No dependencies.** The app is a single HTML file in vanilla JavaScript, with no framework, bundler or package install.
- **Zip encoder written from scratch.** Exports use a small ZIP writer (stored entries, CRC-32, UTF-8 file names) instead of a library. Its output is verified with Python's `zipfile`.
- **Safe template embedding.** Templates are bundled as JSON at build time, with `<` escaped so file contents can't break out of the `<script>` tag. All user and template text is rendered with `textContent`, never as HTML.
- **Rule-aware generation without AI.** Guided mode turns plain answers into a skill with small, readable heuristics: verb detection and conjugation (*turn → turning / turns*), stop-word removal for the name, first-person to third-person rewriting for the description, and list cleanup for steps and rules.
- **Forgiving reply parser.** Claude's pasted reply is searched for a JSON object (bare, inside a code fence, or surrounded by prose), with a fallback to a raw `SKILL.md` with frontmatter.
- **No lost work.** Any action that would replace a skill you've edited asks for a second click first.
- **Valid YAML frontmatter.** Descriptions containing colons, quotes or other special characters are quoted and escaped automatically.
- **Works in two environments.** As a standalone page it downloads with a blob link and saves through the File System Access API. Inside claude.ai it uses the host's download and Claude-drafting capabilities, and detects which ones are available.
- **Accessible.** Keyboard-operable tabs and controls, visible focus states, live regions for status messages, and support for reduced motion.

## Roadmap

- [ ] Import an existing skill from a `.zip` or folder
- [ ] Test runner: try sample requests against the description to see whether the skill would trigger
- [ ] Shared gallery for publishing and browsing community skills
- [ ] More Inkwell skills: brand kit, voiceover and captions, social cutdowns

## About Tinta Studio

*Tinta* is ink, where every drawing starts. [Tinta Studio](https://nicho-dev.vercel.app/tinta/) is the room behind my portfolio: drafts, experiments, and the tools I build for my own work. Nib is sheet **T-100**, the first of those tools.

**Nicho Lescano** · [nicho-dev.vercel.app](https://nicho-dev.vercel.app)

## References

- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (Anthropic)
- [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) (Anthropic Engineering)
- [Remotion](https://www.remotion.dev/): React-based video creation used by Flipbook
