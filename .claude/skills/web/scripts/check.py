#!/usr/bin/env python3
"""check.py: check every page in the site folder before it goes online. Standard library only.

    python check.py <folder> [--base https://yourbusiness.com] [--json]

Must fix (nothing can be published until fixed): [ASK OWNER: ...] blanks, leftover {{...}}
template marks, a link to a page or file that is not there, a missing picture, a page with
no title, no 404.html, a file over Cloudflare's 25 MiB limit, more than 20,000 files.
Layout, must fix: no mobile setting (meta viewport), a fixed width wider than a phone (390
pixels) in the stylesheet outside a wide-screen rule or in a style attribute, a bare page (a
heading and a line or two, nothing else), a stylesheet without the design tokens, and a token
text color below 4.5 to 1 against its background.
Should fix: no description, a picture with no alt text or no width and height, no heading or
more than one main heading, headings that skip a level, a link starting with / (it breaks the
preview on this computer), a page not using style.css, a menu that differs from the home page's,
no working site icon or share picture, a home page with no main action button or no service
cards, no footer, a heavy stylesheet or picture.
Good to know: forms (a form needs an outside service to receive answers), outside scripts,
pages nothing links to, more than 1,000 files (the most Cloudflare's drag and drop takes).

With brain/facts.md in the business folder (found from the site folder up to 3 levels, then the
saved pointer): a price on a page that is not in facts.md must be fixed; a name, phone or email in
site.json that differs from facts.md, and a guarantee or warranty when facts.md lists none,
should be fixed.

With a web address (from --base or "domain" in site.json) it also writes sitemap.xml and
adds the Sitemap line to robots.txt. Exit 0 when nothing must be fixed, 2 when something must.
"""
from __future__ import annotations

import argparse
import json
import posixpath
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sitekit import PRICE_RX, find_business, norm_price, out, publishable, read_facts, run_main, site_facts, site_root  # noqa: E402

PROMISE_RX = re.compile(r"\b(guarantee[ds]?|warrant(?:y|ies|ied))\b", re.I)

# The only two things to tell the owner about what this check covers. SKILL.md carries the same two sentences.
SAY_NO_FACTS = ("Without a facts file, the site's check catches only blanks and page faults, like a broken link or a "
                "missing picture. It does not check prices, claims or promises.")
SAY_FACTS = ("With your facts file, the site's check also stops a price that is not in it, and flags guarantee or warranty "
             "words it does not list and a name, phone or email that differs from it. It checks nothing else.")


def facts_check(site: Path, pages_text: dict, must: list, should: list, notes: list) -> None:
    """Hold the pages to brain/facts.md: no price that is not in it, no basics that differ from it."""
    business, _how = find_business(site)
    facts = read_facts(business) if business else {}
    if not facts:
        notes.append("There is no brain/facts.md, so prices and promises were not checked against it: this check "
                     "covered only blanks and page faults, and no price, claim or promise. Do not tell the owner it catches "
                     "made-up claims. Tell the owner only this: \""
                     + SAY_NO_FACTS + "\"")
        return
    notes.append("Prices, guarantee words, and the name, phone and email were checked against brain/facts.md. Tell the "
                 "owner only this, never more: \"" + SAY_FACTS + "\"")
    allowed = facts.get("prices", set())
    for rel, text in sorted(pages_text.items()):
        for price in sorted({norm_price(p) for p in PRICE_RX.findall(text)}):
            if price not in allowed:
                must.append(f"{rel}: shows the price {price}, which is not in brain/facts.md. Ask the owner; add it to "
                            "facts.md on their yes, or take it off the page.")
    guarantees = " ".join(facts.get("sections", {}).get("Guarantees And Policies", []))
    if not PROMISE_RX.search(guarantees):
        for rel, text in sorted(pages_text.items()):
            m = PROMISE_RX.search(text)
            if m:
                should.append(f"{rel}: says \"{m.group(0)}\", but brain/facts.md lists no guarantee or warranty. "
                              "Make sure it is a promise the owner makes, and add it to facts.md, or take it out.")
    info = site_facts(site)
    for field in ("name", "phone", "email"):
        fact, here = (facts.get(field) or "").strip(), str(info.get(field) or "").strip()
        same = (re.sub(r"\D", "", fact) == re.sub(r"\D", "", here)) if field == "phone" else fact.lower() == here.lower()
        if fact and here and not same:
            should.append(f"site.json: the {field} is \"{here}\" but brain/facts.md says \"{fact}\". Ask the owner which is right, "
                          "and change the other to match, on every page that shows it.")

def strip_wide_media(css: str) -> str:
    """The stylesheet without its @media blocks that apply only to wide screens (min-width), where wide sizes are fine."""
    out, i = [], 0
    for m in re.finditer(r"@media[^{]*\{", css):
        if m.start() < i:
            continue
        if "min-width" not in m.group(0) or "max-width" in m.group(0):
            continue
        depth, j = 1, m.end()
        while j < len(css) and depth:
            depth += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        out.append(css[i:m.start()])
        i = j
    out.append(css[i:])
    return "".join(out)


def layout_page(rel: str, p: "Page", raw: str, fileset: set, must: list, should: list) -> None:
    """What code can tell about a page's layout. The look itself is judged from the screenshots."""
    if p.inline_widths:
        must.append(f"{rel}: has a fixed width wider than a phone ({p.inline_widths[0]}), so phones scroll sideways. "
                    "Use max-width or the stylesheet's layout instead.")
    listing = "POSTS START" in raw
    if rel != "404.html" and not listing:
        c = p.in_main if p.had_main else p.in_body
        body = c.get("p", 0) + c.get("li", 0) + c.get("img", 0) + c.get("figure", 0) + c.get("blockquote", 0) + c.get("details", 0) + c.get("table", 0) + c.get("dl", 0)
        if c.get("h2", 0) + c.get("h3", 0) == 0 and body <= 2:
            must.append(f"{rel}: is a bare page, a heading and a line or two with nothing else. Build it from the parts in "
                        "references/design-bar.md (or run new_site.py --rebuild with the content file) and check the screenshots.")
    prev = 0
    for level in p.headings:
        if prev and level > prev + 1:
            should.append(f"{rel}: its headings skip a level (h{prev} then h{level}). Keep them in order for screen readers.")
            break
        prev = level
    if rel != "404.html":
        icon_ok = any(h and (local_target(rel, h) is None or resolve(local_target(rel, h), fileset)) for h in p.icons)
        if not p.icons or not icon_ok:
            should.append(f"{rel}: has no working site icon (favicon.svg). new_site.py makes one; link it in the head.")
        if p.og_image is None:
            should.append(f"{rel}: has no share picture (og:image), the picture shown when someone shares the link.")
        else:
            t = local_target(rel, p.og_image)
            if t is not None and resolve(t, fileset) is None:
                should.append(f"{rel}: its share picture {p.og_image} is not there yet. Run shot.py <site folder> --brand-images.")
    if rel == "index.html":
        if not p.buttons:
            should.append("index.html: has no main action button (call, text or book) on the home page. See references/design-bar.md.")
        if p.cards < 2:
            should.append("index.html: shows no services as cards. A home page lists what they do: see references/design-bar.md.")
    if not p.footer and rel != "404.html":
        should.append(f"{rel}: has no footer.")


def layout_site(site: Path, fileset: set, pages: dict, must: list, should: list) -> None:
    """The stylesheet: the design tokens, text contrast, widths wider than a phone, and its size."""
    import looks
    if "style.css" not in fileset:
        must.append("There is no style.css. Run looks.py set <site folder> <clean|warm|bold> to write it.")
        return
    css = (site / "style.css").read_text(encoding="utf-8", errors="replace")
    tokens = looks.css_tokens(css)
    missing = [t for t in looks.TOKENS if t not in tokens]
    if missing:
        must.append(f"style.css does not define the design tokens ({', '.join(missing[:6])}{' and more' if len(missing) > 6 else ''}), "
                    "so it is not one of the kit's looks. Run looks.py set <site folder> <clean|warm|bold> to write it again.")
    else:
        for fg, bg in looks.PAIRS:
            a, b = tokens.get(fg, ""), tokens.get(bg, "")
            if re.fullmatch(r"#[0-9a-fA-F]{6}", a) and re.fullmatch(r"#[0-9a-fA-F]{6}", b):
                r = looks.contrast(a, b)
                if r < 4.5:
                    must.append(f"style.css: {fg} ({a}) on {bg} ({b}) is {r:.2f} to 1, below the 4.5 to 1 that text needs. "
                                "Pick another brand color or run looks.py set again, which fixes it.")
    plain = re.sub(r"/\*.*?\*/", "", strip_wide_media(css), flags=re.S)
    for m in re.finditer(r"(?<![\w-])((?:min-)?width)\s*:\s*(\d+(?:\.\d+)?)px", plain):
        if float(m.group(2)) > 390:
            must.append(f"style.css: sets {m.group(1)}: {m.group(2)}px outside a wide-screen rule, wider than a phone, so phones "
                        "scroll sideways. Use max-width, or put it inside @media (min-width: ...).")
            break
    size = (site / "style.css").stat().st_size
    if size > 80 * 1024:
        should.append(f"style.css is {size // 1024} KB. Keep it under 80 KB so pages load fast.")
    for rel in fileset:
        if rel.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and (site / rel).stat().st_size > 600 * 1024:
            should.append(f"{rel} is {(site / rel).stat().st_size // 1024} KB, heavy for a phone. Run images.py add on the original.")
    base = (site_facts(site).get("domain") or "").strip()
    if base:
        for rel, p in pages.items():
            if p.og_image and not p.og_image.startswith("http"):
                should.append(f"{rel}: the share picture is \"{p.og_image}\". With a web address, make it the full address, "
                              f"https://{base.replace('https://', '').rstrip('/')}/images/social.png, so shared links show it.")
                break


MAX_FILE = 25 * 1024 * 1024
MAX_FILES = 20000
DRAG_DROP_FILES = 1000


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.in_title = False
        self.description = None
        self.viewport = False
        self.styles = []
        self.h1 = 0
        self.links = []
        self.images = []
        self.forms = 0
        self.scripts = []
        self.nav_depth = 0
        self.nav_done = False
        self.nav_links = []
        self.text = []
        self.headings = []
        self.icons = []
        self.og_image = None
        self.inline_widths = []
        self.main_depth = 0
        self.had_main = False
        self.in_main = {}
        self.in_body = {}
        self.buttons = []
        self.cards = 0
        self.footer = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        classes = a.get("class", "").split()
        if tag == "main":
            self.main_depth += 1
            self.had_main = True
        elif tag in ("p", "li", "img", "figure", "blockquote", "details", "h2", "h3", "table", "dl"):
            self.in_body[tag] = self.in_body.get(tag, 0) + 1
            if self.main_depth:
                self.in_main[tag] = self.in_main.get(tag, 0) + 1
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        m = re.search(r"(?<![\w-])(?:min-)?width\s*:\s*(\d+(?:\.\d+)?)px", a.get("style", ""))
        if m and float(m.group(1)) > 390:
            self.inline_widths.append(f"<{tag} style=\"{a['style'][:60]}\">")
        if tag == "footer":
            self.footer = True
        if "card" in classes:
            self.cards += 1
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            if a.get("name", "").lower() == "description":
                self.description = a.get("content", "")
            if a.get("name", "").lower() == "viewport":
                self.viewport = True
            if a.get("property", "").lower() == "og:image":
                self.og_image = a.get("content", "")
        elif tag == "link" and "stylesheet" in a.get("rel", "").lower():
            self.styles.append(a.get("href", ""))
        elif tag == "link" and "icon" in a.get("rel", "").lower():
            self.icons.append(a.get("href", ""))
        elif tag == "h1":
            self.h1 += 1
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
            if "button" in classes:
                self.buttons.append(a["href"])
            if self.nav_depth and not self.nav_done:
                self.nav_links.append(a["href"])
        elif tag == "img":
            self.images.append((a.get("src", ""), "alt" in a, a.get("alt", ""), bool(a.get("width")) and bool(a.get("height"))))
        elif tag == "form":
            self.forms += 1
        elif tag == "script" and a.get("src"):
            self.scripts.append(a["src"])
        elif tag == "nav" and not self.nav_done:
            self.nav_depth += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "main" and self.main_depth:
            self.main_depth -= 1
        elif tag == "nav" and self.nav_depth:
            self.nav_depth -= 1
            if not self.nav_depth:
                self.nav_done = True

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        self.text.append(data)


def local_target(page_rel: str, href: str):
    """The site file a link points at, or None for outside links, email, phone and anchors."""
    href = href.strip()
    if not href or href.startswith("#"):
        return None
    parts = urlsplit(href)
    if parts.scheme or parts.netloc or href.startswith("//"):
        return None
    path = unquote(parts.path)
    if not path:
        return None
    if path.startswith("/"):
        target = path.lstrip("/")
    else:
        target = posixpath.normpath(posixpath.join(posixpath.dirname(page_rel), path))
    if target in ("", "."):
        target = "index.html"
    if target.endswith("/"):
        target += "index.html"
    return target


def resolve(target: str, files: set):
    """Match the way the host serves files: exact, folder index, or a page without .html."""
    if target.startswith(".."):
        return None
    for candidate in (target, target.rstrip("/") + "/index.html", target + ".html"):
        if candidate in files:
            return candidate
    return None


def check(site: Path, base: str = "") -> dict:
    files = publishable(site)
    fileset = set(files)
    must, should, notes = [], [], []
    pages, pages_text = {}, {}
    if "index.html" not in fileset:
        must.append("There is no index.html, which is the home page.")
    if "404.html" not in fileset:
        must.append("There is no 404.html. Without it, Cloudflare shows the home page for every wrong address.")
    if len(files) > MAX_FILES:
        must.append(f"{len(files)} files is over Cloudflare's free limit of {MAX_FILES:,}.")
    elif len(files) > DRAG_DROP_FILES:
        notes.append(f"{len(files)} files is more than the {DRAG_DROP_FILES:,} that Cloudflare's drag and drop takes, so publish with Claude instead.")
    for rel in files:
        size = (site / rel).stat().st_size
        if size > MAX_FILE:
            must.append(f"{rel} is {size / 1048576:.1f} MiB, over Cloudflare's 25 MiB limit per file. Make it smaller.")
    for rel in files:
        if not rel.lower().endswith((".html", ".htm")):
            continue
        raw = (site / rel).read_text(encoding="utf-8", errors="replace")
        p = Page()
        try:
            p.feed(raw)
        except Exception:
            must.append(f"{rel}: the page could not be read as HTML.")
            continue
        pages[rel] = p
        pages_text[rel] = " ".join(p.text)
        blanks = re.findall(r"\[ASK OWNER:[^\]]*\]", raw)
        for b in blanks:
            must.append(f"{rel}: still has a blank {b}")
        if "{{" in raw:
            must.append(f"{rel}: still has a template mark like {{{{...}}}}.")
        if not p.title.strip():
            must.append(f"{rel}: has no title.")
        is_404 = rel == "404.html"
        for href in p.links:
            target = local_target(rel, href)
            if target is None:
                continue
            if href.strip().startswith("/") and not is_404:
                should.append(f"{rel}: the link {href} starts with /, which breaks the preview on this computer. Use a relative link.")
            if resolve(target, fileset) is None:
                must.append(f"{rel}: links to {href}, which is not in the site.")
        for src, has_alt, alt, sized in p.images:
            target = local_target(rel, src)
            if target is not None and resolve(target, fileset) is None:
                must.append(f"{rel}: shows the picture {src}, which is not in the site.")
            if not has_alt:
                should.append(f"{rel}: the picture {src} has no alt text, which screen readers and Google use.")
            if not sized:
                should.append(f"{rel}: the picture {src} has no width and height, so the page jumps while it loads. "
                              "Add the numbers images.py printed.")
        if p.description is None or not p.description.strip():
            should.append(f"{rel}: has no description, the line Google shows under the title.")
        if not p.viewport:
            must.append(f"{rel}: has no mobile setting (<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">), "
                        "so phones show it shrunk to a tiny desktop page.")
        layout_page(rel, p, raw, fileset, must, should)
        if not p.lang:
            should.append(f"{rel}: the html tag has no lang.")
        if not is_404 and not any((local_target(rel, s) or "").endswith("style.css") for s in p.styles):
            should.append(f"{rel}: does not use style.css.")
        if p.h1 == 0:
            should.append(f"{rel}: has no main heading (h1).")
        elif p.h1 > 1:
            should.append(f"{rel}: has {p.h1} main headings (h1). One is best.")
        if p.forms:
            notes.append(f"{rel}: has a form. A plain site cannot receive form answers by itself; it needs an outside service, or use a phone and email link instead.")
        for src in p.scripts:
            if urlsplit(src).netloc:
                notes.append(f"{rel}: loads a script from {urlsplit(src).netloc}. Make sure the owner wants that service on the site.")

    home = pages.get("index.html")
    if home is not None:
        def nav_set(rel, pg):
            found = set()
            for href in pg.nav_links:
                t = local_target(rel, href)
                if t is not None:
                    found.add(resolve(t, fileset) or t)
            return found
        home_nav = nav_set("index.html", home)
        for rel, pg in pages.items():
            if rel in ("index.html", "404.html") or not pg.nav_links:
                continue
            diff = home_nav ^ nav_set(rel, pg)
            if diff:
                should.append(f"{rel}: its menu differs from the home page's menu ({', '.join(sorted(diff))}).")
        linked = set()
        for rel, pg in pages.items():
            for href in pg.links:
                t = local_target(rel, href)
                hit = resolve(t, fileset) if t else None
                if hit and hit != rel:
                    linked.add(hit)
        for rel in pages:
            if rel not in ("index.html", "404.html") and rel not in linked:
                notes.append(f"{rel}: no other page links to it, so visitors will not find it.")

    if pages:
        layout_site(site, fileset, pages, must, should)
    facts_check(site, pages_text, must, should, notes)
    facts = site_facts(site)
    base = (base or facts.get("domain") or "").strip().rstrip("/")
    wrote = []
    if base:
        if not base.startswith("http"):
            base = "https://" + base
        urls = []
        for rel in sorted(pages):
            if rel == "404.html":
                continue
            if rel == "index.html":
                path = "/"
            elif rel.endswith("/index.html"):
                path = "/" + rel[: -len("index.html")]
            else:
                path = "/" + re.sub(r"\.html?$", "", rel)
            urls.append(base + path)
        body = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        body += "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
        sm = site / "sitemap.xml"
        if not sm.is_file() or sm.read_text(encoding="utf-8") != body:
            sm.write_text(body, encoding="utf-8", newline="\n")
            wrote.append("sitemap.xml")
        robots = site / "robots.txt"
        rtext = robots.read_text(encoding="utf-8") if robots.is_file() else "User-agent: *\nAllow: /\n"
        line = f"Sitemap: {base}/sitemap.xml"
        if line not in rtext:
            rtext = "\n".join(x for x in rtext.splitlines() if not x.lower().startswith("sitemap:")).rstrip("\n") + "\n" + line + "\n"
            robots.write_text(rtext, encoding="utf-8", newline="\n")
            wrote.append("robots.txt")
    return {"site": str(site), "pages": len(pages), "files": len(files), "must_fix": must, "should_fix": should,
            "good_to_know": notes, "wrote": wrote}


def main() -> int:
    ap = argparse.ArgumentParser(description="Check the site folder.")
    ap.add_argument("folder")
    ap.add_argument("--base", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    site = site_root(args.folder)
    result = check(site, args.base)
    if args.json:
        out(json.dumps(result, indent=1))
    else:
        out(f"Checked {result['pages']} pages, {result['files']} files that would go online.")
        for title, key in (("Must fix before publishing", "must_fix"), ("Should fix", "should_fix"), ("Good to know", "good_to_know")):
            if result[key]:
                out(f"{title}:")
                for line in result[key]:
                    out(f"  - {line}")
        if result["wrote"]:
            out("Updated: " + ", ".join(result["wrote"]) + ".")
        out("Nothing must be fixed. It can be published." if not result["must_fix"] else
            f"{len(result['must_fix'])} things must be fixed before this can be published.")
    return 2 if result["must_fix"] else 0


if __name__ == "__main__":
    run_main(main)
