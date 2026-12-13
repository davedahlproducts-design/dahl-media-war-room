#!/usr/bin/env python3
"""carry.py: carry the rest of the old site's pages into the rebuilt site, in its design. Standard library only.

    python carry.py plan  --crawl web-work/crawl.json --out web-work/rebuild-plan.json
    python carry.py build --crawl web-work/crawl.json --plan web-work/rebuild-plan.json --site web-work/rebuilt

new_site.py builds the home, services, about and contact pages from the content file. Every other
page on the old site is carried over by this script: its own words, headings, lists and tables,
taken from the copy of the page the crawl kept, without the menu, footer, scripts and old layout
code, and written into a page in the rebuilt design with one main heading, a title and a summary.

`plan` writes a starting plan: one row per old page, saying where it goes ("index.html",
"services.html", "about.html", "contact.html", a new file name, or "skip") and its new title,
summary and main heading. Claude reads the old pages and fills in the titles and summaries before
`build`, from the page's own words; anything not filled stays an [ASK OWNER: ...] blank, and
check.py will not let a page with a blank go online. Words are never invented here: a carried
page holds only what the old page said.

`build` gives the four main pages the titles and summaries in the plan, writes each carried page, adds a "More" section linking them on the home page so none is
left without a link, keeps a map of old address to new file in notes/page-map.json, and writes
_redirects so old addresses that changed send people and Google to the new page (Cloudflare Pages
and Netlify read that file; other hosts need the same list set up their own way).
"""
from __future__ import annotations

import argparse
import html
import html.parser
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import die, load_json, page_key, run_main, save_json  # noqa: E402

STANDARD = {"index.html", "services.html", "about.html", "contact.html"}
DROP = {"script", "style", "noscript", "template", "svg", "nav", "header", "footer", "form", "iframe", "object", "embed",
        "select", "button", "aside", "marquee", "head", "title"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "dd", "dt", "blockquote", "figcaption"}


class Blocks(html.parser.HTMLParser):
    """The page's words as blocks: headings, paragraphs, list items and table rows, in reading order."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self._drop, self._buf, self._kind, self._links = [], 0, [], "", 0
        self._row, self._in_table, self._list = None, 0, None
        self.main_seen, self._in_main = False, 0

    def flush(self):
        text = " ".join("".join(self._buf).split())
        if text and self._kind:
            self.blocks.append({"kind": self._kind, "text": text, "link_chars": self._links, "main": bool(self._in_main)})
        self._buf, self._kind, self._links = [], "", 0

    def handle_starttag(self, tag, attrs):
        if tag in ("main", "article"):
            self.main_seen = True
            self._in_main += 1
        if tag in DROP:
            self._drop += 1
            return
        if self._drop:
            return
        if tag == "br" and self._kind:
            self._buf.append(" ")
        if tag == "tr":
            self._row = []
        if tag in BLOCK or (tag == "div" and not self._kind) or tag == "font" and not self._kind:
            if self._row is not None and tag in ("td", "th"):
                self.flush()
                self._kind = "cell"
                return
            self.flush()
            self._kind = {"h1": "h1", "h2": "h2", "h3": "h3", "h4": "h3", "li": "li", "dt": "h3", "blockquote": "p"}.get(tag, "p")
        if tag == "a":
            self._links_start = sum(map(len, self._buf))

    def handle_startendtag(self, tag, attrs):
        if tag == "br" and self._kind:
            self._buf.append(" ")

    def handle_endtag(self, tag):
        if tag in ("main", "article"):
            self._in_main = max(0, self._in_main - 1)
        if tag in DROP:
            self._drop = max(0, self._drop - 1)
            return
        if self._drop:
            return
        if tag == "a" and hasattr(self, "_links_start"):
            self._links += max(0, sum(map(len, self._buf)) - self._links_start)
        if tag in ("td", "th") and self._row is not None:
            text = " ".join("".join(self._buf).split())
            self._row.append(text)
            self._buf, self._kind, self._links = [], "", 0
            return
        if tag == "tr" and self._row is not None:
            cells = [c for c in self._row if c]
            if cells:
                self.blocks.append({"kind": "row", "cells": cells, "text": " | ".join(cells), "link_chars": 0, "main": bool(self._in_main)})
            self._row = None
            return
        if tag in BLOCK or tag in ("div", "font", "body", "center", "table"):
            self.flush()

    def handle_data(self, data):
        if self._drop:
            return
        if not self._kind and data.strip():
            self._kind = "p"
        self._buf.append(data)


def read_blocks(path: Path) -> list:
    parser = Blocks()
    try:
        parser.feed(path.read_text(encoding="utf-8", errors="replace"))
        parser.close()
        parser.flush()
    except Exception:
        return []
    blocks = parser.blocks
    if parser.main_seen and any(b["main"] for b in blocks):
        blocks = [b for b in blocks if b["main"]]
    return blocks


def boilerplate(all_blocks: dict) -> set:
    """Text that repeats on half the pages or more is the old menu or footer, not the page's own words."""
    count = {}
    for blocks in all_blocks.values():
        for text in {b["text"] for b in blocks}:
            count[text] = count.get(text, 0) + 1
    need = max(2, (len(all_blocks) + 1) // 2)
    return {t for t, n in count.items() if n >= need}


def own_blocks(blocks: list, common: set) -> list:
    keep = []
    for b in blocks:
        text = b["text"]
        if text in common:
            continue
        if b["kind"] != "row" and len(text) > 0 and b["link_chars"] / max(1, len(text)) > 0.6 and len(text) < 120:
            continue  # a line that is nearly all links is navigation
        if re.fullmatch(r"(copyright|©).*", text, re.I):
            continue
        keep.append(b)
    return keep


def slug_for(url: str) -> str:
    path = urlsplit(url).path.strip("/")
    if not path:
        return "index.html"
    name = re.sub(r"\.(html?|php|aspx?|jsp)$", "", path, flags=re.I)
    name = re.sub(r"[^a-z0-9/]+", "-", name.lower()).strip("-/")
    name = name.replace("/", "-")[:70] or "page"
    return name + ".html"


def guess_target(url: str) -> str:
    path = urlsplit(url).path.lower()
    if path in ("", "/", "/index.html", "/index.htm", "/index.php", "/home", "/home.html"):
        return "index.html"
    for word, target in (("service", "services.html"), ("about", "about.html"), ("contact", "contact.html")):
        if re.search(rf"(^|/){word}", path):
            return target
    return slug_for(url)


def code_file(crawl_path: Path, page: dict):
    rel = page.get("code_file")
    if not rel:
        return None
    f = crawl_path.resolve().parent / "code" / rel
    return f if f.is_file() else None


def cmd_plan(args) -> int:
    crawl_path = Path(args.crawl)
    crawl = load_json(crawl_path, "site read")
    rows, seen = [], set()
    for p in crawl.get("pages", []):
        if p.get("status") != 200 or p.get("redirect_chain") or "html" not in (p.get("content_type") or "html"):
            continue
        key = page_key(p["url"])
        if p["url"].endswith("/index.html") and page_key(p["url"][: -len("index.html")]) in seen:
            continue
        seen.add(key)
        target = guess_target(p["url"])
        title = (p.get("title") or "").strip()
        rows.append({"old": p["url"], "goes_to": target, "title": title if len(title) >= 15 else "",
                     "description": (p.get("description") or "").strip() if len((p.get("description") or "").strip()) >= 50 else "",
                     "h1": (p.get("h1s") or [""])[0], "was_hidden_from_google": bool(p.get("noindex")),
                     "words": p.get("word_count", 0), "old_title": title})
    save_json(args.out, {"pages": rows, "how": "goes_to: index.html, services.html, about.html, contact.html, a new file name, or skip. "
                         "Fill title (under 60 characters: what the page offers, the business, the place), description (about 150 "
                         "characters) and h1 from each page's own words. A blank stays a blank until the owner answers."})
    carried = [r for r in rows if r["goes_to"] not in STANDARD]
    print(f"Planned {len(rows)} pages: {len(rows) - len(carried)} go into the four main pages, {len(carried)} are carried over as their own pages.")
    hidden = [r["old"] for r in rows if r["was_hidden_from_google"]]
    if hidden:
        print("Hidden from Google on the old site (ask the owner if that was on purpose): " + ", ".join(hidden))
    print(f"Saved to {args.out}. Fill in the titles, summaries and headings from each page's words before build.")
    return 0


def page_main(row: dict, blocks: list, name: str, cta: str) -> str:
    esc = lambda t: html.escape(str(t), quote=True)  # noqa: E731
    h1 = row.get("h1") or ""
    body_blocks = list(blocks)
    if body_blocks and body_blocks[0]["kind"] == "h1":
        h1 = h1 or body_blocks[0]["text"]
        body_blocks = body_blocks[1:]
    body_blocks = [b for b in body_blocks if not (b["kind"] == "h1" and b["text"] == h1)]
    h1_html = esc(h1) if h1 else "[ASK OWNER: the main heading for this page]"
    lead = ""
    if body_blocks and body_blocks[0]["kind"] == "p" and len(body_blocks[0]["text"]) < 260:
        lead = body_blocks.pop(0)["text"]
    out, list_open, table_rows = [], False, []

    def close_list():
        nonlocal list_open
        if list_open:
            out.append("          </ul>")
            list_open = False

    def close_table():
        if table_rows:
            head, *rest = table_rows
            out.append('          <div class="table-wrap"><table>')
            out.append("            <thead><tr>" + "".join(f"<th>{esc(c)}</th>" for c in head) + "</tr></thead>")
            out.append("            <tbody>")
            for r in rest:
                out.append("              <tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>")
            out.append("            </tbody>")
            out.append("          </table></div>")
            table_rows.clear()

    for b in body_blocks:
        if b["kind"] != "li":
            close_list()
        if b["kind"] != "row":
            close_table()
        if b["kind"] in ("h1", "h2"):
            out.append(f"          <h2>{esc(b['text'])}</h2>")
        elif b["kind"] == "h3":
            out.append(f"          <h3>{esc(b['text'])}</h3>")
        elif b["kind"] == "li":
            if not list_open:
                out.append('          <ul class="plain-list">')
                list_open = True
            out.append(f"            <li>{esc(b['text'])}</li>")
        elif b["kind"] == "row":
            table_rows.append(b["cells"])
        else:
            out.append(f"          <p>{esc(b['text'])}</p>")
    close_list()
    close_table()
    if not out:
        out.append("          <p>[ASK OWNER: what this page should say]</p>")
    return (f'    <section class="page-hero">\n      <div class="wrap">\n        <p class="eyebrow">{esc(name)}</p>\n'
            f"        <h1>{h1_html}</h1>\n" + (f'        <p class="lead">{esc(lead)}</p>\n' if lead else "")
            + "      </div>\n    </section>\n"
            + '    <section class="section">\n      <div class="wrap">\n        <div class="prose">\n' + "\n".join(out)
            + "\n        </div>\n      </div>\n    </section>\n" + cta)


EXTRA_CSS = """
/* Carried pages: the old site's own words, set in this design. Added by carry.py. */
.prose { max-width: 44rem; }
.prose h2 { margin-top: var(--space-6, 2rem); }
.prose h3 { margin-top: var(--space-5, 1.5rem); }
.plain-list { margin: 0 0 var(--space-4, 1rem); padding-left: 1.25rem; }
.plain-list li { margin-bottom: .4rem; }
.table-wrap { overflow-x: auto; margin: 0 0 var(--space-5, 1.5rem); }
.table-wrap table { width: 100%; border-collapse: collapse; font-size: 1rem; }
.table-wrap th, .table-wrap td { text-align: left; padding: .7rem .8rem; border-bottom: 1px solid var(--line); vertical-align: top; }
.table-wrap th { font-weight: 600; }
.more-links .cards { margin-top: 0; }
"""


def set_meta(path: Path, title: str, desc: str) -> None:
    """Give one of the four main pages its own title and summary, from the plan."""
    text = path.read_text(encoding="utf-8")
    if title:
        t = html.escape(title, quote=True)
        text = re.sub(r"<title>.*?</title>", lambda m: f"<title>{t}</title>", text, count=1, flags=re.S)
        text = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{t}">', text, count=1)
    if desc:
        d = html.escape(desc, quote=True)
        text = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{d}">', text, count=1)
        text = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{d}">', text, count=1)
    path.write_text(text, encoding="utf-8", newline="\n")


def cmd_build(args) -> int:
    crawl_path = Path(args.crawl)
    crawl = load_json(crawl_path, "site read")
    plan = load_json(args.plan, "rebuild plan")
    site = Path(args.site).expanduser().resolve()
    if not (site / "site.json").is_file():
        die(f"{site} has no site.json, so the main pages are not built yet. Run new_site.py first, then this.")
    from sitebuild import Builder, TEMPLATES  # noqa: F401
    import looks
    info = load_json(site / "site.json", "site record")
    content = {}
    cpath = site / "notes" / "content.json"
    if cpath.is_file():
        content = json.loads(cpath.read_text(encoding="utf-8-sig"))
    colors = looks.palette(info.get("look") or "clean", info.get("brand_color") or "")
    facts = {k: info.get(k, "") for k in ("name", "phone", "email", "address", "hours")}
    b = Builder(site, facts, content, info.get("pages") or [], colors)
    by_url = {p["url"]: p for p in crawl.get("pages", [])}
    all_blocks = {}
    for p in crawl.get("pages", []):
        f = code_file(crawl_path, p)
        if f and p.get("status") == 200:
            all_blocks[p["url"]] = read_blocks(f)
    common = boilerplate(all_blocks)
    page_map, redirects, carried, retitled = {}, [], [], []
    for row in plan.get("pages", []):
        target = (row.get("goes_to") or "").strip()
        old = row.get("old", "")
        if not target or target == "skip":
            page_map[old] = "skip"
            continue
        if "/" in target or not re.fullmatch(r"[a-z0-9][a-z0-9-]*\.html", target):
            print(f"Skipped {old}: '{target}' is not a plain page file name like gutter-cleaning.html.")
            continue
        page_map[old] = target
        old_path = urlsplit(old).path or "/"
        new_path = "/" if target == "index.html" else "/" + target[:-5]
        if old_path not in (new_path, new_path + ".html", "/" + target) and not (target == "index.html" and old_path in ("/", "/index.html")):
            redirects.append((old_path, new_path))
        if target in STANDARD:
            if (row.get("title") or row.get("description")) and (site / target).is_file():
                set_meta(site / target, row.get("title") or "", row.get("description") or "")
                retitled.append(target)
            continue
        blocks = own_blocks(all_blocks.get(old, []), common)
        title = row.get("title") or "[ASK OWNER: this page's title, under 60 characters]"
        desc = row.get("description") or "[ASK OWNER: one or two sentences on this page, about 150 characters]"
        main = page_main(row, blocks, facts["name"], b.cta(""))
        b.page(target, html.escape(title, quote=True), html.escape(desc, quote=True), main)
        carried.append({"file": target, "title": row.get("title") or row.get("h1") or target, "old": old, "blocks": len(blocks)})
    css = site / "style.css"
    text = css.read_text(encoding="utf-8")
    if "Added by carry.py" not in text:
        css.write_text(text.rstrip("\n") + "\n" + EXTRA_CSS, encoding="utf-8", newline="\n")
    if carried:
        index = site / "index.html"
        page = index.read_text(encoding="utf-8")
        cards = "\n".join(f'          <li class="card"><h3><a href="{html.escape(c["file"])}">{html.escape(c["title"])}</a></h3></li>' for c in carried)
        n = min(3, max(1, len(carried)))
        section = (f'    <section class="section more-links" id="more">\n      <div class="wrap">\n        <div class="section-head">\n'
                   f'          <h2>More From {html.escape(facts["name"])}</h2>\n        </div>\n        <ul class="cards cards-{n}">\n{cards}\n        </ul>\n'
                   f"      </div>\n    </section>\n")
        page = re.sub(r'\n    <section class="section more-links" id="more">.*?</section>\n', "\n", page, flags=re.S)
        marker = page.rfind('    <section class="cta')
        page = page[:marker] + section + page[marker:] if marker > 0 else page.replace("  </main>", section + "  </main>")
        index.write_text(page, encoding="utf-8", newline="\n")
    lines = [f"{old} {new} 301" for old, new in dict(redirects).items()]
    if lines:
        (site / "_redirects").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    save_json(site / "notes" / "page-map.json", {"map": page_map, "redirects": [{"from": a, "to": c} for a, c in redirects]})
    print(f"Carried {len(carried)} pages into {site}: " + ", ".join(c["file"] for c in carried))
    if retitled:
        print("Gave their own title and summary from the plan: " + ", ".join(retitled))
    thin = [c["file"] for c in carried if c["blocks"] < 2]
    if thin:
        print("Almost nothing to carry on: " + ", ".join(thin) + ". Ask the owner what these pages should say, or skip them.")
    if lines:
        print(f"Wrote _redirects with {len(lines)} old addresses that now point to their new pages.")
    print("Next: check.py, then shot.py, and read every screenshot before anyone sees it.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Carry the old site's other pages into the rebuilt site.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    one = sub.add_parser("plan")
    one.add_argument("--crawl", required=True)
    one.add_argument("--out", default="web-work/rebuild-plan.json")
    two = sub.add_parser("build")
    two.add_argument("--crawl", required=True)
    two.add_argument("--plan", required=True)
    two.add_argument("--site", required=True)
    args = ap.parse_args()
    return cmd_plan(args) if args.cmd == "plan" else cmd_build(args)


if __name__ == "__main__":
    run_main(main)
