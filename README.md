# Tinta Nib

**T-100 · Tinta Studio · Tools**

> *Tinta* is ink, where every drawing starts. A **nib** is the point where ink becomes a line.

Tinta Nib is the tool where an idea becomes an **Agent Skill** for Claude. You write the skill, Nib checks it against Anthropic's authoring rules as you type, and you get a folder ready to install. It runs entirely in the browser: no server, no account, and nothing leaves the page.

It's one of the tools from [Tinta Studio](https://nicho-dev.vercel.app/tinta/), the room behind my portfolio where drafts, experiments and the tools I build for myself live.

## The desk: what's in this repo

Every tool is named after something on an ink-and-drafting desk, and numbered like a drawing sheet, the same way the portfolio is.

| Sheet | Name | What it is | Why the name |
|-------|------|------------|--------------|
| T-100 | **Nib** | The skill builder app | The point where ink turns into a line: idea → skill |
| — | **Inkwell** | The `skills/` library; Nib's templates | Where the ink is kept; Claude dips into it |
| T-101 | **Flipbook** | Pitch and promo video skill (Remotion + FFmpeg) | Ink drawings that move, frame by frame |
| T-102 | **Redline** | Code review skill | The red marks on a draft, like the red ink on the portfolio |
| T-103 | **Blotter** | Web scraping skill | Blotting paper soaks up ink; Blotter soaks up data |
| T-104 | **Signature** | Writing-in-my-voice skill | Your own hand, in ink |
| T-105 | **Gridline** | Flutter project setup skill | Every app drawn on the same ruled grid |

## Nib features

- **Live checks with a 0–100 score.** Validates the name (length, allowed characters, reserved words), the description (third person, a "Use when…" trigger, vague wording, the 1,024-character limit), body length (under 500 lines), broken or missing file links, files the instructions never mention, nesting depth, Windows-style paths, generic filler, and wording that will go out of date.
- **Token meter.** Shows what a skill costs Claude: metadata that is always loaded, the body that loads when the skill triggers, and extra files that load only on demand.
- **Inkwell templates.** Start from any of the five skills above.
- **Export.** Download a `.zip`, copy `SKILL.md`, or save straight into a skills folder (File System Access API in Chromium browsers).
- **Draft with Claude** (inside claude.ai only). Turn a plain-language idea into a draft skill, or trim a bloated one.
- **Same look as the studio.** Paper, ink and a red marking pen, IBM Plex type, and a drafting-grid background, in light and dark.

## Project structure

```
app/
  nib.src.html     source page (HTML, CSS, vanilla JS)
  build.py         bundles the Inkwell into the page as templates
  nib.html         build output for publishing as a Claude artifact
site/
  index.html       build output: standalone page for static hosting
skills/            the Inkwell: real, installable skills
  flipbook-pitch-videos/
  redline-code-review/
  blotter-web-scraper/
  signature-writing-voice/
  gridline-flutter-setup/
```

## Build and run

Requires Python 3.

```bash
python app/build.py                                  # rebuild after editing app/ or skills/
python -m http.server 8765 --directory site          # open http://localhost:8765
```

To add a skill to the Inkwell, create a folder under `skills/` with a `SKILL.md`, give it the next sheet number in `META` in `app/build.py`, and rebuild.

## Deploy

`site/index.html` is one self-contained file. Publish the `site/` folder on Vercel or Netlify (set the output directory to `site`), or with a GitHub Actions Pages workflow.

## Installing a skill

- **Claude Code:** copy the folder to `~/.claude/skills/<skill-name>/` (all projects) or `.claude/skills/<skill-name>/` (one project).
- **claude.ai:** Settings → Capabilities → Skills → Upload skill, and choose the `.zip` from Nib.

## Technical notes

- The zip encoder is written from scratch (stored entries, CRC-32, UTF-8 filenames), so there are no dependencies.
- Templates are embedded as JSON at build time, with `<` escaped so content can't break out of the script tag.
- Drafts autosave to `localStorage` on the user's own device.
- Linting runs on every keystroke with plain regex and path checks, with no framework.

## References

- [Skill authoring best practices (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Equipping agents for the real world with Agent Skills (Anthropic Engineering)](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- [Remotion](https://www.remotion.dev/)
