#!/usr/bin/env python3
"""report.py: turn findings.json into a page the owner opens in their browser, plus a markdown copy.

    python report.py --findings web-work/findings.json --out web-work [--compare web-work/compare.html]

Writes web-report.html (one file, no scripts, nothing loaded from the internet, so it opens with a
double click and stays private) and web-report.md. Every value from the site is escaped.
Standard library only.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import load_json, run_main, short_path  # noqa: E402

GROUPS = [("list", "Google Can Find And List It"), ("results", "What Shows In The Search Results"), ("phone", "Fast And Easy On A Phone"),
          ("clear", "Clear For People"), ("code", "Built With Current Code")]
NEEDS = {"R21": "A setting at your web host", "R31": "Your words"}

CSS = """
:root {
  --ground: #f4f3ef; --surface: #fcfcfa; --ink: #1c2321; --muted: #59625f; --line: #e2e0d9; --soft: #eceae4;
  --accent: #0b6e4f; --accent-ink: #ffffff; --bad: #b03a26; --good: #2c7a4b; --wait: #9a6a06;
  --s1: 4px; --s2: 8px; --s3: 16px; --s4: 24px; --s5: 32px; --s6: 48px;
  --radius: 12px; --font: -apple-system, "Segoe UI", system-ui, Roboto, "Helvetica Neue", Arial, sans-serif;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--ground); color: var(--ink); font: 16px/1.5 var(--font); }
a { color: var(--accent); }
a:focus-visible, summary:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; border-radius: 4px; }
.wrap { max-width: 1120px; margin: 0 auto; padding: 0 var(--s4); }
.bar { border-bottom: 1px solid var(--line); background: var(--surface); }
.bar .wrap { display: flex; align-items: center; justify-content: space-between; gap: var(--s3); min-height: 56px; }
.bar b { font-size: 15px; letter-spacing: .01em; }
.bar span { color: var(--muted); font-size: 13px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
h1, h2, h3 { margin: 0; line-height: 1.2; }
h2 { font-size: 22px; margin-bottom: var(--s3); }
.hero { display: grid; grid-template-columns: 1fr 1.15fr; gap: var(--s4); margin: var(--s5) 0 var(--s4); }
.card { background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); }
.score { padding: var(--s5); display: flex; flex-direction: column; gap: var(--s3); }
.score .site { color: var(--muted); font-size: 15px; margin: 0; }
.big { font-size: 64px; font-weight: 700; letter-spacing: -.02em; line-height: 1; font-variant-numeric: tabular-nums; }
.big small { font-size: 28px; font-weight: 600; color: var(--muted); letter-spacing: 0; }
.score .label { font-size: 17px; font-weight: 600; margin: 0; }
.meter { display: flex; gap: 3px; height: 10px; }
.meter i { flex: 1; border-radius: 3px; background: var(--bad); opacity: .85; }
.meter i.ok { background: var(--good); }
.meter i.na { background: var(--soft); }
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 0 var(--s4); border-radius: 999px;
       background: var(--accent); color: var(--accent-ink); font-weight: 600; text-decoration: none; align-self: flex-start; }
.first { padding: var(--s5); }
.first h2 { font-size: 15px; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); margin-bottom: var(--s3); }
.first ol { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s3); }
.first li { display: grid; grid-template-columns: 36px 1fr; gap: var(--s3); align-items: start; }
.n { width: 32px; height: 32px; border-radius: 50%; background: var(--soft); display: grid; place-items: center; font-weight: 700;
     font-variant-numeric: tabular-nums; font-size: 15px; }
.first li:first-child .n { background: var(--accent); color: var(--accent-ink); }
.first strong { display: block; font-size: 17px; line-height: 1.3; }
.first p { margin: var(--s1) 0 0; color: var(--muted); font-size: 15px; }
.away { padding: var(--s4) var(--s5); margin: var(--s5) 0 0; border-left: 4px solid var(--wait); }
.away h2 { font-size: 18px; margin-bottom: var(--s2); }
.away p { margin: 0 0 var(--s2); max-width: 75ch; }
.away p:last-child { margin-bottom: 0; color: var(--muted); }
.groups { display: grid; grid-template-columns: repeat(5, 1fr); gap: var(--s3); margin-bottom: var(--s6); }
.group { padding: var(--s3); }
.group b { display: block; font-size: 14px; line-height: 1.3; min-height: 36px; }
.group span { display: block; margin-top: var(--s2); font-size: 26px; font-weight: 700; font-variant-numeric: tabular-nums; }
.group span small { font-size: 14px; color: var(--muted); font-weight: 600; }
section.block { margin-bottom: var(--s6); }
.fixes { list-style: none; margin: 0; padding: 0; }
.fix { border-bottom: 1px solid var(--line); }
.fix:last-child { border-bottom: 0; }
.fix summary { list-style: none; cursor: pointer; display: grid; grid-template-columns: 40px 1fr auto auto; gap: var(--s3);
               align-items: center; padding: var(--s3) var(--s4); min-height: 60px; }
.fix summary::-webkit-details-marker { display: none; }
.fix .n { width: 30px; height: 30px; font-size: 14px; }
.fix .t { font-weight: 600; font-size: 16px; }
.fix .t small { display: block; color: var(--muted); font-weight: 400; font-size: 13px; margin-top: 2px; }
.tag { font-size: 13px; color: var(--muted); white-space: nowrap; }
.tag.re { color: var(--good); }
.tag.you { color: var(--wait); }
.more { font-size: 13px; color: var(--accent); white-space: nowrap; }
.rest > summary { list-style: none; cursor: pointer; padding: var(--s3) var(--s4); color: var(--accent); font-weight: 600; border-top: 1px solid var(--line); }
.rest > summary::-webkit-details-marker { display: none; }
.rest[open] > summary { display: none; }
details[open] .more { visibility: hidden; }
.body { padding: 0 var(--s4) var(--s4) calc(40px + var(--s4) + var(--s3)); color: var(--ink); }
.body p { margin: 0 0 var(--s2); max-width: 70ch; }
.body .how { color: var(--muted); }
.body ul { margin: var(--s2) 0; padding-left: 18px; color: var(--muted); font-size: 14px; }
.body .src { font-size: 13px; color: var(--muted); }
.dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 6px; vertical-align: 1px; background: var(--bad); }
.dot.pass { background: var(--good); }
.dot.na { background: #a9aca6; }
table { width: 100%; border-collapse: collapse; font-size: 15px; }
th, td { text-align: left; padding: 12px var(--s3); border-bottom: 1px solid var(--line); vertical-align: top; }
th { font-size: 13px; color: var(--muted); font-weight: 600; white-space: nowrap; }
tr:last-child td { border-bottom: 0; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
td.page { max-width: 340px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.bad { color: var(--bad); font-weight: 600; }
.ok { color: var(--good); }
.rules { columns: 2; column-gap: var(--s4); }
.rgroup { break-inside: avoid; margin-bottom: var(--s4); padding: var(--s3) var(--s4); }
.rgroup h3 { font-size: 15px; margin-bottom: var(--s2); }
.rgroup ul { list-style: none; margin: 0; padding: 0; }
.rgroup li { display: flex; justify-content: space-between; gap: var(--s3); padding: 6px 0; font-size: 14px; border-top: 1px solid var(--soft); }
.rgroup li:first-child { border-top: 0; }
.rgroup li span:last-child { color: var(--muted); white-space: nowrap; font-variant-numeric: tabular-nums; }
.notes { margin: 0; padding-left: 18px; color: var(--muted); }
.notes li { margin-bottom: var(--s2); }
.sources { font-size: 13px; color: var(--muted); }
.sources a { color: var(--muted); }
footer { padding: var(--s5) 0 var(--s6); color: var(--muted); font-size: 13px; }
@media (max-width: 900px) {
  .hero { grid-template-columns: 1fr; }
  .groups { grid-template-columns: repeat(2, 1fr); }
  .rules { columns: 1; }
}
@media (max-width: 640px) {
  .wrap { padding: 0 var(--s3); }
  .score, .first { padding: var(--s4); }
  .big { font-size: 52px; }
  .groups { grid-template-columns: 1fr; gap: 0; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); }
  .group { border: 0; border-radius: 0; border-top: 1px solid var(--soft); display: flex; justify-content: space-between; align-items: center; padding: 12px var(--s3); }
  .group:first-child { border-top: 0; }
  .group b { min-height: 0; }
  .group span { margin: 0; font-size: 18px; white-space: nowrap; }
  .fix summary { grid-template-columns: 34px 1fr; padding: var(--s3); row-gap: 4px; }
  .fix summary .tag { grid-column: 2; }
  .fix summary .more { display: none; }
  .body { padding: 0 var(--s3) var(--s3) var(--s3); }
  table.speed thead { display: none; }
  table.speed tr { display: block; padding: var(--s3); border-bottom: 1px solid var(--line); }
  table.speed td { display: flex; justify-content: space-between; border: 0; padding: 3px 0; }
  table.speed td::before { content: attr(data-label); color: var(--muted); font-size: 13px; }
  table.speed td.page { max-width: none; font-weight: 600; }
  table.speed td.page::before { content: none; }
}
"""


def e(text) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def safe_href(url: str) -> str:
    return e(url) if str(url).lower().startswith(("http://", "https://")) else "#"


def tag_for(f: dict) -> tuple:
    if f["rule"] in NEEDS:
        return "you", NEEDS[f["rule"]]
    return ("re", "Fixed in the rebuild") if f.get("fixed_in_rebuild") else ("you", "Needs you")


def pages_line(f: dict) -> str:
    if not f.get("count"):
        return "Whole site"
    return f"{f['count']} page" + ("" if f["count"] == 1 else "s") + (", home page included" if f.get("home") else "")


def render(data: dict, compare: str = "") -> tuple:
    findings = data.get("findings", [])
    rules = data.get("rules", [])
    host = data.get("host") or urlsplit(data.get("site", "")).netloc
    checked, passed = data.get("checked", 0), data.get("passed", 0)
    rc = data.get("rules_check") or {}
    when = (data.get("read_at") or "")[:10]
    top = findings[:3]
    unchecked = sum(1 for r in rules if r["state"] == "not checked")
    label = "Of Google's rules passed" if not unchecked else f"Of the {checked} rules I could check. {unchecked} not checked"
    away = data.get("turned_away") or {}
    away_card = ""
    if away:
        how = e(away.get("how") or "refused this skill's reader")
        reader = e(away.get("reader") or "WebSkillCrawler")
        browser = ", plus speed in a real browser" if data.get("with_local_speed") else ""
        read_n = data.get("pages_checked", 0)
        away_card = (f'<div class="card away">\n  <h2>Your Site Turned My Reader Away</h2>\n'
                     f"  <p>{e(host)} {how}. That is your site's own rule for automated readers, set by your host or a security setting, "
                     f"so I did not get round it. I read {read_n} main pages with Claude's own web reader instead and checked what their words show{browser}.</p>\n"
                     f"  <p>Not checked: {unchecked} rules that need the page code or the whole site. Let the reader named {reader} in, "
                     "and run the check again to get all of them.</p>\n</div>\n")
    meter = "".join(f'<i class="{"ok" if r["state"] == "pass" else "na" if r["state"] == "not checked" else ""}"></i>' for r in rules)
    h = [f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<title>Website Check: {e(host)}</title>
<style>{CSS}</style>
</head>
<body>
<div class="bar"><div class="wrap"><b>Website Check</b><span>{e(host)} &middot; read {e(when)}</span></div></div>
<main class="wrap">
{away_card}<div class="hero">
  <div class="card score">
    <p class="site">{e(host)}</p>
    <div class="big">{passed}<small> of {checked}</small></div>
    <p class="label">{label}</p>
    <div class="meter" aria-hidden="true">{meter}</div>"""]
    if compare:
        h.append(f'    <a class="btn" href="{e(compare)}">See The Rebuilt Site</a>')
    h.append("""  </div>
  <div class="card first">
    <h2>Fix First</h2>
    <ol>""")
    for i, f in enumerate(top, 1):
        stake = f" About {f['clicks_at_stake']:,} clicks a month at stake, an estimate." if f.get("clicks_at_stake") else ""
        h.append(f'      <li><span class="n">{i}</span><div><strong>{e(f["title"])}</strong><p>{e(f["group_name"])}. {e(pages_line(f))}.{e(stake)}</p></div></li>')
    if not top:
        h.append('      <li><span class="n">1</span><div><strong>Nothing to fix</strong><p>Every rule checked passed.</p></div></li>')
    h.append("""    </ol>
  </div>
</div>
<div class="groups">""")
    for gid, gname in GROUPS:
        rs = [r for r in rules if r["group"] == gid and r["state"] != "not checked"]
        ok = sum(1 for r in rs if r["state"] == "pass")
        count = f"{ok}<small> of {len(rs)}</small>" if rs else "<small>Not checked</small>"
        h.append(f'  <div class="card group"><b>{e(gname)}</b><span>{count}</span></div>')
    h.append("</div>")

    h.append('<section class="block"><h2>Every Fix, Ranked</h2><div class="card"><ol class="fixes">')
    for i, f in enumerate(findings, 1):
        if i == 11:
            h.append(f'</ol><details class="rest"><summary>Show {len(findings) - 10} more fixes</summary><ol class="fixes" start="11">')
        cls, label = tag_for(f)
        stake = f"About {f['clicks_at_stake']:,} clicks a month at stake, an estimate: {f['basis']}." if f.get("clicks_at_stake") else ""
        traffic = f"These pages get about {f['traffic']:,} clicks a month now." if f.get("traffic") else ""
        pages = "".join(f"<li>{e(short_path(u))}</li>" for u in f.get("pages", [])[:12])
        more = f"<li>and {f['count'] - 12} more</li>" if f.get("count", 0) > 12 else ""
        h.append(f"""  <li class="fix"><details>
    <summary><span class="n">{i}</span><span class="t">{e(f["title"])}<small>{e(f["group_name"])} &middot; {e(pages_line(f))}</small></span><span class="tag {cls}">{e(label)}</span><span class="more">Details</span></summary>
    <div class="body">
      <p>{e(f["why"])}</p>
      <p class="how">{e(f["fix"])}</p>
      {f"<p>{e(stake)}</p>" if stake else ""}{f"<p>{e(traffic)}</p>" if traffic else ""}
      {f"<ul>{pages}{more}</ul>" if pages else ""}
      <p class="src">Rule {e(f["rule"])}, from <a href="{safe_href(f["source_url"])}">{e(f["source"])}</a></p>
    </div>
  </details></li>""")
    if not findings:
        h.append('  <li class="fix"><details><summary><span class="n">0</span><span class="t">Nothing to fix</span></summary></details></li>')
    h.append("</ol>" + ("</details>" if len(findings) > 10 else "") + "</div></section>")

    local = [r for r in (data.get("speed") or {}).get("local", []) if not r.get("error")]
    google = {r["url"]: r for r in (data.get("speed") or {}).get("google", []) if not r.get("error")}
    if local or google:
        h.append('<section class="block"><h2>Speed On A Phone</h2><div class="card"><table class="speed"><thead><tr>'
                 '<th>Page</th><th class="num">Main content</th><th class="num">Jumps</th><th class="num">Download</th><th>Fits a phone</th>'
                 + ('<th class="num">Google score</th>' if google else "") + "</tr></thead><tbody>")
        for r in local or [{"url": u} for u in google]:
            g = google.get(r["url"], {})
            lcp = r.get("lcp_ms")
            lcp_html = f'<span class="{"bad" if lcp and lcp > 2500 else "ok"}">{lcp / 1000:.1f}s</span>' if lcp else "-"
            cls_v = r.get("cls")
            cls_html = f'<span class="{"bad" if cls_v and cls_v > 0.1 else "ok"}">{cls_v:.2f}</span>' if cls_v is not None else "-"
            size = f"{r['bytes'] / 1_000_000:.1f} MB" if r.get("bytes") else "-"
            fits = ("Yes" if r.get("fits_phone") else '<span class="bad">No</span>') if "fits_phone" in r else "-"
            perf = (g.get("scores") or {}).get("performance")
            h.append(f'<tr><td class="page" data-label="Page">{e(short_path(r["url"]))}</td><td class="num" data-label="Main content">{lcp_html}</td>'
                     f'<td class="num" data-label="Jumps">{cls_html}</td><td class="num" data-label="Download">{e(size)}</td><td data-label="Fits a phone">{fits}</td>'
                     + (f'<td class="num" data-label="Google score">{e(perf) if perf is not None else "-"}</td>' if google else "") + "</tr>")
        h.append("</tbody></table></div></section>")

    h.append('<section class="block"><h2>Every Rule</h2><div class="rules">')
    for gid, gname in GROUPS:
        rs = [r for r in rules if r["group"] == gid]
        h.append(f'<div class="card rgroup"><h3>{e(gname)}</h3><ul>')
        for r in rs:
            state = r["state"]
            dot = "pass" if state == "pass" else "na" if state == "not checked" else ""
            word = {"pass": "Passed", "fail": "Failed", "not checked": "Not checked"}[state]
            count = f'{r["failing"]} of {r["of"]}' if state == "fail" and r.get("of", 0) and r["of"] > 1 else word
            h.append(f'<li><span><span class="dot {dot}"></span>{e(r["rule"])}</span><span>{e(count)}</span></li>')
        h.append("</ul></div>")
    h.append("</div></section>")

    notes = [n for n in data.get("notes", []) if n and "look empty without JavaScript" not in n]
    if away:
        notes.insert(0, f"{host} turned this skill's reader away, so the page code, speed scores from the code, Google's code scan and the full site were not checked. Each rule says Not checked.")
    if not data.get("with_search_console"):
        notes.append("No Search Console numbers, so fixes are ranked by how much each kind of problem costs a click, not by your own traffic.")
    if not data.get("with_google_speed"):
        notes.append("Speed was measured on this computer, once per page, the way Google's lab test does it. Google's own scores and real visitors' speed come with a free PageSpeed key.")
    if not data.get("with_google_scan") and not away:
        notes.append("Google's own scanner for old code needs Node.js, so only the old patterns this check reads itself are listed.")
    if data.get("capped"):
        notes.append("The site has more pages than this read; the rest were not checked.")
    h.append('<section class="block"><h2>What This Could Not See</h2><ul class="notes">' + "".join(f"<li>{e(n)}</li>" for n in notes) + "</ul></section>")

    srcs = rc.get("sources") or []
    if srcs:
        when_rules = rc.get("checked_at", "")
        items = []
        for s in srcs:
            date = f" ({s['now']})" if s.get("now") and re.match(r"\d{4}-\d{2}-\d{2}$|\d+\.\d+", s.get("now", "")) else ""
            items.append(f'<a href="{safe_href(s["url"])}">{e(s["name"])}</a>{e(date)}')
        h.append(f'<section class="block sources"><h2>Google\'s Rules, Read Live {e(when_rules[:10])}</h2><p>' + " &middot; ".join(items) + "</p></section>")
    h.append('</main>\n<footer><div class="wrap">Estimates are for putting fixes in order, not promises of traffic or rankings. Google says meeting its rules makes a page eligible, not guaranteed.</div></footer>\n</body>\n</html>\n')

    md = [f"# Website Check: {host}", "", f"Read {when}. **{passed} of {checked}** of Google's rules passed" + (f", {unchecked} not checked." if unchecked else "."), ""]
    if away:
        md += [f"**Your site turned my reader away:** {host} {away.get('how', '')}. I read the main pages with Claude's own web reader instead. "
               f"{unchecked} rules need the page code or the whole site and were not checked. Let the reader named {away.get('reader', 'WebSkillCrawler')} in and run it again for all of them.", ""]
    md += ["## Fix First", ""]
    for i, f in enumerate(findings, 1):
        cls, label = tag_for(f)
        md.append(f"{i}. **{f['title']}** ({f['group_name']}, {pages_line(f)}, {label.lower()}). {f['why']} Fix: {f['fix']}"
                  + (f" About {f['clicks_at_stake']:,} clicks a month at stake, an estimate." if f.get("clicks_at_stake") else "")
                  + f" Source: {f['source']}, {f['source_url']}")
    md += ["", "## Every Rule", ""]
    for gid, gname in GROUPS:
        md.append(f"### {gname}")
        for r in [r for r in rules if r["group"] == gid]:
            md.append(f"- {r['id']} {r['rule']}: {r['state']}" + (f", {r['failing']} of {r['of']}" if r["state"] == "fail" else ""))
        md.append("")
    md += ["## What This Could Not See", ""] + [f"- {n}" for n in notes] + [""]
    return "\n".join(h), "\n".join(md)


def main() -> int:
    ap = argparse.ArgumentParser(description="Write the report page.")
    ap.add_argument("--findings", default="web-work/findings.json")
    ap.add_argument("--out", default="web-work")
    ap.add_argument("--compare", default="", help="the before and after page, linked from the report")
    args = ap.parse_args()
    data = load_json(args.findings, "findings")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    compare = ""
    if args.compare:
        c = Path(args.compare).resolve()
        try:
            compare = c.relative_to(out.resolve()).as_posix()
        except ValueError:
            compare = c.as_uri()
    page, md = render(data, compare)
    (out / "web-report.html").write_text(page, encoding="utf-8", newline="\n")
    (out / "web-report.md").write_text(md, encoding="utf-8", newline="\n")
    print(f"Wrote {out / 'web-report.html'} and {out / 'web-report.md'}.")
    print(f"To open it: on Windows  start \"\" \"{(out / 'web-report.html').resolve()}\"   on a Mac  open \"{(out / 'web-report.html').resolve()}\"")
    return 0


if __name__ == "__main__":
    run_main(main)
