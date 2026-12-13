#!/usr/bin/env python3
"""compare.py: the before and after page. Checks the rebuilt site against the same rules, measures it
the same way, and puts the old and new pages side by side at phone and laptop size.

    python compare.py --before web-work/findings.json --crawl web-work/crawl.json --site web-work/rebuilt
                      --out web-work/compare.html [--pages 4] [--no-shots]

The rebuilt folder is served on this computer only (127.0.0.1) while it is measured, then the
little server stops. Screenshots go in the page itself, so compare.html is one file that opens
with a double click. Nothing is published. Standard library only, plus Chrome or Edge for the
measuring and the pictures (without one, the rules are still compared).
"""
from __future__ import annotations

import argparse
import base64
import functools
import html
import http.server
import json
import sys
import threading
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import load_json, page_key, run_main, save_json, short_path  # noqa: E402

import crawl as crawler  # noqa: E402
from audit import Audit  # noqa: E402

GROUPS = [("list", "Google Can Find And List It"), ("results", "What Shows In The Search Results"), ("phone", "Fast And Easy On A Phone"),
          ("clear", "Clear For People"), ("code", "Built With Current Code")]


def e(text) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(folder: Path):
    handler = functools.partial(Quiet, directory=str(folder))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


def pairs_from(site: Path, crawl: dict, count: int) -> list:
    """Old address and new file, home first."""
    mapping = (load_json(site / "notes" / "page-map.json", "page map") if (site / "notes" / "page-map.json").is_file() else {}).get("map", {})
    if not mapping:
        mapping = {crawl.get("home_url", ""): "index.html"}
    rows, used = [], set()
    home = page_key(crawl.get("home_url", ""))
    for old, new in sorted(mapping.items(), key=lambda kv: (page_key(kv[0]) != home, kv[1] != "index.html", kv[0])):
        if new == "skip" or new in used or not (site / new).is_file():
            continue
        used.add(new)
        rows.append((old, new))
    return rows[:count]


def shoot(urls: list, folder: Path) -> dict:
    """First screen of each address at phone and laptop width, as small JPEG pictures."""
    try:
        from browser import Browser, find_browser
    except Exception:
        return {}
    exe = find_browser()
    if not exe:
        return {}
    shots = {}
    folder.mkdir(parents=True, exist_ok=True)
    with Browser(exe) as b:
        for width, height, mobile in ((390, 844, True), (1280, 800, False)):
            pg = b.page(width, height, mobile=mobile, scale=1)
            for i, url in enumerate(urls):
                path = folder / f"shot-{i}-{width}.jpg"
                try:
                    pg.go(url, settle=0.8)
                    pg.shot(path, 0, height, fmt="jpeg")
                    shots[(url, width)] = "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode()
                except Exception as exc:
                    print(f"  could not take a picture of {url}: {type(exc).__name__}", flush=True)
            pg.close()
    return shots


def main() -> int:
    ap = argparse.ArgumentParser(description="Before and after.")
    ap.add_argument("--before", default="web-work/findings.json")
    ap.add_argument("--crawl", default="web-work/crawl.json")
    ap.add_argument("--site", default="web-work/rebuilt")
    ap.add_argument("--out", default="web-work/compare.html")
    ap.add_argument("--pages", type=int, default=4)
    ap.add_argument("--no-shots", action="store_true")
    args = ap.parse_args()
    before = load_json(args.before, "findings")
    crawl = load_json(args.crawl, "site read")
    site = Path(args.site).expanduser().resolve()
    if not (site / "index.html").is_file():
        print(f"There is no rebuilt site at {site} yet. Build it first.")
        return 2
    out = Path(args.out).resolve()
    work = out.parent / "compare-shots"
    pairs = pairs_from(site, crawl, max(1, min(8, args.pages)))
    server, base = serve(site)
    try:
        after_crawl = crawler.crawl_folder(site, base)
        save_json(out.parent / "after-crawl.json", after_crawl)
        speed = {"local": [], "google": [], "notes": []}
        if not args.no_shots:
            import speed as speedmod
            urls = [base + "/" + ("" if new == "index.html" else new) for _, new in pairs]
            print("Measuring the rebuilt pages the same way as the old ones...", flush=True)
            speed["local"], note = speedmod.measure_local(urls)
            if note:
                speed["notes"].append(note)
        after = Audit(after_crawl, speed, None, [], site).run().result()
        save_json(out.parent / "after-findings.json", after)
        shots = {}
        if not args.no_shots:
            print("Taking before and after pictures...", flush=True)
            olds = [old for old, _ in pairs]
            news = [base + "/" + ("" if new == "index.html" else new) for _, new in pairs]
            shots = shoot(olds + news, work)
    finally:
        server.shutdown()

    b_rules = {r["id"]: r for r in before.get("rules", [])}
    a_rules = {r["id"]: r for r in after.get("rules", [])}
    fixed = [r for rid, r in a_rules.items() if r["state"] == "pass" and b_rules.get(rid, {}).get("state") == "fail"]
    still = [r for rid, r in a_rules.items() if r["state"] == "fail"]
    b_speed = {page_key(r["url"]): r for r in (before.get("speed") or {}).get("local", []) if not r.get("error")}
    a_speed = {page_key(r["url"]): r for r in speed.get("local", []) if not r.get("error")}
    try:
        rebuilt_link = Path(site / "index.html").relative_to(out.parent).as_posix()
    except ValueError:
        rebuilt_link = (site / "index.html").as_uri()
    try:
        report_link = (out.parent / "web-report.html").relative_to(out.parent).as_posix()
    except ValueError:
        report_link = "web-report.html"
    host = before.get("host", "")

    h = [f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<title>Before And After: {e(host)}</title>
<style>
:root {{ --ground: #f4f3ef; --surface: #fcfcfa; --ink: #1c2321; --muted: #59625f; --line: #e2e0d9; --soft: #eceae4;
  --accent: #0b6e4f; --bad: #b03a26; --good: #2c7a4b; --radius: 12px;
  --font: -apple-system, "Segoe UI", system-ui, Roboto, "Helvetica Neue", Arial, sans-serif; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--ground); color: var(--ink); font: 16px/1.5 var(--font); }}
a {{ color: var(--accent); }}
a:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 3px; border-radius: 4px; }}
.wrap {{ max-width: 1180px; margin: 0 auto; padding: 0 24px; }}
.bar {{ border-bottom: 1px solid var(--line); background: var(--surface); }}
.bar .wrap {{ display: flex; justify-content: space-between; align-items: center; gap: 16px; min-height: 56px; }}
.bar span {{ color: var(--muted); font-size: 13px; white-space: nowrap; }}
.hero {{ display: grid; grid-template-columns: 1fr auto 1fr auto; gap: 24px; align-items: center; margin: 32px 0 24px; padding: 32px;
  background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); }}
.num {{ font-size: 56px; font-weight: 700; line-height: 1; font-variant-numeric: tabular-nums; letter-spacing: -.02em; }}
.num small {{ font-size: 24px; color: var(--muted); font-weight: 600; letter-spacing: 0; }}
.lab {{ font-size: 13px; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); font-weight: 600; margin-bottom: 8px; }}
.after .num {{ color: var(--good); }}
.arrow {{ font-size: 32px; color: var(--muted); }}
.btn {{ display: inline-flex; align-items: center; min-height: 44px; padding: 0 24px; border-radius: 999px; background: var(--accent); color: #fff;
  font-weight: 600; text-decoration: none; white-space: nowrap; }}
h2 {{ font-size: 22px; margin: 48px 0 16px; }}
h3 {{ font-size: 16px; margin: 0 0 12px; }}
.pair {{ background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 24px; margin-bottom: 24px; }}
.pair-head {{ display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; margin-bottom: 16px; }}
.pair-head span {{ color: var(--muted); font-size: 14px; }}
.shots {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
.shot {{ margin: 0; }}
.shot figcaption {{ font-size: 13px; color: var(--muted); font-weight: 600; margin-bottom: 6px; text-transform: uppercase; letter-spacing: .05em; }}
.shot img {{ display: block; width: 100%; height: auto; border: 1px solid var(--line); border-radius: 8px; background: #fff; }}
.phones {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 16px; }}
.phones .shot {{ max-width: 240px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 15px; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); overflow: hidden; }}
th, td {{ text-align: left; padding: 12px 16px; border-bottom: 1px solid var(--line); }}
th {{ font-size: 13px; color: var(--muted); }}
td.n {{ text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }}
.dot {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 6px; background: var(--bad); }}
.dot.ok {{ background: var(--good); }}
.bad {{ color: var(--bad); font-weight: 600; }} .ok {{ color: var(--good); font-weight: 600; }}
footer {{ padding: 32px 0 48px; color: var(--muted); font-size: 13px; }}
@media (max-width: 760px) {{
  .wrap {{ padding: 0 16px; }}
  .hero {{ grid-template-columns: 1fr 1fr; padding: 24px; }}
  .arrow {{ display: none; }}
  .hero .btn {{ grid-column: 1 / -1; justify-content: center; }}
  .num {{ font-size: 44px; }}
  .shots {{ grid-template-columns: 1fr; }}
  .phones {{ grid-template-columns: 1fr 1fr; }}
  .phones .shot {{ max-width: none; }}
  .pair {{ padding: 16px; }}
  th, td {{ padding: 10px 12px; }}
}}
</style>
</head>
<body>
<div class="bar"><div class="wrap"><b>Before And After</b><span>{e(host)}</span></div></div>
<main class="wrap">
<div class="hero">
  <div><div class="lab">Before</div><div class="num">{before.get("passed", 0)}<small> of {before.get("checked", 0)}</small></div></div>
  <div class="arrow" aria-hidden="true">&rarr;</div>
  <div class="after"><div class="lab">Rebuilt</div><div class="num">{after.get("passed", 0)}<small> of {after.get("checked", 0)}</small></div></div>
  <a class="btn" href="{e(rebuilt_link)}">Open The Rebuilt Site</a>
</div>"""]
    for old, new in pairs:
        new_url = base + "/" + ("" if new == "index.html" else new)
        bs, as_ = b_speed.get(page_key(old)), a_speed.get(page_key(new_url))
        speed_line = ""
        if bs and as_ and bs.get("lcp_ms") and as_.get("lcp_ms"):
            speed_line = f"Main content on a phone: {bs['lcp_ms'] / 1000:.1f}s before, {as_['lcp_ms'] / 1000:.1f}s rebuilt"
        h.append(f'<div class="pair"><div class="pair-head"><h3>{e(short_path(old))} &rarr; {e(new)}</h3><span>{e(speed_line)}</span></div><div class="shots">')
        for label, url in (("Before", old), ("Rebuilt", new_url)):
            img = shots.get((url, 1280))
            h.append(f'<figure class="shot"><figcaption>{label}, laptop</figcaption>' + (f'<img src="{img}" alt="{label}: {e(short_path(old))} on a laptop">' if img else "<p>No picture: no browser on this computer.</p>") + "</figure>")
        h.append('</div><div class="phones">')
        for label, url in (("Before", old), ("Rebuilt", new_url)):
            img = shots.get((url, 390))
            if img:
                h.append(f'<figure class="shot"><figcaption>{label}, phone</figcaption><img src="{img}" alt="{label}: {e(short_path(old))} on a phone"></figure>')
        h.append("</div></div>")

    h.append("<h2>Rule By Rule</h2><table><thead><tr><th>Rule</th><th>Before</th><th>Rebuilt</th></tr></thead><tbody>")
    for rid, r in a_rules.items():
        b = b_rules.get(rid, {})
        def cell(x):
            if not x or x.get("state") == "not checked":
                return "Not checked"
            return '<span class="dot ok"></span>Passed' if x["state"] == "pass" else '<span class="dot"></span>Failed'
        h.append(f'<tr><td>{e(r["rule"])}</td><td>{cell(b)}</td><td>{cell(r)}</td></tr>')
    h.append("</tbody></table>")
    if still:
        h.append("<h2>Still To Do</h2><ul>" + "".join(f"<li>{e(r['rule'])}</li>" for r in still) + "</ul>")
    h.append(f'</main><footer><div class="wrap">Rebuilt pages measured from this computer with the same slowed phone connection as the old ones. '
             f'The full list of fixes is in <a href="{e(report_link)}">the report</a>. Nothing has been published.</div></footer></body></html>\n')
    out.write_text("\n".join(h), encoding="utf-8", newline="\n")
    print(f"Before: {before.get('passed')} of {before.get('checked')} rules passed. Rebuilt: {after.get('passed')} of {after.get('checked')}.")
    print(f"Fixed by the rebuild: {len(fixed)} rules. Still failing: " + (", ".join(r["rule"] for r in still) if still else "none") + ".")
    print(f"Wrote {out}")
    print(f"To open it: on Windows  start \"\" \"{out}\"   on a Mac  open \"{out}\"")
    return 0


if __name__ == "__main__":
    run_main(main)
