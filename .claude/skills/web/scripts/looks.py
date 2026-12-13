#!/usr/bin/env python3
"""looks.py: the three starting looks, each a whole design system in one stylesheet. Standard library only.

    python looks.py list
    python looks.py palette --look warm [--brand "#b4532a"]
    python looks.py preview <site folder> [--brand "#hex"]
    python looks.py set <site folder> <clean|warm|bold> [--brand "#hex"]

A look is a type pairing from Google Fonts, a color palette built from the owner's brand color with
every text pair checked for contrast (WCAG AA, 4.5 to 1), a spacing scale, a type scale, corners,
buttons, cards and section rhythm. All three looks style the same page markup, so switching looks
only rewrites style.css (and the theme-color line in each page).

preview copies every page into drafts/looks/<look>/ with that look's stylesheet, plus
drafts/looks/compare.html with all three side by side at phone width, so the owner chooses by
looking at their own pages. drafts/ never goes online. set rewrites style.css for the chosen
look and keeps the old one in drafts/.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sitekit import load_json, out, publishable, run_main, save_json, site_root  # noqa: E402

LOOK_DIR = Path(__file__).resolve().parent.parent / "templates" / "looks"
FONTS = "https://fonts.googleapis.com/css2?family="

LOOKS = {
    "clean": {
        "label": "Clean",
        "line": "Light and crisp: white ground, a modern sans serif, round buttons, cards with a fine edge.",
        "default_brand": "#0f766e",
        "fonts": FONTS + "Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap",
        "font_head": "'Plus Jakarta Sans', 'Segoe UI', system-ui, -apple-system, sans-serif",
        "font_body": "'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif",
        "dark": False,
        "ground": "#ffffff", "surface": "#ffffff", "ink": "#14181d", "muted": "#535b65", "line": "#e3e6ea",
        "soft_mix": 0.055, "accent_soft_mix": 0.12,
        "footer": "#11161b", "footer_ink": "#eef1f4", "footer_muted": "#a3acb7",
        "radius": "14px", "radius_lg": "24px", "radius_btn": "999px",
        "head_weight": "800", "head_case": "none", "head_tracking": "-0.025em", "head_leading": "1.08",
        "h1": "clamp(2.4rem, 1.5rem + 3.9vw, 4rem)",
        "shadow_sm": "0 1px 2px rgba(16, 24, 32, 0.05)",
        "shadow_lg": "0 18px 40px -18px rgba(16, 24, 32, 0.28)",
    },
    "warm": {
        "label": "Warm",
        "line": "Friendly and handmade: warm paper ground, a soft serif for headings, rounded shapes, gentle shadows.",
        "default_brand": "#b4532a",
        "fonts": FONTS + "Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500&family=Nunito+Sans:wght@400;600;700&display=swap",
        "font_head": "'Fraunces', Georgia, 'Times New Roman', serif",
        "font_body": "'Nunito Sans', 'Segoe UI', system-ui, -apple-system, sans-serif",
        "dark": False,
        "ground": "#fbf6ef", "surface": "#fffcf7", "ink": "#2b201a", "muted": "#66574d", "line": "#eadfd1",
        "soft_mix": 0.09, "accent_soft_mix": 0.16,
        "footer": "#2b201a", "footer_ink": "#f7efe6", "footer_muted": "#cdbcab",
        "radius": "20px", "radius_lg": "32px", "radius_btn": "14px",
        "head_weight": "600", "head_case": "none", "head_tracking": "-0.01em", "head_leading": "1.1",
        "h1": "clamp(2.4rem, 1.5rem + 3.9vw, 4.1rem)",
        "shadow_sm": "0 1px 2px rgba(70, 40, 20, 0.05), 0 10px 26px -14px rgba(70, 40, 20, 0.16)",
        "shadow_lg": "0 22px 44px -20px rgba(70, 40, 20, 0.32)",
    },
    "bold": {
        "label": "Bold",
        "line": "Strong and dark: near-black ground, tall condensed capitals, square corners, the brand color as a loud band.",
        "default_brand": "#f59e0b",
        "fonts": FONTS + "Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap",
        "font_head": "'Barlow Condensed', 'Arial Narrow', 'Segoe UI', system-ui, sans-serif",
        "font_body": "'Barlow', 'Segoe UI', system-ui, -apple-system, sans-serif",
        "dark": True,
        "ground": "#0e1013", "surface": "#171a1f", "ink": "#f4f4f2", "muted": "#a9afb8", "line": "#2a2f37",
        "soft_mix": 0.035, "accent_soft_mix": 0.16,
        "footer": "#08090b", "footer_ink": "#eceef1", "footer_muted": "#9aa1ab",
        "radius": "6px", "radius_lg": "10px", "radius_btn": "4px",
        "head_weight": "800", "head_case": "uppercase", "head_tracking": "0.005em", "head_leading": "0.98",
        "h1": "clamp(2.9rem, 1.6rem + 5.6vw, 5.6rem)",
        "shadow_sm": "none",
        "shadow_lg": "0 24px 50px -24px rgba(0, 0, 0, 0.7)",
    },
}
ORDER = ("clean", "warm", "bold")
AIM = 4.6   # aim a little above 4.5 to 1, so rounding to a hex color never lands under it

# The tokens every stylesheet the kit writes must define. check.py looks for each one.
TOKENS = ("--ground", "--surface", "--soft", "--ink", "--muted", "--line", "--accent", "--accent-ink",
          "--accent-text", "--accent-soft", "--font-head", "--font-body", "--step-0", "--step-5",
          "--space-4", "--section", "--radius", "--radius-btn", "--wrap")
# Text pairs that must reach 4.5 to 1: (text token, background token).
PAIRS = (("--ink", "--ground"), ("--ink", "--soft"), ("--ink", "--surface"), ("--muted", "--ground"),
         ("--muted", "--soft"), ("--muted", "--surface"), ("--accent-text", "--ground"), ("--accent-text", "--soft"),
         ("--accent-text", "--surface"), ("--accent-text", "--accent-soft"), ("--accent-ink", "--accent"),
         ("--footer-ink", "--footer"), ("--footer-muted", "--footer"))


# ---------------------------------------------------------------- color

def hex_rgb(value: str) -> tuple:
    h = value.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"\"{value}\" is not a color like #1f6f5c.")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_hex(c) -> str:
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in c)


def luminance(c) -> float:
    def lin(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b) -> float:
    if isinstance(a, str):
        a = hex_rgb(a)
    if isinstance(b, str):
        b = hex_rgb(b)
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def mix(a, b, t: float):
    """a moved toward b by t (0 to 1)."""
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def until(c, toward, against, need: float):
    """Move c toward a color in small steps until it reaches the contrast it needs against a background."""
    for i in range(0, 101):
        cand = mix(c, toward, i / 100)
        if all(contrast(cand, bg) >= need for bg in against):
            return cand
    return toward


def palette(look: str, brand: str = "") -> dict:
    """Every color token for a look, built from the brand color, each text pair at 4.5 to 1 or better."""
    spec = LOOKS[look]
    brand_rgb = hex_rgb(brand or spec["default_brand"])
    ground, surface, ink = hex_rgb(spec["ground"]), hex_rgb(spec["surface"]), hex_rgb(spec["ink"])
    white, black = (255, 255, 255), (12, 12, 14)
    dark = spec["dark"]
    accent = brand_rgb
    if dark and contrast(accent, ground) < 3:
        accent = until(accent, white, [ground], 3)          # a dark brand color is lifted so it shows on black
    if not dark and contrast(accent, ground) < 1.6:
        accent = until(accent, ink, [ground], 1.6)          # a very pale brand color is deepened so a button shows
    if contrast(accent, white) >= 4.5:
        accent_ink = white
    elif contrast(accent, black) >= 4.5:
        accent_ink = black
    else:
        accent = until(accent, ink if not dark else black, [white], AIM)
        accent_ink = white
    soft = mix(ground, brand_rgb, spec["soft_mix"])
    accent_soft = mix(surface, brand_rgb, spec["accent_soft_mix"])
    toward = white if dark else ink
    accent_text = until(brand_rgb, toward, [ground, soft, surface, accent_soft], AIM)
    muted = until(hex_rgb(spec["muted"]), toward, [ground, soft, surface], AIM)
    ink = until(ink, white if dark else black, [ground, soft, surface], 7)
    accent_strong = mix(accent, white if dark else black, 0.14)
    if contrast(accent_strong, accent_ink) < 4.5:
        accent_strong = accent
    footer = hex_rgb(spec["footer"])
    footer_ink = until(hex_rgb(spec["footer_ink"]), white, [footer], AIM)
    footer_muted = until(hex_rgb(spec["footer_muted"]), white, [footer], AIM)
    line = hex_rgb(spec["line"])
    line_strong = mix(line, ink, 0.22)
    colors = {
        "--ground": ground, "--surface": surface, "--soft": soft, "--ink": ink, "--muted": muted,
        "--line": line, "--line-strong": line_strong, "--accent": accent, "--accent-ink": accent_ink,
        "--accent-strong": accent_strong, "--accent-text": accent_text, "--accent-soft": accent_soft,
        "--footer": footer, "--footer-ink": footer_ink, "--footer-muted": footer_muted,
        "--footer-line": mix(footer, footer_ink, 0.16),
    }
    return {k: rgb_hex(v) for k, v in colors.items()}


def contrast_report(colors: dict) -> list:
    """(text, background, ratio, ok) for every pair that must reach 4.5 to 1."""
    rows = []
    for fg, bg in PAIRS:
        if fg in colors and bg in colors:
            r = contrast(colors[fg], colors[bg])
            rows.append((fg, bg, round(r, 2), r >= 4.5))
    return rows


# ---------------------------------------------------------------- the stylesheet

def render_css(look: str, brand: str = "") -> str:
    spec = LOOKS[look]
    colors = palette(look, brand)
    base = (LOOK_DIR / "base.css").read_text(encoding="utf-8")
    extra = (LOOK_DIR / f"{look}.css").read_text(encoding="utf-8")
    color_lines = "\n".join(f"  {k}: {v};" for k, v in colors.items())
    return f"""/* style.css: the one stylesheet for the whole site.
   Look: {spec['label']}. Brand color: {brand or spec['default_brand']}.
   Change a color, font or size in the tokens below and every page follows.
   Made by the web skill's looks.py; switch looks with: looks.py set <site folder> <clean|warm|bold> */
@import url("{spec['fonts']}");

:root {{
  /* Colors. Every text color here is checked against its background at 4.5 to 1 or better. */
{color_lines}
  --focus: var(--accent-text);
  --band: var(--accent);
  --band-ink: var(--accent-ink);

  /* Type: a heading face and a body face, sizes on one scale. */
  --font-head: {spec['font_head']};
  --font-body: {spec['font_body']};
  --head-weight: {spec['head_weight']};
  --head-case: {spec['head_case']};
  --head-tracking: {spec['head_tracking']};
  --head-leading: {spec['head_leading']};
  --step--1: 0.875rem;
  --step-0: 1.0625rem;
  --step-1: 1.1875rem;
  --step-2: 1.375rem;
  --step-3: clamp(1.5rem, 1.25rem + 1vw, 1.875rem);
  --step-4: clamp(1.875rem, 1.4rem + 2vw, 2.75rem);
  --step-5: {spec['h1']};

  /* Spacing: one scale, nothing else. */
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-5: 1.5rem;
  --space-6: 2rem;
  --space-7: 3rem;
  --space-8: 4rem;
  --section: clamp(3.5rem, 2rem + 6vw, 6.5rem);
  --gutter: clamp(1rem, 0.5rem + 2.5vw, 2rem);
  --wrap: 74rem;

  /* Shape. */
  --radius: {spec['radius']};
  --radius-lg: {spec['radius_lg']};
  --radius-btn: {spec['radius_btn']};
  --shadow-sm: {spec['shadow_sm']};
  --shadow-lg: {spec['shadow_lg']};
}}

{base.strip()}

/* ---- The {spec['label']} look ---- */
{extra.strip()}
"""


def css_tokens(css: str) -> dict:
    """The custom properties set in a stylesheet's :root blocks, as {name: value}."""
    found = {}
    for block in re.findall(r":root\s*\{(.*?)\}", css, re.S):
        for name, value in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", block):
            found[name] = value.strip()
    return found


def favicon_svg(name: str, colors: dict, look: str) -> str:
    letter = next((ch for ch in name if ch.isalnum()), "S").upper()
    r = {"clean": 14, "warm": 18, "bold": 4}.get(look, 12)
    font = {"warm": "Georgia, 'Times New Roman', serif", "bold": "'Arial Narrow', Arial, sans-serif"}.get(
        look, "'Segoe UI', Arial, sans-serif")
    weight = "700" if look != "bold" else "800"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">'
            f'<rect width="64" height="64" rx="{r}" fill="{colors["--accent"]}"/>'
            f'<text x="32" y="44" text-anchor="middle" font-family="{font}" font-size="36" font-weight="{weight}" '
            f'fill="{colors["--accent-ink"]}">{letter}</text></svg>\n')


# ---------------------------------------------------------------- commands

def html_pages(site: Path) -> list:
    return [rel for rel in publishable(site) if rel.lower().endswith(".html")]


def set_theme_color(text: str, color: str) -> str:
    if re.search(r'<meta name="theme-color"', text):
        return re.sub(r'<meta name="theme-color" content="[^"]*">', f'<meta name="theme-color" content="{color}">', text)
    return text


def write_look(target: Path, look: str, brand: str, name: str) -> dict:
    colors = palette(look, brand)
    (target / "style.css").write_text(render_css(look, brand), encoding="utf-8", newline="\n")
    (target / "favicon.svg").write_text(favicon_svg(name, colors, look), encoding="utf-8", newline="\n")
    for rel in html_pages(target):
        f = target / rel
        t = f.read_text(encoding="utf-8")
        new = set_theme_color(t, colors["--ground"])
        if new != t:
            f.write_text(new, encoding="utf-8", newline="\n")
    return colors


def cmd_list(_args) -> int:
    for key in ORDER:
        out(f"{key}: {LOOKS[key]['line']}")
    return 0


def cmd_palette(args) -> int:
    colors = palette(args.look, args.brand)
    for k, v in colors.items():
        out(f"{k}: {v}")
    bad = 0
    for fg, bg, ratio, ok in contrast_report(colors):
        out(f"{'OK  ' if ok else 'LOW '} {fg} on {bg}: {ratio} to 1")
        bad += not ok
    return 0 if not bad else 2


def cmd_preview(args) -> int:
    site = site_root(args.site)
    info = load_json(site / "site.json", {}) or {}
    brand = args.brand or info.get("brand_color", "")
    if brand:
        hex_rgb(brand)
    root = site / "drafts" / "looks"
    if root.exists():
        shutil.rmtree(root)
    for look in ORDER:
        target = root / look
        for rel in publishable(site):
            src = site / rel
            dst = target / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        write_look(target, look, brand, info.get("name", ""))
    cells = "\n".join(
        f'    <section class="cell"><h2>{LOOKS[k]["label"]}</h2>'
        f'<iframe src="{k}/index.html" title="{LOOKS[k]["label"]}" loading="lazy"></iframe>'
        f'<a href="{k}/index.html">Open Full Size</a></section>' for k in ORDER)
    compare = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Three Looks</title>
<style>
  body {{ margin: 0; background: #e9e9e6; font: 15px/1.4 'Segoe UI', system-ui, sans-serif; color: #1b1b1b; }}
  .row {{ display: flex; gap: 24px; justify-content: center; padding: 24px; flex-wrap: wrap; }}
  .cell {{ display: flex; flex-direction: column; align-items: center; gap: 10px; }}
  h2 {{ margin: 0; font-size: 18px; }}
  iframe {{ width: 390px; height: 780px; border: 0; border-radius: 18px; background: #fff; box-shadow: 0 10px 30px rgba(0,0,0,.18); }}
  a {{ color: #1b1b1b; font-weight: 600; }}
</style>
</head>
<body>
  <div class="row">
{cells}
  </div>
</body>
</html>
"""
    (root / "compare.html").write_text(compare, encoding="utf-8", newline="\n")
    out(f"Made three previews of their own pages in {root}:")
    for k in ORDER:
        out(f"  {k}: {root / k / 'index.html'}  ({LOOKS[k]['line']})")
    out(f"Side by side at phone size: {root / 'compare.html'}")
    out("Take the screenshots with: shot.py <site folder> --looks, read them, then open compare.html for the owner. "
        "drafts/ never goes online.")
    return 0


def cmd_set(args) -> int:
    site = site_root(args.site)
    info = load_json(site / "site.json", {}) or {}
    brand = args.brand or info.get("brand_color", "")
    if brand:
        hex_rgb(brand)
    old = site / "style.css"
    if old.is_file():
        keep = site / "drafts" / f"style-before-{datetime.now().strftime('%Y%m%d-%H%M%S')}.css"
        keep.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(old, keep)
        out(f"Kept the old stylesheet in {keep}")
    colors = write_look(site, args.look, brand, info.get("name", ""))
    info["look"] = args.look
    info["brand_color"] = brand
    save_json(site / "site.json", info)
    out(f"style.css is now the {LOOKS[args.look]['label']} look, built from brand color {brand or LOOKS[args.look]['default_brand']}.")
    low = [f"{fg} on {bg} {ratio}" for fg, bg, ratio, ok in contrast_report(colors) if not ok]
    out("Every text color passes 4.5 to 1." if not low else "Low contrast: " + ", ".join(low))
    out("Now run shot.py and read the screenshots again before showing the owner.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="The site's three starting looks.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    p = sub.add_parser("palette")
    p.add_argument("--look", choices=ORDER, default="clean")
    p.add_argument("--brand", default="")
    p = sub.add_parser("preview")
    p.add_argument("site")
    p.add_argument("--brand", default="")
    p = sub.add_parser("set")
    p.add_argument("site")
    p.add_argument("look", choices=ORDER)
    p.add_argument("--brand", default="")
    args = ap.parse_args()
    try:
        return {"list": cmd_list, "palette": cmd_palette, "preview": cmd_preview, "set": cmd_set}[args.cmd](args)
    except ValueError as exc:
        out(f"{exc} Give the brand color as # and six letters or numbers, like #1f6f5c.")
        return 2


if __name__ == "__main__":
    run_main(main)
