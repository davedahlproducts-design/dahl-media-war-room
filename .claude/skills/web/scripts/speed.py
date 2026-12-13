#!/usr/bin/env python3
"""speed.py: how fast the most important pages load on a phone, and whether they fit its screen.

    python speed.py --crawl web-work/crawl.json --out web-work/speed.json [--pages 5] [--no-google]
    python speed.py --url https://example.com/ --out web-work/speed.json

Two ways, both free:

1. On this computer. Chrome or Edge opens each page with no window, the size of a phone, on a
   slowed connection (the one Google's lab test uses) and a processor slowed to half speed. It records how
   long the main content takes to appear, how much the page jumps while loading, how much it
   downloads, whether it fits the phone screen, and how many words show once scripts have run.
   One load each, so treat a number near a line as near it, not over it.
2. From Google. With a free PageSpeed Insights key in the key file (PAGESPEED_API_KEY), each page
   is also run on Google's own servers: Google's scores, its list of failed checks, and, for
   pages with enough visitors, real visitors' speed from Chrome users.

It only reads. Standard library only, plus the browser already on the computer.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import die, load_json, page_key, read_keys, run_main, save_json  # noqa: E402

PSI = os.environ.get("WEB_PSI_API", "https://www.googleapis.com/pagespeedonline/v5/runPagespeed")
PHONE = {"width": 412, "height": 823, "scale": 1.75}
# Google's lab test for phones uses this slow 4G connection. Its processor slowdown is calibrated per machine;
# half speed here, because a computer busy with other work slows it further and would make every site look slow.
NETWORK = {"offline": False, "latency": 150, "downloadThroughput": 1.6 * 1024 * 1024 / 8, "uploadThroughput": 750 * 1024 / 8}
CPU_SLOWDOWN = 2
GOOD = {"lcp_ms": 2500, "cls": 0.1, "inp_ms": 200}
CHALLENGE = re.compile(r"(Just a moment|Attention Required|Access denied|captcha|Security check)", re.I)

OBSERVE = r"""
(() => {
  window.__webskill = {lcp: 0, cls: 0, long: 0, fcp: 0};
  try {
    new PerformanceObserver(l => { for (const e of l.getEntries()) window.__webskill.lcp = e.renderTime || e.loadTime || e.startTime; })
      .observe({type: 'largest-contentful-paint', buffered: true});
    new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__webskill.cls += e.value; })
      .observe({type: 'layout-shift', buffered: true});
    new PerformanceObserver(l => { for (const e of l.getEntries()) window.__webskill.long += Math.max(0, e.duration - 50); })
      .observe({type: 'longtask', buffered: true});
    new PerformanceObserver(l => { for (const e of l.getEntries()) if (e.name === 'first-contentful-paint') window.__webskill.fcp = e.startTime; })
      .observe({type: 'paint', buffered: true});
  } catch (e) {}
})();
"""

READ = r"""
(() => {
  const w = window.__webskill || {};
  const body = document.body ? document.body.innerText || '' : '';
  const doc = document.documentElement;
  return {
    lcp_ms: Math.round(w.lcp || 0), cls: Math.round((w.cls || 0) * 1000) / 1000, blocking_ms: Math.round(w.long || 0),
    fcp_ms: Math.round(w.fcp || 0),
    words: (body.match(/[^\s]+/g) || []).length,
    title: document.title || '', h1: document.querySelectorAll('h1').length,
    fits_phone: doc.scrollWidth <= window.innerWidth + 2 && window.innerWidth < 600, page_width: doc.scrollWidth,
    layout_width: window.innerWidth,
    small_text: [...document.querySelectorAll('p, li, td, a, span')].slice(0, 400)
      .filter(e => e.innerText && e.innerText.trim().length > 20 && parseFloat(getComputedStyle(e).fontSize) < 12).length,
    dom_nodes: document.getElementsByTagName('*').length
  };
})()
"""


def pick_pages(crawl: dict, count: int) -> list:
    """The home page, then the pages the site links to most."""
    pages = [p for p in crawl.get("pages", []) if p.get("status") == 200 and "html" in (p.get("content_type") or "html")
             and not p.get("redirect_chain") and not p.get("noindex")]
    home = page_key(crawl.get("home_url", ""))
    pages.sort(key=lambda p: (page_key(p["url"]) != home, not p.get("needs_javascript"), -p.get("inbound_links", 0), len(p["url"])))
    keys = {page_key(p["url"]) for p in pages}
    # /index.html is usually the same page as the folder address above it, so measure it once.
    pages = [p for p in pages if not (p["url"].endswith("/index.html") and page_key(p["url"][: -len("index.html")]) in keys)]
    return [p.get("final_url") or p["url"] for p in pages[:count]]


def measure_local(urls: list, deadline: float = 0, done: list | None = None) -> tuple:
    try:
        from browser import Browser, find_browser
    except Exception:
        return [], "the browser helper is missing, so the speed check on this computer was skipped"
    exe = find_browser()
    if not exe:
        return [], "no Chrome or Edge was found on this computer, so the speed check on this computer was skipped"
    results = list(done or [])
    try:
        with Browser(exe) as b:
            for url in urls:
                if any(r.get("url") == url for r in results):
                    continue
                if deadline and time.monotonic() > deadline:
                    return results, "NOT FINISHED"
                print(f"Loading {url} as a phone on a slowed connection...", flush=True)
                try:
                    results.append(load_one(b, url))
                except Exception as exc:  # one bad page must not stop the rest
                    results.append({"url": url, "error": f"{type(exc).__name__}: {str(exc)[:160]}"})
    except RuntimeError as exc:
        return results, f"the browser would not start ({exc})"
    return results, ""


def load_one(b, url: str) -> dict:
    target = b.call("Target.createTarget", {"url": "about:blank"})["targetId"]
    session = b.call("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
    try:
        for method, params in (("Page.enable", {}), ("Network.enable", {}), ("Runtime.enable", {}),
                               ("Network.setCacheDisabled", {"cacheDisabled": True}),
                               ("Emulation.setDeviceMetricsOverride", {"width": PHONE["width"], "height": PHONE["height"],
                                                                       "deviceScaleFactor": PHONE["scale"], "mobile": True}),
                               ("Network.emulateNetworkConditions", NETWORK),
                               ("Emulation.setCPUThrottlingRate", {"rate": CPU_SLOWDOWN}),
                               ("Page.addScriptToEvaluateOnNewDocument", {"source": OBSERVE})):
            b.call(method, params, session)
        b.events.clear()
        start = time.monotonic()
        nav = b.call("Page.navigate", {"url": url}, session)
        if nav.get("errorText"):
            return {"url": url, "error": f"the page did not open ({nav['errorText']})"}
        seen = list(b.events)
        b.events.clear()
        loaded = pump(b, seen, "Page.loadEventFired", session, 60)
        load_s = time.monotonic() - start
        # Let late content and layout shifts happen, as a visitor would see them.
        pump(b, seen, "", session, 3)
        r = b.call("Runtime.evaluate", {"expression": READ, "returnByValue": True}, session)
        seen += b.events
        b.events.clear()
        data = r.get("result", {}).get("value") or {}
        sizes, kinds, requests, doc_status = {}, {}, 0, 0
        for ev in seen:
            if ev.get("sessionId") != session:
                continue
            m, p = ev.get("method"), ev.get("params", {})
            if m == "Network.responseReceived":
                if p.get("type") == "Document" and not doc_status:
                    doc_status = int((p.get("response") or {}).get("status") or 0)
                requests += 1
                kinds[p.get("requestId")] = (p.get("type") or "Other").lower()
            elif m == "Network.loadingFinished":
                sizes[p.get("requestId")] = p.get("encodedDataLength", 0)
        by_kind = {}
        for rid, size in sizes.items():
            kind = kinds.get(rid, "other")
            by_kind[kind] = by_kind.get(kind, 0) + int(size or 0)
        total = sum(by_kind.values())
        if doc_status in (401, 403, 429, 503) or CHALLENGE.search(data.get("title") or ""):
            return {"url": url, "turned_away": True, "status": doc_status,
                    "error": f"the site turned the browser away too ({'status ' + str(doc_status) if doc_status in (401, 403, 429, 503) else 'a robot check page'})"}
        return {"url": url, "doc_status": doc_status, "loaded": bool(loaded), "load_seconds": round(load_s, 1), **data,
                "bytes": total, "bytes_by_kind": by_kind, "requests": requests,
                "lcp_ok": bool(data.get("lcp_ms")) and data["lcp_ms"] <= GOOD["lcp_ms"],
                "cls_ok": data.get("cls", 0) <= GOOD["cls"]}
    finally:
        try:
            b.call("Target.closeTarget", {"targetId": target})
        except Exception:
            pass


def pump(b, sink: list, until: str, session: str, seconds: float) -> bool:
    """Read the browser's messages into sink for a while; stop early when `until` arrives."""
    import socket
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        b.ws.sock.settimeout(max(0.2, deadline - time.monotonic()))
        try:
            msg = json.loads(b.ws.recv())
        except (socket.timeout, TimeoutError):
            return False
        sink.append(msg)
        if until and msg.get("method") == until and msg.get("sessionId") == session:
            return True
    return False


def measure_google(urls: list, key: str) -> tuple:
    results, problem = [], ""
    for url in urls:
        query = [("url", url), ("strategy", "mobile"), ("key", key)] + [("category", c) for c in ("performance", "seo", "accessibility", "best-practices")]
        address = PSI + "?" + urllib.parse.urlencode(query)
        print(f"Asking Google's PageSpeed for {url}...", flush=True)
        try:
            req = urllib.request.Request(address, headers={"User-Agent": "web-skill/1.0"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as err:
            code = err.code
            if code in (400, 403):
                problem = ("Google refused the PageSpeed key (status %d). Check it is the whole key, that the PageSpeed Insights API "
                           "is turned on for its project, and that the key is allowed to use it. references/pagespeed-key.md has the clicks." % code)
                break
            if code == 429:
                problem = "Google's PageSpeed said the key has used its limit for now. Try again later; the check on this computer still counts."
                break
            results.append({"url": url, "error": f"Google answered with status {code}"})
            continue
        except Exception as exc:
            results.append({"url": url, "error": f"could not reach Google's PageSpeed ({type(exc).__name__})"})
            continue
        results.append(read_psi(url, data))
    return results, problem


def read_psi(url: str, data: dict) -> dict:
    lh = data.get("lighthouseResult") or {}
    cats = lh.get("categories") or {}
    audits = lh.get("audits") or {}
    scores = {k: round((v.get("score") or 0) * 100) for k, v in cats.items() if isinstance(v, dict)}
    failed = []
    for cat_id in ("seo", "accessibility", "best-practices", "performance"):
        for ref in (cats.get(cat_id) or {}).get("auditRefs", []):
            a = audits.get(ref.get("id")) or {}
            if a.get("score") is not None and a.get("score") < 0.9 and a.get("scoreDisplayMode") in ("binary", "numeric", "metricSavings"):
                failed.append({"category": cat_id, "id": ref.get("id"), "title": a.get("title", "")[:140]})
    def metric(name):
        v = (audits.get(name) or {}).get("numericValue")
        return round(v, 3) if isinstance(v, (int, float)) else None
    field = {}
    for key, value in ((data.get("loadingExperience") or {}).get("metrics") or {}).items():
        field[key.lower()] = {"p75": value.get("percentile"), "rating": value.get("category")}
    return {"url": url, "scores": scores, "lab": {"lcp_ms": metric("largest-contentful-paint"), "cls": metric("cumulative-layout-shift"),
            "blocking_ms": metric("total-blocking-time")}, "field": field,
            "field_overall": (data.get("loadingExperience") or {}).get("overall_category"), "failed": failed[:40]}


def main() -> int:
    ap = argparse.ArgumentParser(description="Measure how the main pages load on a phone.")
    ap.add_argument("--crawl", default="")
    ap.add_argument("--url", action="append", default=[])
    ap.add_argument("--out", default="web-work/speed.json")
    ap.add_argument("--pages", type=int, default=5, help="how many pages, home first; default 5, at most 20")
    ap.add_argument("--no-google", action="store_true", help="skip Google's PageSpeed even if a key is set")
    ap.add_argument("--no-local", action="store_true", help="skip the check on this computer")
    ap.add_argument("--max-seconds", type=int, default=100, help="stop and save after this long; run again with --resume")
    ap.add_argument("--resume", action="store_true", help="carry on from the pages already measured")
    args = ap.parse_args()
    deadline = time.monotonic() + args.max_seconds if args.max_seconds else 0
    before = load_json(args.out, "speed results") if (args.resume and Path(args.out).is_file()) else {}
    count = max(1, min(20, args.pages))
    urls = list(args.url)
    if args.crawl:
        urls += [u for u in pick_pages(load_json(args.crawl, "site read"), count) if u not in urls]
    urls = urls[:count]
    if not urls:
        die("There is no page to measure. Read the site first with crawl.py, or give --url.")
    out = {"measured_at": time.strftime("%Y-%m-%d %H:%M"), "phone": PHONE, "network": "slow 4G, 150 ms delay, 1.6 Mbps",
           "cpu_slowdown": CPU_SLOWDOWN, "good": GOOD, "local": [], "google": [], "notes": []}
    unfinished = False
    if not args.no_local:
        out["local"], note = measure_local(urls, deadline, before.get("local"))
        if note == "NOT FINISHED":
            unfinished = True
        elif note:
            out["notes"].append(note)
    key = read_keys().get("PAGESPEED_API_KEY", "")
    if args.no_google:
        pass
    elif unfinished:
        out["google"] = before.get("google", [])
    elif key:
        out["google"], note = measure_google([u for u in urls if not any(r.get("url") == u and not r.get("error") for r in before.get("google", []))], key)
        out["google"] = [r for r in before.get("google", []) if not r.get("error")] + out["google"]
        if note:
            out["notes"].append(note)
    else:
        out["notes"].append("No PageSpeed key is set, so Google's own scores and real visitors' speed are not in this run. "
                            "A free key adds them (references/pagespeed-key.md).")
    save_json(args.out, out)
    if out["local"] and all(r.get("turned_away") for r in out["local"]):
        out["notes"].append("The site turned the browser away too, so speed was not measured on this computer. "
                            "A PageSpeed key measures from Google's own servers instead.")
    elif any(r.get("turned_away") for r in out["local"]):
        out["notes"].append("The site turned the browser away on some pages, so those were not measured.")
    save_json(args.out, out)
    for row in out["local"]:
        if row.get("error"):
            print(f"  {row['url']}: {row['error']}")
            continue
        print(f"  {row['url']}: main content after {row.get('lcp_ms', 0) / 1000:.1f}s (good is under 2.5s), jumps {row.get('cls', 0)} "
              f"(good is under 0.1), {row.get('bytes', 0) / 1_000_000:.1f} MB, {row.get('requests', 0)} files, "
              + ("fits a phone" if row.get("fits_phone") else f"wider than a phone ({row.get('page_width')} px)"))
    for row in out["google"]:
        if row.get("error"):
            print(f"  Google, {row['url']}: {row['error']}")
        else:
            print(f"  Google, {row['url']}: " + ", ".join(f"{k} {v}" for k, v in row["scores"].items())
                  + (f"; real visitors: {row['field_overall'].lower()}" if row.get("field_overall") else "; not enough real visitors for Google to say"))
    for note in out["notes"]:
        print(note)
    print(f"Saved to {args.out}")
    if unfinished:
        print(f"SPEED NOT FINISHED: {len(out['local'])} of {len(urls)} pages measured. Run the same command again with --resume.")
    else:
        print("SPEED FINISHED.")
    return 0


if __name__ == "__main__":
    run_main(main)
