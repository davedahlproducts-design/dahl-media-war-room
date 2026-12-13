#!/usr/bin/env python3
"""shot.py: take screenshots of every page at phone and laptop width, and measure what code can see.

    python shot.py <site folder> [--pages index.html,about.html] [--widths 390,1280] [--looks] [--brand-images]

Uses a Chrome or Edge already on this computer, headless, with its own empty profile, one browser at
a time, closed when done. Writes into <site>/notes/shots/ (notes/ never goes online), clearing the old
pictures first so nothing stale is read:

  <page>-390.png and <page>-1280.png    the whole page, top to bottom
  <page>-390-1.png, -2.png ...          the same page cut into screen-sized parts, easier to read
  report.json                           what the browser measured on each page

What it measures at each width: sideways scrolling and which part sticks out, a part (like the menu)
that does not fit and hides some of itself off the side, tap targets under 44
pixels tall on a phone, text under 14 pixels, text below 4.5 to 1 contrast (3 to 1 for large text)
where the background is a plain color, broken pictures, the number of main headings, and whether the
web fonts loaded. The pictures themselves are for Claude to read against the checklist in
references/design-bar.md: code cannot judge a design, so a clean report is not a pass.

--looks shoots drafts/looks/<look>/index.html for each look (after looks.py preview) into notes/shots/looks/.
--brand-images also makes images/social.png (1200 by 630, the picture shown when the site is shared)
and images/apple-touch-icon.png (180 by 180) from the business name and the stylesheet's colors.

Exit 0 when the pictures were taken and nothing was measured wrong, 1 when something was measured
wrong, 3 when no browser was found (then nothing was taken: read the HTML and CSS against the
written checklist instead, and say so plainly).
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sitekit import load_json, out, publishable, run_main, site_root  # noqa: E402
from browser import Browser, file_url, find_browser  # noqa: E402


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

PART = {390: 1600, 1280: 1500}
MAX_HEIGHT = 16000

MEASURE = r"""
(() => {
  const W = document.documentElement.clientWidth;
  const label = el => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    if (typeof el.className === 'string' && el.className.trim()) s += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    const t = (el.innerText || el.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    return t ? s + ' "' + t + '"' : s;
  };
  const visible = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const scrolls = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
    const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden' || o === 'clip') return true; } return false; };
  const out = { width: W, sideways: document.documentElement.scrollWidth > W + 1, wide: [], small_tap: [], small_text: [],
                low_contrast: [], broken_images: [], h1: document.querySelectorAll('h1').length, fonts: [] };
  const all = [...document.body.querySelectorAll('*')];
  for (const el of all) {
    if (!visible(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.right > W + 1 && getComputedStyle(el).position !== 'fixed' && !scrolls(el) && out.wide.length < 8) out.wide.push(label(el) + ' right edge ' + Math.round(r.right) + 'px');
  }
  out.hidden_wide = [];
  for (const el of all) {
    const o = getComputedStyle(el).overflowX;
    if ((o === 'auto' || o === 'scroll') && visible(el) && el.scrollWidth > el.clientWidth + 1 && out.hidden_wide.length < 4)
      out.hidden_wide.push(label(el) + ' ' + (el.scrollWidth - el.clientWidth) + 'px hidden');
  }
  if (W < 600) {
    for (const el of document.querySelectorAll('a[href], button, summary, input, select, textarea')) {
      if (!visible(el)) continue;
      if (!el.classList.contains('button') && el.closest('p, td, blockquote, .page-narrow li, .faq-answer')) continue;
      const r = el.getBoundingClientRect();
      if (r.height < 43.5 && out.small_tap.length < 12) out.small_tap.push(label(el) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
    }
  }
  const rgba = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
    return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const bgOf = el => { let layers = []; for (let p = el; p; p = p.parentElement) { const cs = getComputedStyle(p);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return null;
      const c = rgba(cs.backgroundColor); if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) break; } }
    let base = [255, 255, 255]; for (let i = layers.length - 1; i >= 0; i--) { const c = layers[i];
      base = [0, 1, 2].map(k => c[k] * c[3] + base[k] * (1 - c[3])); } return base; };
  const seenText = new Set();
  for (const el of all) {
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own || !visible(el)) continue;
    const cs = getComputedStyle(el);
    const size = parseFloat(cs.fontSize);
    const key = label(el);
    if (size < 13.9 && out.small_text.length < 10 && !seenText.has(key)) { out.small_text.push(key + ' ' + size + 'px'); seenText.add(key); }
    const fg = rgba(cs.color); const bg = bgOf(el);
    if (!fg || !bg || parseFloat(cs.opacity) < 1) continue;
    const f = [0, 1, 2].map(k => fg[k] * fg[3] + bg[k] * (1 - fg[3]));
    const a = lum(f), b = lum(bg); const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    const large = size >= 24 || (size >= 18.6 && parseInt(cs.fontWeight) >= 700);
    if (ratio < (large ? 3 : 4.5) && out.low_contrast.length < 10) out.low_contrast.push(key + ' ' + ratio.toFixed(2) + ' to 1');
  }
  for (const img of document.images) if (img.complete && img.naturalWidth === 0) out.broken_images.push(img.getAttribute('src'));
  if (document.fonts) { const fams = new Set(); document.fonts.forEach(f => fams.add(f.family.replace(/["']/g, '') + ':' + f.status));
    out.fonts = [...fams]; }
  return out;
})()
"""


def slug(rel: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", rel.lower().replace(".html", "")).strip("-") or "page"


def problems(m: dict) -> list:
    found = []
    if m.get("sideways"):
        found.append("scrolls sideways: " + "; ".join(m.get("wide") or ["something is wider than the screen"]))
    for key, words in (("hidden_wide", "does not fit, part is hidden off the side until swiped"),
                       ("small_tap", "tap target under 44 pixels tall"), ("small_text", "text under 14 pixels"),
                       ("low_contrast", "low contrast"), ("broken_images", "broken picture")):
        for item in m.get(key) or []:
            found.append(f"{words}: {item}")
    if m.get("h1", 1) != 1:
        found.append(f"{m.get('h1')} main headings (h1); a page needs exactly one")
    return found


def shoot_page(page, url: str, rel: str, width: int, outdir: Path, name: str) -> dict:
    page.go(url)
    m = page.eval(MEASURE) or {}
    height = min(int(page.eval("Math.ceil(document.documentElement.scrollHeight)") or 800), MAX_HEIGHT)
    page.shot(outdir / f"{name}-{width}.png", 0, height)
    part = PART.get(width, 1500)
    parts = []
    if height > part * 1.25:
        y, n = 0, 1
        while y < height:
            h = min(part, height - y)
            page.shot(outdir / f"{name}-{width}-{n}.png", y, h)
            parts.append(f"{name}-{width}-{n}.png")
            y, n = y + part, n + 1
    m.update({"page": rel, "file": f"{name}-{width}.png", "parts": parts, "height": height})
    return m


def brand_images(br, site: Path) -> list:
    info = load_json(site / "site.json", {}) or {}
    name = info.get("name") or "Business"
    index = site / "index.html"
    head = ""
    if index.is_file():
        m = re.search(r"<h1[^>]*>(.*?)</h1>", index.read_text(encoding="utf-8"), re.S)
        head = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
        if head.startswith("[ASK OWNER"):
            head = ""
    where = info.get("phone") or ""
    letter = next((ch for ch in name if ch.isalnum()), "S").upper()
    css = (site / "style.css").resolve().as_uri()
    card = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{css}">
<style>html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
.c{{box-sizing:border-box;width:1200px;height:630px;padding:72px 80px;background:var(--band);color:var(--band-ink);display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden}}
.c::after{{content:"";position:absolute;right:-140px;top:-160px;width:560px;height:560px;border-radius:50%;background:currentColor;opacity:.08}}
.b{{display:flex;align-items:center;gap:22px;font-family:var(--font-head);font-weight:var(--head-weight);font-size:40px;letter-spacing:var(--head-tracking);text-transform:var(--head-case)}}
.m{{display:grid;place-items:center;width:76px;height:76px;border-radius:calc(var(--radius) * 1.1);background:var(--band-ink);color:var(--band);font-size:40px}}
h1{{margin:0;max-width:960px;color:inherit;font-size:66px;line-height:1.05}} p{{margin:0;font-size:30px;font-weight:600;opacity:.92}}</style></head>
<body><div class="c"><div class="b"><span class="m">{html.escape(letter)}</span>{html.escape(name)}</div>
<h1>{html.escape(head or name)}</h1><p>{html.escape(where)}</p></div></body></html>"""
    icon = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{css}">
<style>html,body{{margin:0;width:180px;height:180px;overflow:hidden}}
.i{{width:180px;height:180px;display:grid;place-items:center;background:var(--accent);color:var(--accent-ink);font-family:var(--font-head);font-weight:var(--head-weight);font-size:104px;line-height:1}}</style></head>
<body><div class="i">{html.escape(letter)}</div></body></html>"""
    tmp = site / "notes" / "shots"
    tmp.mkdir(parents=True, exist_ok=True)
    made = []
    for fname, body, w, h in (("social.png", card, 1200, 630), ("apple-touch-icon.png", icon, 180, 180)):
        src = tmp / f"_{fname}.html"
        src.write_text(body, encoding="utf-8")
        p = br.page(w, h)
        p.go(file_url(src), settle=0.3)
        p.shot(site / "images" / fname, 0, h)
        p.close()
        src.unlink()
        made.append(f"images/{fname}")
    return made


def main() -> int:
    ap = argparse.ArgumentParser(description="Screenshots of every page at phone and laptop width.")
    ap.add_argument("folder")
    ap.add_argument("--pages", default="", help="comma separated, default every page")
    ap.add_argument("--widths", default="390,1280")
    ap.add_argument("--looks", action="store_true", help="shoot the three look previews made by looks.py preview")
    ap.add_argument("--brand-images", action="store_true", help="also make images/social.png and images/apple-touch-icon.png")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    site = site_root(args.folder)
    exe = find_browser()
    if not exe:
        out("No Chrome or Edge was found on this computer, so no screenshots were taken. Do the written check instead: "
            "read every page's HTML and style.css against the checklist in references/design-bar.md, answer each "
            "question, fix what fails, and tell the owner plainly that you could not look at the pages yourself. "
            "Installing Google Chrome (free) lets this run next time.")
        return 3
    widths = [int(w) for w in args.widths.split(",") if w.strip().isdigit()]
    outdir = Path(args.out).resolve() if args.out else site / "notes" / "shots" / ("looks" if args.looks else "")
    if outdir.exists():
        for f in outdir.glob("*.png"):
            f.unlink()
    outdir.mkdir(parents=True, exist_ok=True)

    jobs = []
    if args.looks:
        root = site / "drafts" / "looks"
        for look in ("clean", "warm", "bold"):
            idx = root / look / "index.html"
            if idx.is_file():
                jobs.append((f"{look}/index.html", idx, look))
        if not jobs:
            out("There are no look previews yet. Run looks.py preview <site folder> first.")
            return 2
    else:
        wanted = [p.strip() for p in args.pages.split(",") if p.strip()]
        pages = [r for r in publishable(site) if r.lower().endswith(".html")]
        if wanted:
            pages = [r for r in pages if r in wanted]
        pages.sort(key=lambda r: (r != "index.html", r == "404.html", r))
        jobs = [(r, site / r, slug(r)) for r in pages[:24]]

    report, bad, made = [], 0, []
    out(f"Using {Path(exe).name}, headless, with a throwaway profile, reading the pages through a local web "
        "server on this computer only, the way a host serves them.")
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(site)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"
    try:
        with Browser(exe) as br:
            if args.brand_images and not args.looks:
                made = brand_images(br, site)
            for width in widths:
                page = br.page(width, 844 if width < 600 else 900, mobile=width < 600)
                for rel, path, name in jobs:
                    url = base + quote(path.relative_to(site).as_posix())
                    m = shoot_page(page, url, rel, width, outdir, name)
                    m["problems"] = problems(m)
                    bad += bool(m["problems"])
                    report.append(m)
                page.close()
    finally:
        server.shutdown()
        server.server_close()
    (outdir / "report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    if made:
        out("Made " + " and ".join(made) + " from the business name and the stylesheet's colors.")
    fonts_failed = sorted({f.split(":")[0] for m in report for f in m.get("fonts", []) if f.endswith(":error")})
    out(f"Took {len(report)} screenshots of {len(jobs)} page(s) at {', '.join(map(str, widths))} pixels wide, in {outdir}")
    for m in report:
        parts = f" (read the parts: {', '.join(m['parts'])})" if m["parts"] else ""
        out(f"  {m['page']} at {m['width']}: {m['file']}{parts}")
        for p in m["problems"]:
            out(f"    - {p}")
    if fonts_failed:
        out("The web fonts did not load (" + ", ".join(fonts_failed) + "), maybe because this computer is offline, so "
            "the pictures show the fallback fonts. Take them again once online before judging the type.")
    out("Measured: nothing wrong." if not bad else f"Measured: {bad} screenshot(s) with something wrong, listed above. Fix them first.")
    out("Now open every picture above with your Read tool and answer each question in the checklist in "
        "references/design-bar.md. A clean measurement is not a pass: only your reading of the pictures is.")
    return 1 if bad else 0


if __name__ == "__main__":
    run_main(main)
