"""sitebuild.py: writes the pages of a new site from the facts and the content file. Standard library only.

Used by new_site.py. Every page shares one frame (head, header, footer) from templates/frame.html.
The words come from notes/content.json (written by Claude from the interview and brain/facts.md,
format in references/content-file.md); anything missing becomes an [ASK OWNER: ...] blank, which
check.py will not let go online. Nothing here invents a fact: a price, a claim or a trust line is
shown only when the content file has it, and the content file takes them only from brain/facts.md.
"""
from __future__ import annotations

import html
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote_plus

from sitekit import image_size

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"

# Simple line icons drawn for this kit (24 by 24, stroked with the text color). No icon font, no library.
ICONS = {
    "phone": '<path d="M6.5 3.5h2.8l1.6 4.4-2.1 1.4a11.5 11.5 0 0 0 5.9 5.9l1.4-2.1 4.4 1.6v2.8a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/>',
    "message": '<path d="M4 5.5h16v10.5H9.5L5 19.5V16H4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    "map": '<path d="M12 21s-6.5-5.8-6.5-11a6.5 6.5 0 0 1 13 0c0 5.2-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "star": '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
    "shield": '<path d="M12 3l7 2.8v5.4c0 4.4-2.9 8-7 9.8-4.1-1.8-7-5.4-7-9.8V5.8z"/><path d="M9 12l2.2 2.2L15.5 10"/>',
    "heart": '<path d="M12 19.5s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.5c0 5.4-7.5 10-7.5 10z"/>',
    "sparkle": '<path d="M12 3.5l1.7 5 5 1.7-5 1.7-1.7 5-1.7-5-5-1.7 5-1.7z"/><path d="M18.5 15.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
    "home": '<path d="M3.5 11L12 4l8.5 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5.5h4V20"/>',
    "roof": '<path d="M2.5 13L12 5l9.5 8"/><path d="M15.5 7.9V4.5h2.5v5.5"/><path d="M5.5 11v9h13v-9"/><path d="M8.5 14.5h7M8.5 17.5h7"/>',
    "wrench": '<path d="M14.8 4.2a4.6 4.6 0 0 0-4.4 6l-6.1 6.1a1.9 1.9 0 0 0 2.7 2.7l6.1-6.1a4.6 4.6 0 0 0 6-4.4l-2.6 1.1-2.3-.6-.6-2.3z"/>',
    "hammer": '<path d="M13.5 4.5l5.5 5.5-2 2-5.5-5.5z"/><path d="M12.2 8.2L4.4 16a1.6 1.6 0 0 0 2.3 2.3l7.8-7.8"/><path d="M11.5 6.5l2-2"/>',
    "brush": '<path d="M19.5 3.5l1 1-8.2 9.2-2-2z"/><path d="M10 12.2c-2.6-.3-4.4 1.3-4.4 3.8 0 1.4-.9 2.3-2.1 2.8 3.6 1.4 7.6.4 8.5-3.2z"/>',
    "leaf": '<path d="M5 19c0-8.5 5.5-14 15-14 0 9.5-5.5 15-14 15z"/><path d="M5 19c2.8-4.4 6-7.3 10-9.5"/>',
    "drop": '<path d="M12 3.5s6 6.4 6 10.9a6 6 0 0 1-12 0c0-4.5 6-10.9 6-10.9z"/><path d="M9.3 14.5a2.8 2.8 0 0 0 2.4 2.6"/>',
    "bolt": '<path d="M13 3L5.5 13.5h5.5L10 21l7.5-10.5H12z"/>',
    "truck": '<path d="M3 6.5h11v9.5H3zM14 9.5h4l3 3v3.5h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17.5" cy="17.5" r="1.8"/>',
    "car": '<path d="M4 16.5v-4l2.4-5.5h11.2L20 12.5v4z"/><path d="M4 12.5h16"/><circle cx="7.5" cy="16.5" r="1.8"/><circle cx="16.5" cy="16.5" r="1.8"/>',
    "scissors": '<circle cx="6.5" cy="7" r="2.8"/><circle cx="6.5" cy="17" r="2.8"/><path d="M8.8 8.6L20 18M8.8 15.4L20 6"/>',
    "paw": '<circle cx="8.2" cy="7.2" r="1.9"/><circle cx="15.8" cy="7.2" r="1.9"/><circle cx="4.9" cy="12" r="1.7"/><circle cx="19.1" cy="12" r="1.7"/><path d="M12 11.5c-3 0-6 3.7-6 6.2a2.5 2.5 0 0 0 3.1 2.4c1-.3 1.9-.6 2.9-.6s1.9.3 2.9.6a2.5 2.5 0 0 0 3.1-2.4c0-2.5-3-6.2-6-6.2z"/>',
    "cake": '<rect x="4" y="11" width="16" height="9" rx="1.5"/><path d="M4 15c2.2 1.5 3.8 1.5 5.3 0s3.2-1.5 5.4 0 3.1 1.5 5.3 0"/><path d="M12 11V7.5"/><path d="M12 3.5c1 1.1 1 2.6 0 3.2-1-.6-1-2.1 0-3.2z"/>',
    "bread": '<path d="M5 11a7 4.5 0 0 1 14 0c0 1.2-.8 1.8-1.5 2V19h-11v-6c-.7-.2-1.5-.8-1.5-2z"/><path d="M9.5 9.5l1 2M13.5 9.5l1 2"/>',
    "cup": '<path d="M5 8.5h11v5.5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8.5 3.5c-.6 1 .6 2 0 3M12.5 3.5c-.6 1 .6 2 0 3"/>',
    "tag": '<path d="M3.5 12.2V4.5a1 1 0 0 1 1-1h7.7l8.3 8.3-8.7 8.7z"/><circle cx="8" cy="8" r="1.4"/>',
    "people": '<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19.5c.6-3.5 2.8-5.5 5.5-5.5s4.9 2 5.5 5.5"/><path d="M15.5 6a3 3 0 0 1 0 5.6M17 14.3c1.8.6 3 2.4 3.5 5.2"/>',
}
ICON_NAMES = tuple(sorted(ICONS))


def icon(name: str, extra: str = "") -> str:
    body = ICONS.get((name or "").strip().lower(), ICONS["sparkle"])
    cls = "icon" + (" " + extra if extra else "")
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{body}</svg>'


def esc(text) -> str:
    return html.escape(str(text), quote=True)


def blank(what: str) -> str:
    return f"[ASK OWNER: {what}]"


def text_or_blank(value, what: str) -> str:
    return esc(value) if isinstance(value, str) and value.strip() else blank(what)


def fill(template: str, values: dict) -> str:
    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)
    return template


def tel_href(phone: str) -> str:
    return "tel:" + "".join(c for c in phone if c.isdigit() or c == "+")


def nav_html(pages: list, root: str, current: str) -> str:
    lines = ["        <ul>"]
    for p in pages:
        if not p.get("nav"):
            continue
        here = ' aria-current="page"' if p["file"] == current else ""
        lines.append(f'          <li><a href="{root}{p["file"]}"{here}>{esc(p["nav"])}</a></li>')
    lines.append("        </ul>")
    return "\n".join(lines)


def img_tag(site: Path, rel: str, alt: str, root: str = "", extra: str = "") -> str:
    w, h = image_size(site / rel)
    size = f' width="{w}" height="{h}"' if w and h else ""
    return f'<img src="{root}{esc(rel)}" alt="{text_or_blank(alt, "what is in this photo")}"{size}{extra}>'


class Builder:
    """Holds the facts and the content, and writes each page."""

    def __init__(self, site: Path, facts: dict, content: dict, pages: list, look_colors: dict):
        self.site, self.f, self.c, self.pages, self.colors = site, facts, content or {}, pages, look_colors
        self.name = facts["name"]
        self.frame = (TEMPLATES / "frame.html").read_text(encoding="utf-8")

    # ---- shared bits
    def has(self, key) -> bool:
        v = self.c.get(key)
        return bool(v.strip()) if isinstance(v, str) else bool(v)

    def phone_link(self, cls="contact-link") -> str:
        p = self.f.get("phone", "")
        return f'<a class="{cls}" href="{tel_href(p)}">{esc(p)}</a>' if p else blank("phone number")

    def email_link(self, cls="contact-link") -> str:
        e = self.f.get("email", "")
        return f'<a class="{cls}" href="mailto:{esc(e)}">{esc(e)}</a>' if e else blank("email address")

    def directions(self) -> str:
        """A map link, only for a street address (one with a number in it), never for "we come to you"."""
        addr = self.f.get("address", "")
        if not re.search(r"\d", addr):
            return ""
        return (f'\n            <p><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query={quote_plus(addr)}">'
                f'Get Directions {icon("arrow")}</a></p>')

    def brand(self, root: str) -> str:
        logo = self.c.get("logo", "")
        if logo and (self.site / logo).is_file():
            tag = img_tag(self.site, logo, self.name, root, ' class="brand-logo"')
            return tag if self.c.get("logo_has_name") else tag + f'<span class="brand-name">{esc(self.name)}</span>'
        letter = next((ch for ch in self.name if ch.isalnum()), "S").upper()
        return f'<span class="brand-mark" aria-hidden="true">{esc(letter)}</span><span class="brand-name">{esc(self.name)}</span>'

    def primary(self) -> tuple:
        a = self.c.get("primary_action") or {}
        if a.get("label") and a.get("href"):
            return a["label"], a["href"]
        if self.f.get("phone"):
            return f"Call {self.f['phone']}", tel_href(self.f["phone"])
        if self.c.get("booking_link"):
            return "Book Online", self.c["booking_link"]
        if self.f.get("email"):
            return "Email Us", f"mailto:{self.f['email']}"
        return blank("the main thing customers should do: call, text or book, and the number or link"), "contact.html"

    @staticmethod
    def action_icon(href: str) -> str:
        if href.startswith("tel:"):
            return icon("phone")
        if href.startswith("sms:"):
            return icon("message")
        if href.startswith("mailto:"):
            return icon("mail")
        if href.startswith("http"):
            return icon("calendar")
        return icon("arrow")

    def header_action(self) -> str:
        label, href = self.primary()
        if label.startswith("[ASK OWNER"):
            return ""
        short = "Call" if href.startswith("tel:") else "Text" if href.startswith("sms:") else "Book" if href.startswith("http") else "Email"
        return f'      <a class="button button-small header-action" href="{esc(href)}">{self.action_icon(href)}{short}</a>'

    def actions(self, root: str = "", invert: bool = False) -> str:
        label, href = self.primary()
        cls1, cls2 = ("button button-invert", "button button-outline-invert") if invert else ("button", "button button-soft")
        h = href if href.startswith(("tel:", "sms:", "mailto:", "http")) else root + href
        first = f'<a class="{cls1}" href="{esc(h)}">{self.action_icon(href)}{esc(label) if not label.startswith("[") else label}</a>'
        s = {} if invert else (self.c.get("secondary_action") or {})
        if s.get("label") and s.get("href"):
            s_label, s_href = s["label"], s["href"]
        elif invert and self.f.get("email") and not href.startswith("mailto:"):
            s_label, s_href = "Email Us", f"mailto:{self.f['email']}"
        elif invert:
            s_label, s_href = "Contact Details", "contact.html"
        else:
            s_label, s_href = "See Services", "services.html"
        sh = s_href if s_href.startswith(("tel:", "sms:", "mailto:", "http")) else root + s_href
        second = f'<a class="{cls2}" href="{esc(sh)}">{esc(s_label)}</a>'
        return first + "\n            " + second

    def page(self, rel: str, title: str, description: str, main: str, main_class: str = "", head_extra: str = "") -> None:
        root = "../" * rel.count("/")
        f = self.f
        visit = []
        if f.get("address"):
            visit.append(f"<p>{esc(f['address'])}</p>")
        if f.get("hours"):
            visit.append(f"<p>{esc(f['hours'])}</p>")
        if self.c.get("area") and not f.get("address"):
            visit.append(f"<p>{esc(self.c['area'])}</p>")
        contact = []
        if f.get("phone"):
            contact.append(f'<li><a href="{tel_href(f["phone"])}">{esc(f["phone"])}</a></li>')
        if f.get("email"):
            contact.append(f'<li><a href="mailto:{esc(f["email"])}">{esc(f["email"])}</a></li>')
        contact.append(f'<li><a href="{root}contact.html">Contact Page</a></li>')
        footer_line = self.c.get("footer_line") or self.c.get("eyebrow") or ""
        text = fill(self.frame, {
            "TITLE": title, "DESCRIPTION": description, "THEME": self.colors["--ground"], "ROOT": root,
            "HEAD_EXTRA": head_extra, "BRAND": self.brand(root), "NAV": nav_html(self.pages, root, rel),
            "HEADER_ACTION": self.header_action(), "MAIN_CLASS": f' class="{main_class}"' if main_class else "",
            "MAIN": main.rstrip("\n"), "FOOTER_LINE": esc(footer_line) if footer_line else "",
            "VISIT_TITLE": "Visit" if re.search(r"[0-9]", f.get("address", "")) else "Where And When" if f.get("address") else "Hours",
            "FOOTER_VISIT": "\n          ".join(visit) or f"<p>{esc(self.name)}</p>",
            "FOOTER_CONTACT": "\n            ".join(contact), "YEAR": str(date.today().year), "NAME": esc(self.name)})
        if not footer_line:
            text = text.replace('\n          <p class="footer-line"></p>', "")
        out = self.site / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")

    # ---- sections
    def cta(self, root: str = "") -> str:
        f = self.f
        title = self.c.get("cta_title") or "Get In Touch"
        if self.c.get("cta_text"):
            line = esc(self.c["cta_text"])
        elif f.get("phone") and f.get("hours"):
            line = f"Call {esc(f['phone'])}. Open {esc(f['hours'])}." if not f["hours"].lower().startswith("open") else f"Call {esc(f['phone'])}. {esc(f['hours'])}."
        elif f.get("phone"):
            line = f"Call {esc(f['phone'])}."
        else:
            line = blank("one line inviting people to get in touch")
        return f"""    <section class="cta-band" aria-labelledby="cta-title">
      <div class="wrap">
        <div class="cta-inner">
          <div>
            <h2 id="cta-title">{esc(title)}</h2>
            <p>{line}</p>
          </div>
          <div class="actions">
            {self.actions(root, invert=True)}
          </div>
        </div>
      </div>
    </section>
"""

    def services(self) -> list:
        s = self.c.get("services")
        if isinstance(s, list) and s:
            return [x for x in s if isinstance(x, dict)]
        return [{} for _ in range(3)]

    def hero_art(self, root: str) -> str:
        photo = self.c.get("hero_photo", "")
        if photo and (self.site / photo).is_file():
            img = img_tag(self.site, photo, self.c.get("hero_photo_alt", ""), root, ' fetchpriority="high"')
            return f'        <div class="hero-art">\n          {img}\n        </div>'
        badge = self.c.get("hero_icon") or (self.services()[0].get("icon") if self.services() else "") or "sparkle"
        rows = []
        if self.f.get("hours"):
            rows.append(("clock", "Open", esc(self.f["hours"])))
        where = self.c.get("area") or self.f.get("address")
        if where:
            rows.append(("map", "Where", esc(where)))
        if self.f.get("phone") and len(rows) < 2:
            rows.append(("phone", "Call", esc(self.f["phone"])))
        card = ""
        if rows:
            items = "\n".join(f"            <div>{icon(i)}<dl><dt>{t}</dt><dd>{v}</dd></dl></div>" for i, t, v in rows[:2])
            card = f'\n          <div class="info-card">\n{items}\n          </div>'
        return (f'        <div class="hero-art hero-art-drawn">\n          <span class="art-shape art-shape-1"></span>'
                f'<span class="art-shape art-shape-2"></span>\n          <span class="art-badge">{icon(badge)}</span>{card}\n        </div>')

    def trust(self) -> str:
        items = [t for t in (self.c.get("trust") or []) if isinstance(t, str) and t.strip()]
        if not items:
            return ""
        lis = "\n".join(f"        <li>{icon('check')}<span>{esc(t)}</span></li>" for t in items[:5])
        return f'    <section class="trust" aria-label="Good to know">\n      <ul class="wrap trust-list">\n{lis}\n      </ul>\n    </section>\n'

    def card(self, s: dict) -> str:
        price = f'\n            <p class="card-price">{esc(s["price"])}</p>' if s.get("price") else ""
        return (f'          <li class="card">\n            <span class="card-icon">{icon(s.get("icon", ""))}</span>\n'
                f'            <h3>{text_or_blank(s.get("name"), "a service you offer")}</h3>\n'
                f'            <p>{text_or_blank(s.get("summary") or s.get("text"), "one line on what this service is")}</p>{price}\n          </li>')

    def about_media(self, root: str) -> str:
        a = self.c.get("about") or {}
        if a.get("photo") and (self.site / a["photo"]).is_file():
            tag = img_tag(self.site, a["photo"], a.get("photo_alt", ""), root, ' loading="lazy"')
            return f'          <div class="split-media">{tag}</div>'
        if a.get("quote"):
            by = f"\n            <figcaption>{esc(a['quote_by'])}</figcaption>" if a.get("quote_by") else ""
            return f'          <figure class="split-media quote-panel">\n            <blockquote><p>{esc(a["quote"])}</p></blockquote>{by}\n          </figure>'
        return ""

    def faq(self) -> str:
        items = [q for q in (self.c.get("faq") or []) if isinstance(q, dict) and q.get("q") and q.get("a")]
        if not items:
            return ""
        rows = []
        for i, q in enumerate(items[:8]):
            rows.append(f'          <details class="faq-item"{" open" if i == 0 else ""}>\n            <summary>{esc(q["q"])}</summary>\n'
                        f'            <div class="faq-answer"><p>{esc(q["a"])}</p></div>\n          </details>')
        title = self.c.get("faq_title") or "Questions People Ask"
        return f"""    <section class="section section-soft" aria-labelledby="faq-title">
      <div class="wrap narrow">
        <div class="section-head">
          <p class="eyebrow">Answers</p>
          <h2 id="faq-title">{esc(title)}</h2>
        </div>
        <div class="faq-list">
{chr(10).join(rows)}
        </div>
      </div>
    </section>
"""

    def schema(self) -> str:
        data = {"@context": "https://schema.org", "@type": self.c.get("schema_type") or "LocalBusiness", "name": self.name}
        for key, field in (("telephone", "phone"), ("email", "email"), ("address", "address")):
            if self.f.get(field):
                data[key] = self.f[field]
        if self.c.get("description"):
            data["description"] = self.c["description"]
        body = json.dumps(data, indent=1, ensure_ascii=False).replace("</", "<\\/")
        return f'  <script type="application/ld+json">\n{body}\n  </script>\n'

    # ---- pages
    def home(self) -> None:
        c, f = self.c, self.f
        eyebrow = f'          <p class="eyebrow">{esc(c["eyebrow"])}</p>\n' if c.get("eyebrow") else ""
        points = []
        photo = bool(c.get("hero_photo")) and (self.site / c["hero_photo"]).is_file()
        if photo and f.get("hours"):
            points.append(f"<li>{icon('clock')}{esc(f['hours'])}</li>")
        if photo and c.get("area"):
            points.append(f"<li>{icon('map')}{esc(c['area'])}</li>")
        for p in (c.get("hero_points") or [])[:2]:
            if isinstance(p, str) and p.strip():
                points.append(f"<li>{icon('check')}{esc(p)}</li>")
        hero_points = ("          <ul class=\"hero-points\">\n            " + "\n            ".join(points[:3]) + "\n          </ul>\n") if points else ""
        svc = self.services()[:6]
        cards = "\n".join(self.card(s) for s in svc)
        sub = f'\n          <p class="section-sub">{esc(c["services_intro"])}</p>' if c.get("services_intro") else ""
        a = c.get("about") or {}
        paras = [p for p in (a.get("text") or []) if isinstance(p, str) and p.strip()]
        media = self.about_media("")
        about_copy = f"""            <p class="eyebrow">About Us</p>
            <h2 id="about-title">{text_or_blank(a.get("title"), "a heading for your story")}</h2>
            <p>{esc(paras[0]) if paras else blank("two or three sentences about you, in your own words")}</p>
            <p><a class="text-link" href="about.html">More About Us {icon('arrow')}</a></p>"""
        if media:
            about = f"""    <section class="section section-soft" aria-labelledby="about-title">
      <div class="wrap split">
{media}
          <div class="split-copy">
{about_copy}
          </div>
      </div>
    </section>
"""
        else:
            about = f"""    <section class="section section-soft" aria-labelledby="about-title">
      <div class="wrap narrow">
          <div class="split-copy">
{about_copy}
          </div>
      </div>
    </section>
"""
        if not any(p["file"] == "about.html" for p in self.pages):
            about = about.replace(f'\n            <p><a class="text-link" href="about.html">More About Us {icon("arrow")}</a></p>', "")
        where = c.get("area_text") or c.get("area") or f.get("address")
        visit = f"""    <section class="section" aria-labelledby="visit-title">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{esc(c.get("visit_eyebrow") or "Visit")}</p>
          <h2 id="visit-title">{esc(c.get("visit_title") or "Hours And Contact")}</h2>
        </div>
        <div class="info-grid">
          <div class="info-block">
            <span class="card-icon">{icon('map')}</span>
            <h3>Where</h3>
            <p>{esc(where) if where else blank("where you work: your address, or the towns you go to")}</p>{self.directions()}
          </div>
          <div class="info-block">
            <span class="card-icon">{icon('clock')}</span>
            <h3>Hours</h3>
            <p>{esc(f["hours"]) if f.get("hours") else blank("opening hours")}</p>
          </div>
          <div class="info-block">
            <span class="card-icon">{icon('phone')}</span>
            <h3>Call Or Email</h3>
            <p>{self.phone_link() if f.get("phone") else ""}{"<br>" if f.get("phone") and f.get("email") else ""}{self.email_link() if f.get("email") else ""}{"" if f.get("phone") or f.get("email") else blank("a phone number or email address")}</p>
          </div>
        </div>
      </div>
    </section>
"""
        more = ""
        if any(p["file"] == "services.html" for p in self.pages):
            more = f'\n        <p class="section-more"><a class="text-link" href="services.html">{esc(c.get("services_more") or "All Services")} {icon("arrow")}</a></p>'
        main = f"""    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
{eyebrow}          <h1>{text_or_blank(c.get("headline"), "one sentence on what you do and who it is for")}</h1>
          <p class="lead">{text_or_blank(c.get("lead"), "a sentence or two on why people choose you")}</p>
          <div class="actions">
            {self.actions()}
          </div>
{hero_points}        </div>
{self.hero_art("")}
      </div>
    </section>
{self.trust()}    <section class="section" aria-labelledby="services-title">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{esc(c.get("services_eyebrow") or "Services")}</p>
          <h2 id="services-title">{esc(c.get("services_title") or "What We Do")}</h2>{sub}
        </div>
        <ul class="cards cards-{len(svc)}">
{cards}
        </ul>{more}
      </div>
    </section>
{about}{visit}{self.faq()}{self.cta()}"""
        title = esc(c.get("title") or self.name)
        desc = text_or_blank(c.get("description"), "one line on what you do and where, for search results")
        self.page("index.html", title, desc, main, head_extra=self.schema())

    def services_page(self) -> None:
        c = self.c
        items = []
        for s in self.services():
            price = f'\n              <p class="service-price">{esc(s["price"])}</p>' if s.get("price") else ""
            inc = [i for i in (s.get("includes") or []) if isinstance(i, str) and i.strip()]
            checks = ""
            if inc:
                checks = "\n            <ul class=\"checks\">\n" + "\n".join(
                    f"              <li>{icon('check')}<span>{esc(i)}</span></li>" for i in inc) + "\n            </ul>"
            items.append(f"""          <li class="service">
            <div class="service-head">
              <span class="card-icon">{icon(s.get("icon", ""))}</span>
              <h2>{text_or_blank(s.get("name"), "a service you offer")}</h2>{price}
            </div>
            <p>{text_or_blank(s.get("text") or s.get("summary"), "what this service is and who it is for")}</p>{checks}
          </li>""")
        lead = f'\n        <p class="lead">{esc(c["services_intro"])}</p>' if c.get("services_intro") else ""
        main = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Services</p>
        <h1>{esc(c.get("services_title") or "What We Do")}</h1>{lead}
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <ul class="service-list">
{chr(10).join(items)}
        </ul>
      </div>
    </section>
{self.cta()}"""
        self.page("services.html", f"Services | {esc(self.name)}", f"The services {esc(self.name)} offers, and how to book.", main)

    def about_page(self) -> None:
        a = self.c.get("about") or {}
        paras = [p for p in (a.get("text") or []) if isinstance(p, str) and p.strip()]
        body = "\n".join(f"            <p>{esc(p)}</p>" for p in paras) or f"            <p>{blank('your story, in your own words: who you are and why you do this work')}</p>"
        media = self.about_media("")
        trust = [t for t in (self.c.get("trust") or []) if isinstance(t, str) and t.strip()]
        checks = ""
        if trust:
            checks = "\n            <ul class=\"checks\">\n" + "\n".join(f"              <li>{icon('check')}<span>{esc(t)}</span></li>" for t in trust) + "\n            </ul>"
        lead = f'\n        <p class="lead">{esc(a["lead"])}</p>' if a.get("lead") else ""
        inner = (f"""      <div class="wrap split">
{media}
          <div class="split-copy">
{body}{checks}
          </div>
      </div>""" if media else f"""      <div class="wrap narrow">
          <div class="split-copy">
{body}{checks}
          </div>
      </div>""")
        main = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">About Us</p>
        <h1>{text_or_blank(a.get("title"), "a heading for your story")}</h1>{lead}
      </div>
    </section>
    <section class="section">
{inner}
    </section>
{self.cta()}"""
        self.page("about.html", f"About | {esc(self.name)}", f"About {esc(self.name)}.", main)

    def contact_page(self) -> None:
        f, c = self.f, self.c
        addr = f.get("address", "")
        directions = self.directions()
        same = (c.get("area_text") or "").strip().rstrip(".").lower() == addr.strip().rstrip(".").lower()
        area = f'\n            <p class="muted">{esc(c["area_text"])}</p>' if c.get("area_text") and not same else ""
        lead = f'\n        <p class="lead">{esc(c["contact_intro"])}</p>' if c.get("contact_intro") else ""
        main = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Contact</p>
        <h1>{esc(c.get("contact_title") or "Contact Us")}</h1>{lead}
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="contact-grid">
          <div class="contact-card">
            <span class="card-icon">{icon('phone')}</span>
            <h2>Phone</h2>
            <p>{self.phone_link("big-link")}</p>
          </div>
          <div class="contact-card">
            <span class="card-icon">{icon('mail')}</span>
            <h2>Email</h2>
            <p>{self.email_link("big-link")}</p>
          </div>
          <div class="contact-card">
            <span class="card-icon">{icon('map')}</span>
            <h2>Address</h2>
            <p>{esc(addr) if addr else blank("address, or say you come to them")}</p>{directions}{area}
          </div>
          <div class="contact-card">
            <span class="card-icon">{icon('clock')}</span>
            <h2>Hours</h2>
            <p>{esc(f["hours"]) if f.get("hours") else blank("opening hours")}</p>
          </div>
        </div>
      </div>
    </section>
"""
        self.page("contact.html", f"Contact | {esc(self.name)}", f"How to reach {esc(self.name)}: phone, email, address and opening hours.", main)

    def blog_index(self, keep_posts: str = "") -> None:
        t = (TEMPLATES / "blog-index.html").read_text(encoding="utf-8")
        t = fill(t, {"NAME": esc(self.name), "BLOG_TITLE": esc(self.c.get("blog_title") or "Tips And News"),
                     "BLOG_INTRO": esc(self.c.get("blog_intro") or f"Notes and answers from {self.name}.")})
        if keep_posts:
            t = re.sub(r'(<ul class="post-list">)\s*(</ul>)', lambda m: m.group(1) + keep_posts + m.group(2), t, count=1)
        self.page("blog/index.html", f"Blog | {esc(self.name)}", f"Articles from {esc(self.name)}.", t, main_class="page-narrow")

    def not_found(self) -> None:
        t = (TEMPLATES / "404.html").read_text(encoding="utf-8")
        text = fill(t, {"NAME": esc(self.name), "BRAND": self.brand("/"), "THEME": self.colors["--ground"]})
        (self.site / "404.html").write_text(text, encoding="utf-8", newline="\n")
