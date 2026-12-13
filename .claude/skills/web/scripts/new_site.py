#!/usr/bin/env python3
"""new_site.py: build a new site folder: every page, the stylesheet and the icon. Standard library only.

    python new_site.py <folder> [--name "Business Name"] [--phone ...] [--email ...] [--address ...] [--hours ...]
                       [--look clean|warm|bold] [--brand "#hex"] [--content <file>] [--blog] [--rebuild]

The folder is normally <business folder>/site. When the business folder (the folder above it,
up to 3 levels, that holds brain/) has brain/facts.md, the name, phone, email, address and
hours come from that file, and a different value given here is not used but reported, so the
owner can say which is right. --name may then be left out.

The words come from the content file, notes/content.json in the site folder unless --content
names another (format: references/content-file.md). Claude writes it from the interview and
brain/facts.md before running this. Anything it lacks becomes an [ASK OWNER: ...] blank, and
check.py will not let a page with a blank go online.

Makes index.html, services.html, about.html, contact.html, 404.html, style.css (the chosen look,
built from the brand color), favicon.svg, robots.txt, site.json, and the images/, drafts/ and notes/
folders (blog/ too with --blog). It never writes into a folder that already has files in it, nor into
the business folder itself; a folder holding only notes/ counts as empty and notes/ is kept.
--rebuild writes the pages again into a site made by this script, after copying the pages it
replaces into drafts/before-rebuild-<time>/; photos, notes, drafts and blog posts are kept.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sitekit import find_business, in_skills_folder, load_json, out, read_facts, run_main, save_json  # noqa: E402
import looks  # noqa: E402
from sitebuild import TEMPLATES, Builder  # noqa: E402

MADE = ("index.html", "services.html", "about.html", "contact.html", "404.html", "blog/index.html", "style.css", "favicon.svg")


def main() -> int:
    ap = argparse.ArgumentParser(description="Start a site folder.")
    ap.add_argument("folder")
    ap.add_argument("--name", default="")
    ap.add_argument("--phone", default="")
    ap.add_argument("--email", default="")
    ap.add_argument("--address", default="")
    ap.add_argument("--hours", default="")
    ap.add_argument("--look", choices=looks.ORDER, default="")
    ap.add_argument("--brand", default="", help="the owner's brand color, like #1f6f5c")
    ap.add_argument("--content", default="", help="the content file; default notes/content.json in the site folder")
    ap.add_argument("--blog", action="store_true", help="add the blog folder and a Blog link")
    ap.add_argument("--rebuild", action="store_true", help="write the pages again into a site this script made")
    args = ap.parse_args()

    site = Path(args.folder).expanduser().resolve()
    if in_skills_folder(site):
        out(f"{site} is inside the skills folder, so I made nothing. Run this from the folder Claude Code was opened in, "
            "never after a cd into the skill folder, and give the site folder as \"<business folder>/site\".")
        return 2
    if (site / "brain").is_dir():
        out(f"{site} is the business folder itself. The site goes in its own folder inside it: {site / 'site'}.")
        return 2

    content_path = Path(args.content).expanduser().resolve() if args.content else site / "notes" / "content.json"
    content = {}
    if content_path.is_file():
        try:
            content = json.loads(content_path.read_text(encoding="utf-8-sig"))
        except ValueError as exc:
            out(f"The content file {content_path} is not valid JSON ({exc}). Fix it and run this again; nothing was made.")
            return 2
        if not isinstance(content, dict):
            out(f"The content file {content_path} must hold one JSON object. Nothing was made.")
            return 2
    elif args.content:
        out(f"There is no content file at {content_path}. Nothing was made.")
        return 2

    business, _how = find_business(site.parent)
    facts = read_facts(business) if business else {}
    from_facts, differs = [], []
    for field in ("name", "phone", "email", "address", "hours"):
        fact, given = (facts.get(field) or "").strip(), getattr(args, field).strip()
        if fact:
            if given and given != fact:
                differs.append(f"{field}: you gave \"{given}\", brain/facts.md says \"{fact}\"")
            setattr(args, field, fact)
            from_facts.append(field)
        elif not given and isinstance(content.get(field), str):
            setattr(args, field, content[field].strip())
    if not args.name.strip():
        out("There is no business name: give --name, or add the name to brain/facts.md first.")
        return 2

    old_info = load_json(site / "site.json", {}) or {}
    busy = site.exists() and any(not p.name.startswith(".") and not (p.name == "notes" and p.is_dir()) for p in site.iterdir())
    if busy and not args.rebuild:
        out(f"{site} already has files in it, so I did not touch it. Pick an empty folder or a new name, "
            "or, if this is already your site, carry on working in it (--rebuild writes the pages again from the content file).")
        return 2
    if args.rebuild and not (site / "site.json").is_file():
        out(f"{site} was not made by this script (there is no site.json), so --rebuild touched nothing.")
        return 2
    if not TEMPLATES.is_dir():
        out("The templates folder that comes with this skill is missing. Set the skill up again from the file.")
        return 1

    # A look the owner picked later with looks.py set (kept in site.json) wins over the content file's first guess.
    look = args.look or (old_info.get("look") if args.rebuild else "") or content.get("look") or "clean"
    if look not in looks.LOOKS:
        out(f"\"{look}\" is not one of the looks ({', '.join(looks.ORDER)}). Nothing was made.")
        return 2
    brand = args.brand or (old_info.get("brand_color") if args.rebuild else "") or content.get("brand_color") or ""
    try:
        colors = looks.palette(look, brand)
    except ValueError as exc:
        out(f"{exc} Give the brand color as # and six letters or numbers, like #1f6f5c. Nothing was made.")
        return 2

    want = content.get("pages") if isinstance(content.get("pages"), list) else ["services", "about"]
    pages = [{"file": "index.html", "nav": "Home"}]
    if "services" in want:
        pages.append({"file": "services.html", "nav": "Services"})
    if "about" in want:
        pages.append({"file": "about.html", "nav": "About"})
    blog = args.blog or bool(old_info.get("blog_folder"))
    if blog:
        pages.append({"file": "blog/index.html", "nav": "Blog"})
    pages.append({"file": "contact.html", "nav": "Contact"})

    keep_posts = ""
    if args.rebuild:
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup = site / "drafts" / f"before-rebuild-{stamp}"
        for rel in MADE:
            if (site / rel).is_file():
                (backup / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(site / rel, backup / rel)
        listing = site / "blog" / "index.html"
        if listing.is_file():
            m = re.search(r'<ul class="post-list">(.*?)</ul>', listing.read_text(encoding="utf-8"), re.S)
            keep_posts = m.group(1) if m and "<li" in m.group(1) else ""
        out(f"Copied the pages being replaced into {backup}")

    for sub in ("images", "drafts", "notes"):
        (site / sub).mkdir(parents=True, exist_ok=True)
    (site / ".site").mkdir(exist_ok=True)

    info = {"name": args.name.strip(), "phone": args.phone.strip(), "email": args.email.strip(),
            "address": args.address.strip(), "hours": args.hours.strip()}
    b = Builder(site, info, content, pages, colors)
    b.home()
    if "services" in want:
        b.services_page()
    if "about" in want:
        b.about_page()
    b.contact_page()
    if blog:
        b.blog_index(keep_posts)
    b.not_found()
    (site / "style.css").write_text(looks.render_css(look, brand), encoding="utf-8", newline="\n")
    (site / "favicon.svg").write_text(looks.favicon_svg(info["name"], colors, look), encoding="utf-8", newline="\n")
    if not (site / "robots.txt").is_file():
        (site / "robots.txt").write_text((TEMPLATES / "robots.txt").read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    record = {**old_info, **info, "pages": pages, "blog_folder": "blog" if blog else "", "look": look, "brand_color": brand,
              "facts_from": "brain/facts.md" if from_facts else ""}
    for key, default in (("domain", ""), ("cloudflare_project", ""), ("live_url", "")):
        record.setdefault(key, default)
    record.setdefault("started", date.today().isoformat())
    save_json(site / "site.json", record)

    out(("Wrote the pages again in" if args.rebuild else "Made the site folder:") + f" {site}")
    out(f"Look: {looks.LOOKS[look]['label']}, brand color {brand or looks.LOOKS[look]['default_brand'] + ' (the look default)'}. "
        "Every text color passes 4.5 to 1.")
    if content:
        out(f"Words from the content file: {content_path}")
    else:
        out("There was no content file, so every line of words is an [ASK OWNER: ...] blank. Write notes/content.json "
            "from the interview and brain/facts.md (references/content-file.md), then run this again with --rebuild.")
    if facts:
        out("From brain/facts.md: " + (", ".join(from_facts) if from_facts else "nothing yet, it has none of the five") + ".")
        for line in differs:
            out(f"Not used, because it differs from the facts file: {line}. Ask the owner which is right. If theirs is, "
                "add it to brain/facts.md on their yes and change site.json and the pages to match.")
    elif business:
        out("brain/facts.md is not there, so these came from what you gave and the old site.")
    out("Pages: " + ", ".join(p["file"] for p in pages) + ", plus 404.html, style.css, favicon.svg and robots.txt.")
    out("Folders: images/ for photos, drafts/ and notes/ which never go online" + (", blog/ for posts" if blog else "") + ".")
    blanks = sum(f.read_text(encoding="utf-8").count("[ASK OWNER") for f in site.rglob("*.html")
                 if "drafts" not in f.relative_to(site).parts)
    out(f"{blanks} blanks marked [ASK OWNER: ...] are waiting for real facts. Nothing can go online until they are filled. "
        "Ask the owner about each one; remove one only on their word, never on a guess.")
    out("Next: shot.py <site folder> --brand-images, then read every screenshot against the checklist in "
        "references/design-bar.md before the owner sees anything.")
    interview = site / "notes" / "interview.md"
    if interview.is_file():
        out(f"Kept the interview answers saved earlier: {interview}")
    else:
        out("Every fact on these pages came from the old site or the owner. Show them the list of facts you used before anything goes online.")
    return 0


if __name__ == "__main__":
    run_main(main)
