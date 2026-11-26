"""Bundle the Inkwell (skills/ folders) into the Tinta Nib page as templates.

Usage: python app/build.py
Writes:
  app/nib.html         - for publishing as a Claude artifact (no doctype; the host wraps it)
  site/index.html       - standalone page for GitHub Pages / Netlify / Vercel
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

# Display order, label and blurb for each template folder.
META = {
    "flipbook-pitch-videos": ("T-101 · Flipbook", "Pitch videos: Remotion + FFmpeg"),
    "redline-code-review": ("T-102 · Redline", "Code review in red ink"),
    "blotter-web-scraper": ("T-103 · Blotter", "Soaks up web data to CSV/JSON"),
    "signature-writing-voice": ("T-104 · Signature", "Drafts that sound like you"),
    "gridline-flutter-setup": ("T-105 · Gridline", "Flutter apps on a fixed grid"),
}


def parse_skill(folder: Path) -> dict:
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n\n?(.*)$", text, re.S)
    if not m:
        raise SystemExit(f"{folder.name}/SKILL.md has no frontmatter")
    fm, body = m.groups()
    fields = {}
    for line in fm.splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip('"')
    files = [
        {"path": p.relative_to(folder).as_posix(), "content": p.read_text(encoding="utf-8")}
        for p in sorted(folder.rglob("*"))
        if p.is_file() and p.name != "SKILL.md"
    ]
    label, blurb = META.get(folder.name, (folder.name, ""))
    return {"id": folder.name, "label": label, "blurb": blurb,
            "name": fields.get("name", ""), "description": fields.get("description", ""),
            "body": body, "files": files}


def main():
    order = list(META)
    folders = sorted((d for d in SKILLS.iterdir() if (d / "SKILL.md").exists()),
                     key=lambda d: order.index(d.name) if d.name in order else 99)
    templates = [parse_skill(d) for d in folders]
    data = json.dumps(templates, ensure_ascii=False).replace("<", "\\u003c")

    src = (ROOT / "app" / "nib.src.html").read_text(encoding="utf-8")
    if "/*__TEMPLATES__*/" not in src:
        raise SystemExit("Template marker missing from nib.src.html")
    page = src.replace("/*__TEMPLATES__*/", data)
    (ROOT / "app" / "nib.html").write_text(page, encoding="utf-8")

    standalone = (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
        "body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n"
        "</head>\n<body>\n" + page + "\n</body>\n</html>\n"
    )
    (ROOT / "site").mkdir(exist_ok=True)
    (ROOT / "site" / "index.html").write_text(standalone, encoding="utf-8")
    print(f"Bundled {len(templates)} templates: {', '.join(t['id'] for t in templates)}")


if __name__ == "__main__":
    main()
