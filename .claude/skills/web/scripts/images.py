#!/usr/bin/env python3
"""images.py: make the owner's photos ready for the web, and read a logo's main color.

    python images.py add <site folder> <photo or folder> [more...] [--max 1600]
    python images.py logo <site folder> <logo file>

add copies only the photos named (a folder means every JPEG, PNG or WebP in it, not its subfolders)
into <site>/images/, each resized so its longest side is at most --max pixels and saved as a JPEG
small enough for a phone (it aims under 350 KB), with a plain lowercase name. The copy carries no
camera data, so no location from the phone goes online. The originals are never changed.

logo copies the logo into images/ (an SVG as it is, anything else as a PNG at most 512 pixels wide)
and prints its main color, for looks.py --brand.

It uses the Chrome or Edge already on the computer (headless, its own empty profile). On a Mac with
no Chrome or Edge it uses the sips tool that comes with macOS. iPhone HEIC photos open only on a Mac;
on Windows, ask the owner to save them as JPEG first.
"""
from __future__ import annotations

import argparse
import base64
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sitekit import image_size, out, run_main, site_root  # noqa: E402
from browser import Browser, file_url, find_browser  # noqa: E402

PHOTO = {".jpg", ".jpeg", ".png", ".webp"}
TARGET = 350 * 1024

RESIZE = r"""
(async () => {
  const img = document.getElementById('i');
  await img.decode();
  const max = MAXPX, w = img.naturalWidth, h = img.naturalHeight;
  const s = Math.min(1, max / Math.max(w, h));
  const c = document.createElement('canvas');
  c.width = Math.round(w * s); c.height = Math.round(h * s);
  const x = c.getContext('2d');
  x.imageSmoothingQuality = 'high';
  x.fillStyle = '#ffffff'; x.fillRect(0, 0, c.width, c.height);
  x.drawImage(img, 0, 0, c.width, c.height);
  return { w: c.width, h: c.height, q: [0.84, 0.76, 0.68, 0.6].map(q => c.toDataURL('image/jpeg', q)) };
})()
"""

LOGO = r"""
(async () => {
  const img = document.getElementById('i');
  await img.decode();
  const w = img.naturalWidth, h = img.naturalHeight, s = Math.min(1, 512 / w);
  const c = document.createElement('canvas'); c.width = Math.round(w * s); c.height = Math.round(h * s);
  const x = c.getContext('2d'); x.drawImage(img, 0, 0, c.width, c.height);
  const d = x.getImageData(0, 0, c.width, c.height).data, bins = {};
  for (let i = 0; i < d.length; i += 16) {
    const r = d[i], g = d[i + 1], b = d[i + 2], a = d[i + 3];
    if (a < 200) continue;
    const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
    if (mx - mn < 40 || mx < 40 || mn > 225) continue;
    const k = (r >> 4) + ',' + (g >> 4) + ',' + (b >> 4);
    const e = bins[k] || (bins[k] = [0, 0, 0, 0]); e[0] += r; e[1] += g; e[2] += b; e[3]++;
  }
  let best = null; for (const k in bins) if (!best || bins[k][3] > best[3]) best = bins[k];
  const hex = best ? '#' + [0, 1, 2].map(j => Math.round(best[j] / best[3]).toString(16).padStart(2, '0')).join('') : '';
  return { w: c.width, h: c.height, png: c.toDataURL('image/png'), color: hex };
})()
"""


def clean_name(path: Path, taken: set) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", path.stem.lower()).strip("-") or "photo"
    name, n = base, 2
    while name in taken:
        name, n = f"{base}-{n}", n + 1
    taken.add(name)
    return name


def photos_from(args) -> tuple:
    found, skipped = [], []
    for raw in args:
        p = Path(raw).expanduser()
        if p.is_dir():
            for f in sorted(p.iterdir()):
                if f.is_file() and f.suffix.lower() in PHOTO:
                    found.append(f)
                elif f.is_file() and f.suffix.lower() in (".heic", ".heif"):
                    skipped.append(f)
        elif p.is_file():
            (found if p.suffix.lower() in PHOTO or (sys.platform == "darwin" and p.suffix.lower() in (".heic", ".heif"))
             else skipped).append(p)
        else:
            out(f"There is no file or folder at {p}; skipped it.")
    return found, skipped


def holder(tmp: Path, src: Path) -> Path:
    """A throwaway page holding the picture inline, so the browser treats it as the page's own and can redraw it."""
    page = tmp / "_photo.html"
    mime = {".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml", ".gif": "image/gif"}.get(src.suffix.lower(), "image/jpeg")
    data = base64.b64encode(src.read_bytes()).decode()
    page.write_text(f'<!doctype html><html><body style="margin:0"><img id="i" src="data:{mime};base64,{data}"></body></html>',
                    encoding="utf-8")
    return page


def with_browser(exe: str, photos: list, images: Path, maxpx: int) -> list:
    done, taken = [], {p.stem for p in images.glob("*")}
    tmp = images.parent / "notes"
    tmp.mkdir(parents=True, exist_ok=True)
    with Browser(exe) as br:
        page = br.page(800, 600)
        for src in photos:
            name = clean_name(src, taken)
            try:
                page.go(file_url(holder(tmp, src)), settle=0.1)
                r = page.eval(RESIZE.replace("MAXPX", str(int(maxpx))), wait=True)
            except RuntimeError:
                out(f"{src.name}: the browser could not open this picture, so it was skipped. Ask the owner for a JPEG copy.")
                continue
            data = b""
            for uri in r["q"]:
                data = base64.b64decode(uri.split(",", 1)[1])
                if len(data) <= TARGET:
                    break
            dst = images / f"{name}.jpg"
            dst.write_bytes(data)
            done.append((src, dst, r["w"], r["h"], len(data)))
        page.close()
    (tmp / "_photo.html").unlink(missing_ok=True)
    return done


def with_sips(photos: list, images: Path, maxpx: int) -> list:
    done, taken = [], {p.stem for p in images.glob("*")}
    for src in photos:
        dst = images / f"{clean_name(src, taken)}.jpg"
        for q in (80, 70, 60):
            r = subprocess.run(["sips", "-Z", str(maxpx), "-s", "format", "jpeg", "-s", "formatOptions", str(q), str(src),
                                "--out", str(dst)], capture_output=True, text=True)
            if r.returncode != 0 or not dst.is_file() or dst.stat().st_size <= TARGET:
                break
        if dst.is_file():
            w, h = image_size(dst)
            done.append((src, dst, w, h, dst.stat().st_size))
        else:
            out(f"{src.name}: sips could not convert it, so it was skipped.")
    return done


def cmd_add(args) -> int:
    site = site_root(args.site)
    images = site / "images"
    images.mkdir(exist_ok=True)
    photos, skipped = photos_from(args.photos)
    for s in skipped:
        out(f"{s.name}: not a JPEG, PNG or WebP photo" + (" (an iPhone HEIC; ask the owner to save it as JPEG)" if s.suffix.lower()
            in (".heic", ".heif") else "") + ", so it was skipped.")
    if not photos:
        out("No photos to add.")
        return 2
    exe = find_browser()
    heic = [p for p in photos if p.suffix.lower() in (".heic", ".heif")]
    rest = [p for p in photos if p not in heic]
    sips = sys.platform == "darwin" and shutil.which("sips")
    if exe:
        done = with_browser(exe, rest, images, args.max) if rest else []
        if heic and sips:
            done += with_sips(heic, images, args.max)   # browsers cannot open iPhone photos; the Mac's own tool can
    elif sips:
        done = with_sips(photos, images, args.max)
    else:
        out("No Chrome or Edge was found, so the photos were not resized. Installing Google Chrome (free) fixes this. "
            "Nothing was copied, because full-size phone photos would make the site slow.")
        return 3
    for src, dst, w, h, size in done:
        out(f"{src.name} -> images/{dst.name}: {w} by {h} pixels, {size // 1024} KB")
    out(f"Added {len(done)} photo(s). Write each one's alt text from what the owner says is in it, and use "
        "width and height as printed in the img tag.")
    return 0 if done else 1


def cmd_logo(args) -> int:
    site = site_root(args.site)
    src = Path(args.logo).expanduser()
    if not src.is_file():
        out(f"There is no logo file at {src}.")
        return 2
    images = site / "images"
    images.mkdir(exist_ok=True)
    if src.suffix.lower() == ".svg":
        text = src.read_text(encoding="utf-8", errors="replace")
        if re.search(r"<script|\bon\w+\s*=|javascript:", text, re.I):
            out("This SVG logo has script in it, so it was not copied. Ask the owner for a PNG or a clean SVG.")
            return 2
        dst = images / "logo.svg"
        dst.write_text(text, encoding="utf-8")
        colors = [c for c in re.findall(r"#[0-9a-fA-F]{6}\b", text) if c.lower() not in ("#ffffff", "#000000")]
        color = max(set(colors), key=colors.count) if colors else ""
    else:
        exe = find_browser()
        if not exe:
            shutil.copy2(src, images / f"logo{src.suffix.lower()}")
            out(f"Copied the logo as it is to images/logo{src.suffix.lower()}. No browser was found to read its color; "
                "ask the owner for their brand color.")
            return 0
        tmp = site / "notes"
        tmp.mkdir(exist_ok=True)
        with Browser(exe) as br:
            page = br.page(800, 600)
            page.go(file_url(holder(tmp, src)), settle=0.1)
            r = page.eval(LOGO, wait=True)
            page.close()
        (tmp / "_photo.html").unlink(missing_ok=True)
        dst = images / "logo.png"
        dst.write_bytes(base64.b64decode(r["png"].split(",", 1)[1]))
        color = r.get("color", "")
    w, h = image_size(dst)
    out(f"Logo saved as images/{dst.name} ({w} by {h}).")
    out(f"Its main color is {color}. Confirm it with the owner, then use it: looks.py set <site folder> <look> --brand \"{color}\""
        if color else "No clear brand color was found in it; ask the owner for their brand color.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Get the owner's photos and logo ready for the site.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add")
    p.add_argument("site")
    p.add_argument("photos", nargs="+")
    p.add_argument("--max", type=int, default=1600)
    p = sub.add_parser("logo")
    p.add_argument("site")
    p.add_argument("logo")
    args = ap.parse_args()
    return cmd_add(args) if args.cmd == "add" else cmd_logo(args)


if __name__ == "__main__":
    run_main(main)
