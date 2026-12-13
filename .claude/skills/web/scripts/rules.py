#!/usr/bin/env python3
"""rules.py: check Google's own pages live, so the checklist this skill uses never goes stale.

    python rules.py check --out web-work/rules-check.json

The checklist in references/google-rules.md was written from Google's pages on the dates listed
below. This reads each page again now and compares: Google's documentation pages carry a "Last
updated" date, and Modern Web Guidance carries a version number. Anything newer than the
checklist is listed, so Claude reads that page before the audit and tells the owner what changed.
It only reads public pages. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import run_main, save_json  # noqa: E402

CHECKLIST_DATE = "2026-12-07"
# name, address, what it is, how to read its date, the date or version the checklist was written from
SOURCES = [
    ("Modern Web Guidance (version)", "https://raw.githubusercontent.com/GoogleChrome/modern-web-guidance/main/package.json",
     "Google Chrome's current rules for how websites are built, kept with the Edge, Firefox and MDN teams", "version", "1.0.3"),
    ("Modern Web Guidance (home)", "https://developer.chrome.com/docs/modern-web-guidance",
     "The guide's home page on Chrome for Developers", "none", ""),
    ("Modern Web Guidance (modernizing old sites)", "https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow",
     "How the guide finds old code in a site that already exists", "updated", "2026-11-10"),
    ("Google Search Essentials", "https://developers.google.com/search/docs/essentials",
     "What makes a page eligible to show in Google Search", "updated", "2025-12-10"),
    ("Search Essentials: technical requirements", "https://developers.google.com/search/docs/essentials/technical",
     "The minimum Google needs from a page to list it", "updated", "2025-12-18"),
    ("Search Essentials: spam policies", "https://developers.google.com/search/docs/essentials/spam-policies",
     "What gets a page ranked lower or dropped", "updated", "2026-11-23"),
    ("SEO Starter Guide", "https://developers.google.com/search/docs/fundamentals/seo-starter-guide",
     "Google's own basics for being found and getting the click", "updated", "2026-12-01"),
    ("Page experience", "https://developers.google.com/search/docs/appearance/page-experience",
     "Speed, phones, security and pop-ups, as Google's ranking systems see them", "updated", "2026-09-22"),
    ("Core Web Vitals", "https://developers.google.com/search/docs/appearance/core-web-vitals",
     "The three speed measures and the lines for good", "updated", "2025-12-10"),
    ("Helpful content", "https://developers.google.com/search/docs/fundamentals/creating-helpful-content",
     "Content written for people first", "updated", "2026-10-05"),
    ("Title links", "https://developers.google.com/search/docs/appearance/title-link",
     "How Google picks the clickable title in results", "updated", "2025-12-10"),
    ("Snippets", "https://developers.google.com/search/docs/appearance/snippet",
     "How Google picks the text under the title", "updated", "2026-04-20"),
    ("Local business details", "https://developers.google.com/search/docs/appearance/structured-data/local-business",
     "Business details in a form Google reads", "updated", "2026-09-08"),
    ("JavaScript and Search", "https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics",
     "How Google reads pages built with scripts", "updated", "2026-03-04"),
]
UPDATED = re.compile(r"Last updated (\d{4}-\d{2}-\d{2}) UTC")


def fetch(url: str) -> tuple:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; WebSkillRules/1.0; reads Google's public guidance)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read(4_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, ""
    except Exception as exc:
        return 0, f"{type(exc).__name__}"


def version_tuple(text: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", text)[:3])


def cmd_check(args) -> int:
    rows, changed, failed = [], [], []
    for name, url, what, how, recorded in SOURCES:
        status, body = fetch(url)
        row = {"name": name, "url": url, "what": what, "checklist_from": recorded, "status": status}
        if status != 200:
            row["state"] = "could not read"
            failed.append(row)
        elif how == "version":
            m = re.search(r'"version"\s*:\s*"([^"]+)"', body)
            row["now"] = m.group(1) if m else ""
            row["state"] = "newer" if (m and version_tuple(m.group(1)) > version_tuple(recorded)) else "same"
        elif how == "updated":
            m = UPDATED.search(body)
            row["now"] = m.group(1) if m else ""
            row["state"] = "newer" if (m and m.group(1) > recorded) else ("same" if m else "no date shown")
        else:
            main = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body))
            row["now"] = hashlib.sha256(main.encode()).hexdigest()[:12]
            row["state"] = "read"
        if row["state"] == "newer":
            changed.append(row)
        rows.append(row)
    data = {"checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "checklist_date": CHECKLIST_DATE,
            "sources": rows, "changed": [r["name"] for r in changed], "unreadable": [r["name"] for r in failed]}
    save_json(args.out, data)
    print(f"Read {len(rows) - len(failed)} of {len(rows)} of Google's pages just now. The checklist was written from them on {CHECKLIST_DATE}.")
    for row in rows:
        now = f", now {row['now']}" if row.get("now") and row["state"] in ("newer", "same") else ""
        print(f"  {row['name']}: {row['state']}{now}")
    if changed:
        print("CHANGED SINCE THE CHECKLIST: " + "; ".join(f"{r['name']} ({r['url']})" for r in changed)
              + ". Read each of these with your web fetch tool before the audit, compare it with references/google-rules.md, "
                "use the newer rule wherever they differ, and tell the owner in one line what changed.")
    else:
        print("UP TO DATE: nothing Google publishes here has changed since the checklist was written.")
    if failed:
        print("Could not read: " + ", ".join(r["name"] for r in failed) + ". Try your web fetch tool on those pages; "
              "if they still fail, say so and use the checklist as written.")
    print(f"Saved to {args.out}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Check Google's pages against the checklist's dates.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    one = sub.add_parser("check")
    one.add_argument("--out", default="web-work/rules-check.json")
    args = ap.parse_args()
    return cmd_check(args)


if __name__ == "__main__":
    run_main(main)
