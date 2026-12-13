#!/usr/bin/env python3
"""audit.py: check every page against Google's rules and rank what is outdated by what most stands
between a search and a click. Standard library only.

    python audit.py --crawl web-work/crawl.json [--speed web-work/speed.json] [--gsc web-work/gsc.json]
                    [--legacy web-work/legacy-verified.json] [--rules web-work/rules-check.json] --out web-work/findings.json

The rules are the dated checklist in references/google-rules.md: Google Search Essentials, the SEO
Starter Guide, page experience and Core Web Vitals, and Chrome's Modern Web Guidance. Each rule
has an id (R01 and on) that the checklist, this file and the report share.

The ranking, said in the report too: anything that stops Google listing a page comes first.
The rest are ranked by impact on getting the click: each group carries a weight (being listed,
then what people see in the results, then speed and fit on a phone, then clarity, then old
code), multiplied by how bad the problem is and how many pages it touches, with the home page
counting more. With Search Console numbers, fixes that touch pages people already find move up,
and title and description fixes carry an estimate of the clicks at stake. Estimates, never promises.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import click_rate, load_json, page_key, run_main, save_json, short_path  # noqa: E402

SE = "https://developers.google.com/search/docs/essentials"
TECH = "https://developers.google.com/search/docs/essentials/technical"
SSG = "https://developers.google.com/search/docs/fundamentals/seo-starter-guide"
PX = "https://developers.google.com/search/docs/appearance/page-experience"
CWV = "https://developers.google.com/search/docs/appearance/core-web-vitals"
JS = "https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics"
LB = "https://developers.google.com/search/docs/appearance/structured-data/local-business"
HC = "https://developers.google.com/search/docs/fundamentals/creating-helpful-content"
MWG = "https://developer.chrome.com/docs/modern-web-guidance"
MWGM = "https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow"

GROUPS = [
    ("list", "Google Can Find And List It", 100),
    ("results", "What Shows In The Search Results", 60),
    ("phone", "Fast And Easy On A Phone", 45),
    ("clear", "Clear For People", 25),
    ("code", "Built With Current Code", 15),
]
GROUP_NAME = {g: n for g, n, _ in GROUPS}
GROUP_WEIGHT = {g: w for g, _, w in GROUPS}
GROUP_ORDER = {g: i for i, (g, _, _) in enumerate(GROUPS)}

# id, group, the rule in plain words, source name, source address, fixed in the rebuilt site
RULES = [
    ("R01", "list", "Google is allowed to read the site", "Search Essentials: technical requirements", TECH, True),
    ("R02", "list", "Every page loads, with no broken pages or links", "Search Essentials: technical requirements", TECH, True),
    ("R03", "list", "No page you want found tells Google to hide it", "Search Essentials: technical requirements", TECH, True),
    ("R04", "list", "The words are in the page, not only built by scripts", "JavaScript and Search", JS, True),
    ("R05", "list", "One address for each page", "SEO Starter Guide", SSG, True),
    ("R06", "list", "A sitemap lists the pages", "SEO Starter Guide", SSG, True),
    ("R07", "list", "Every page is linked from the rest of the site", "Search Essentials", SE, True),
    ("R10", "results", "Every page has its own clear title", "SEO Starter Guide", SSG, True),
    ("R11", "results", "Every page has its own short summary for the results", "SEO Starter Guide", SSG, True),
    ("R12", "results", "The business details are written in a form Google reads", "Local business details", LB, True),
    ("R13", "results", "Page addresses use words, not codes", "SEO Starter Guide", SSG, True),
    ("R20", "phone", "Pages are built for phone screens", "Page experience", PX, True),
    ("R21", "phone", "Pages are served securely", "Page experience", PX, False),
    ("R22", "phone", "The main content appears within 2.5 seconds", "Core Web Vitals", CWV, True),
    ("R23", "phone", "Nothing jumps around while the page loads", "Core Web Vitals", CWV, True),
    ("R24", "phone", "The page responds quickly, with no scripts holding it up", "Core Web Vitals and Modern Web Guidance", CWV, True),
    ("R25", "phone", "Pages and pictures are light enough for a phone", "Modern Web Guidance", MWG, True),
    ("R30", "clear", "Each page has one main heading that says what it is", "Search Essentials", SE, True),
    ("R31", "clear", "Each page says enough to be useful", "Helpful content", HC, False),
    ("R32", "clear", "Pictures have a short description", "SEO Starter Guide", SSG, True),
    ("R33", "clear", "Link words say where the link goes", "SEO Starter Guide", SSG, True),
    ("R34", "clear", "Text is big enough to read on a phone", "Page experience", PX, True),
    ("R40", "code", "No script library from years ago", "Modern Web Guidance", MWG, True),
    ("R41", "code", "No document.write", "Modern Web Guidance", MWG, True),
    ("R42", "code", "No retired HTML tags or table layouts", "Modern Web Guidance", MWG, True),
    ("R43", "code", "No workarounds for retired browsers", "Modern Web Guidance", MWG, True),
    ("R44", "code", "No scripts written inside the page's tags", "Modern Web Guidance", MWG, True),
    ("R45", "code", "Scripts from other sites are checked before they run", "Modern Web Guidance", MWG, True),
    ("R46", "code", "Forms have labels and fill themselves in", "Modern Web Guidance", MWG, True),
    ("R47", "code", "Keyboard users can see where they are", "Modern Web Guidance", MWG, True),
    ("R48", "code", "People can zoom in", "Modern Web Guidance", MWG, True),
    ("R49", "code", "Each page says its language", "Modern Web Guidance", MWG, True),
    ("R50", "code", "Google's own scan finds no old patterns", "Modern Web Guidance: modernizing old sites", MWGM, True),
]
RULE = {r[0]: r for r in RULES}
# When the site turned the reader away, these can still be judged: from the words Claude's own reader
# returned, and from a real browser if one got in. Everything else needs the page code or the full crawl.
FROM_WORDS = {"R30", "R31", "R33"}
FROM_BROWSER = {"R20", "R22", "R23", "R25", "R34"}

HIDDEN_ON_PURPOSE = re.compile(r"(thank|login|log-in|sign-?in|account|cart|checkout|admin|privacy|terms|search|tag/|author/|staging|test)", re.I)
GENERIC_TITLES = {"home", "index", "untitled", "welcome", "page", "new page", "home page", "homepage", "untitled document"}
BUSINESS_TYPES = re.compile(r"(LocalBusiness|Organization|Corporation|Store|Restaurant|Dentist|Physician|Attorney|LegalService|"
                            r"MedicalBusiness|ProfessionalService|HealthAndBeautyBusiness|HomeAndConstructionBusiness|"
                            r"AutomotiveBusiness|FinancialService|FoodEstablishment|SportsActivityLocation|LodgingBusiness|Bakery|Gym|"
                            r"DaySpa|BeautySalon|HairSalon|Contractor|Plumber|Electrician|AccountingService|RealEstateAgent)", re.I)
TITLE_MAX, TITLE_MIN, DESC_MAX, DESC_MIN, THIN = 60, 15, 160, 50, 150


def plural(n, word, many=None):
    return f"{n:,} {word if n == 1 else (many or word + 's')}"


def pv(n, noun, one_verb, many_verb, many_noun=None):
    """'1 Page Shows' and '3 Pages Show', never 'Page(s)'."""
    return f"{plural(n, noun, many_noun)} {one_verb if n == 1 else many_verb}"


def first_upper(text):
    return text[:1].upper() + text[1:]


def joined(parts):
    parts = [x for x in parts if x]
    return "; ".join(parts)


class Audit:
    def __init__(self, crawl, speed=None, gsc=None, legacy=None, code_dir=None):
        self.crawl, self.speed, self.gsc, self.legacy = crawl, speed or {}, gsc, legacy
        self.code_dir = code_dir
        self.home = page_key(crawl.get("home_url", ""))
        self.months = float((gsc or {}).get("months") or 3)
        self.gsc_pages = {page_key(r["page"]): r for r in (gsc or {}).get("pages", [])}
        self.findings, self.status, self.notes = [], {}, []
        pages = crawl.get("pages", [])
        self.all = pages
        self.ok = [p for p in pages if p.get("status") == 200 and not p.get("redirect_chain") and not p.get("redirects_off_site")
                   and "html" in (p.get("content_type") or "html")]
        # /index.html beside the folder address is the same page: check it once.
        keys = {page_key(p["url"]) for p in self.ok}
        self.same_as_folder = [p for p in self.ok if p["url"].endswith("/index.html") and page_key(p["url"][: -len("index.html")]) in keys]
        self.ok = [p for p in self.ok if p not in self.same_as_folder]
        self.live = [p for p in self.ok if not p.get("noindex")]
        self.local = {page_key(r["url"]): r for r in self.speed.get("local", []) if not r.get("error")}
        self.google = {page_key(r["url"]): r for r in self.speed.get("google", []) if not r.get("error")}

    # ---- helpers
    def is_home(self, page):
        return page_key(page["url"]) == self.home

    def traffic(self, urls):
        if not self.gsc:
            return None
        return sum((self.gsc_pages.get(page_key(u)) or {}).get("clicks", 0) for u in urls) / self.months

    def mark(self, rule, failing, of):
        self.status[rule] = {"failing": failing, "of": of, "state": "fail" if failing else "pass"}

    def add(self, rule, title, why, fix, pages=(), severity=5, blocker=False, stake=None, basis="", extra=None):
        _, group, _, source, url, rebuilt = RULE[rule]
        pages = list(dict.fromkeys(pages))
        home_hit = any(page_key(u) == self.home for u in pages)
        impact = GROUP_WEIGHT[group] * (severity / 5) * (1 + math.log2(1 + len(pages))) * (1.5 if home_hit else 1)
        if blocker:
            impact += 1000
        self.findings.append({
            "id": "", "rule": rule, "group": group, "group_name": GROUP_NAME[group], "title": title, "why": why, "fix": fix,
            "pages": pages[:60], "count": len(pages), "home": home_hit, "blocker": blocker, "impact": round(impact, 1),
            "clicks_at_stake": None if stake is None else round(stake), "basis": basis,
            "traffic": None if self.traffic(pages) is None else round(self.traffic(pages)),
            "source": source, "source_url": url, "fixed_in_rebuild": rebuilt, **(extra or {})})

    def code_files(self, suffixes):
        if not self.code_dir or not Path(self.code_dir).is_dir():
            return []
        return [f for f in Path(self.code_dir).rglob("*") if f.is_file() and f.suffix.lower() in suffixes]

    # ---- the rules
    def run(self):
        c = self.crawl
        pages, ok, live = self.all, self.ok, self.live
        n = len(ok) or 1

        # R01
        if c.get("robots", {}).get("blocks_everything"):
            self.add("R01", "Your Site Tells Google To Stay Out", "Your robots.txt file blocks every search engine from every page, so Google is told not to read the site at all.",
                     "Take the line Disallow: / out of robots.txt. In the rebuilt site this file lets Google in.", [c.get("home_url", "")], 10, True)
            self.mark("R01", 1, 1)
        else:
            blocked = c.get("blocked_by_robots", [])
            if blocked:
                self.add("R01", f"Your Robots File Blocks {plural(len(blocked), 'Address', 'Addresses')}", "Google will not read these. That is fine if they are private, and costly if they are pages customers search for.",
                         "Check the list. If any should be found, remove its line from robots.txt.", blocked, 3)
            self.mark("R01", 0, 1)
        # R02
        home = next((p for p in pages if page_key(p["url"]) == self.home), None)
        broken = [p for p in pages if (p.get("status", 0) >= 400 or p.get("status") == 0) and not self.is_home(p)]
        if home and home.get("status") != 200:
            self.add("R02", "Your Home Page Does Not Load", f"Your home page answered with status {home.get('status') or 'no answer'}. Nothing else matters until it loads.",
                     "Ask your web host to fix this first.", [home["url"]], 10, True)
        if broken:
            sources = {b["target"]: b["from"] for b in c.get("broken_links", [])}
            linked = [p["url"] for p in broken if sources.get(p["url"])]
            self.add("R02", f"{plural(len(broken), 'Broken Page')} On Your Site", f"{plural(len(broken), 'address', 'addresses')} answer with an error, and {plural(len(linked), 'is', 'are')} linked from your own pages. "
                     "Google drops error pages, and a visitor who clicks lands on a dead end.",
                     "Bring each page back, or send its address to the closest live page with a permanent redirect. The rebuilt site has no broken links.",
                     [p["url"] for p in broken], 8 if linked else 5, extra={"linked_from": {u: sources.get(u, [])[:5] for u in [p["url"] for p in broken]}})
        self.mark("R02", len(broken) + (1 if home and home.get("status") != 200 else 0), len(pages) or 1)
        # R03
        hidden = [p for p in ok if p.get("noindex")]
        if home and home.get("noindex"):
            self.add("R03", "Your Home Page Tells Google Not To List It", "Your home page has a noindex tag, which keeps it out of Google. This often gets left on by accident after a site is built.",
                     "Remove the noindex tag. On WordPress: Settings, then Reading, untick the box that discourages search engines.", [home["url"]], 10, True)
        rest = [p for p in hidden if not self.is_home(p)]
        meant = [p for p in rest if HIDDEN_ON_PURPOSE.search(short_path(p["url"]))]
        wanted = [p for p in rest if p not in meant]
        if wanted:
            self.add("R03", f"{plural(len(wanted), 'Page')} Hidden From Google", ("This page carries a noindex tag, so it cannot show up in search. It looks like a page you want found."
                     if len(wanted) == 1 else "These pages carry a noindex tag, so they cannot show up in search. They look like pages you want found."),
                     "Remove the noindex tag from each, unless it is hidden on purpose.", [p["url"] for p in wanted], 9)
        self.mark("R03", len(wanted) + (1 if home and home.get("noindex") else 0), len(ok) or 1)
        # R04
        js_pages, unsure = [], []
        for p in live:
            rendered = self.local.get(page_key(p.get("final_url") or p["url"]))
            if rendered and rendered.get("words", 0) >= max(80, 3 * p.get("word_count", 0)):
                js_pages.append(p["url"])
            elif not rendered and p.get("needs_javascript"):
                unsure.append(p["url"])
        if unsure:
            self.notes.append(f"{pv(len(unsure), 'page', 'looks', 'look')} nearly empty before scripts run, and {'was' if len(unsure) == 1 else 'were'} not opened "
                              "in a browser to see whether the words appear after: " + ", ".join(short_path(u) for u in unsure[:5]) + ".")
        if js_pages:
            self.add("R04", f"{pv(len(js_pages), 'Page', 'Shows Its', 'Show Their')} Words Only After Scripts Run", "The page Google first receives is nearly empty, and the words appear only once scripts run. Google reads those later and less reliably, and other search tools often never do.",
                     "Put the words in the page itself. The rebuilt site is plain pages, so every word is there from the start.", js_pages, 7)
        self.mark("R04", len(js_pages), len(live) or 1)
        # R05
        groups = {}
        for p in live:
            sig = ((p.get("title") or "").strip().lower(), p.get("word_count", 0), tuple(p.get("h1s") or []))
            if p.get("word_count", 0) > 20:
                groups.setdefault(sig, []).append(p)
        dupes = [g for g in groups.values() if len(g) > 1 and not all(x.get("canonical") and page_key(x["canonical"]) == page_key(g[0]["url"]) for x in g[1:])]
        dup_urls = [p["url"] for g in dupes for p in g]
        for p in self.same_as_folder:
            if not p.get("canonical"):
                dup_urls += [p["url"][: -len("index.html")], p["url"]]
        wrong_canon = [p["url"] for p in live if p.get("canonical") and page_key(p["canonical"]) != page_key(p.get("final_url") or p["url"])
                       and p not in [x for g in dupes for x in g]]
        if dup_urls:
            self.add("R05", f"The Same Page Shows At {plural(len(set(dup_urls)), 'Address', 'Addresses')}", "Google has to guess which address is the real one, and splits the credit between them.",
                     "Pick one address for each page and send the others to it with a permanent redirect, or mark the real one with a canonical tag.", dup_urls, 4)
        if wrong_canon:
            self.add("R05", f"{pv(len(wrong_canon), 'Page', 'Tells', 'Tell')} Google To Credit A Different Page", "Their canonical tag points somewhere else, so Google is told to ignore them.",
                     "If the page should be found by itself, point its canonical tag at its own address.", wrong_canon, 7)
        self.mark("R05", len(set(dup_urls)) + len(wrong_canon), len(live) or 1)
        # R06
        if not c.get("sitemap", {}).get("found"):
            self.add("R06", "There Is No Sitemap", "A sitemap is the list of pages that helps Google find them all. Google says it helps and is not required.",
                     "Most site builders make one with a setting. The rebuilt site comes with one.", [], 3)
            self.mark("R06", 1, 1)
        else:
            self.mark("R06", 0, 1)
        # R07
        orphans = [p["url"] for p in live if p.get("inbound_links", 0) == 0 and not self.is_home(p)] if not c.get("capped") else []
        chains = [p["url"] for p in pages if len(p.get("redirect_chain") or []) >= 2]
        if orphans:
            self.add("R07", f"{plural(len(orphans), 'Page')} That Nothing Links To", "Google finds pages through links. A page no other page links to looks unimportant, and may not be found.",
                     "Link to each from a related page. The rebuilt site links every page from its menu or a related page.", orphans, 3)
        if chains:
            self.add("R07", f"{pv(len(chains), 'Address', 'Redirects', 'Redirect', 'Addresses')} More Than Once", "Two or more redirects in a row slow every visit and waste Google's time.",
                     "Point the first address straight at the last one.", chains, 2)
        self.mark("R07", len(orphans) + len(chains), len(live) or 1)

        # R10, R11
        def dup_map(field):
            seen = {}
            for p in live:
                v = (p.get(field) or "").strip().lower()
                if v:
                    seen.setdefault(v, []).append(p["url"])
            return {k: v for k, v in seen.items() if len(v) > 1}
        dt, dd = dup_map("title"), dup_map("description")
        t_missing, t_dup, t_generic, t_long, t_short = [], [], [], [], []
        d_missing, d_dup, d_long, d_short = [], [], [], []
        stake_t, stake_d = 0.0, 0.0
        for p in live:
            t = (p.get("title") or "").strip()
            d = (p.get("description") or "").strip()
            row = self.gsc_pages.get(page_key(p["url"]))
            gap = 0.0
            if row and row.get("position", 99) <= 20 and row.get("position", 0) > 3.49:
                gap = row["impressions"] / self.months * max(0.0, click_rate(row["position"]) - row.get("ctr", 0))
            if not t:
                t_missing.append(p["url"]); stake_t += gap
            elif t.lower() in GENERIC_TITLES:
                t_generic.append(p["url"]); stake_t += gap
            elif t.lower() in dt:
                t_dup.append(p["url"]); stake_t += gap
            elif len(t) > TITLE_MAX:
                t_long.append(p["url"])
            elif len(t) < TITLE_MIN:
                t_short.append(p["url"])
            if not d:
                d_missing.append(p["url"]); stake_d += gap
            elif d.lower() in dd:
                d_dup.append(p["url"]); stake_d += gap
            elif len(d) > DESC_MAX:
                d_long.append(p["url"])
            elif len(d) < DESC_MIN:
                d_short.append(p["url"])
        bad_t = t_missing + t_generic + t_dup
        if bad_t:
            parts = []
            if t_missing: parts.append(f"{plural(len(t_missing), 'page')} with no title")
            if t_generic: parts.append(f"{plural(len(t_generic), 'page')} titled only with a word like Home or Welcome")
            if t_dup: parts.append(f"{plural(len(t_dup), 'page')} sharing a title with another page")
            self.add("R10", f"{pv(len(bad_t), 'Page', 'Has', 'Have')} A Missing Or Unclear Title In Google", "The title is the blue line people click in Google. " + first_upper(joined(parts)) + ". "
                     "Google may write its own, and a vague title loses the click to a rival whose title says what they do and where.",
                     "Give each page its own title: what the page offers, the business name and the place. Under 60 characters.", bad_t, 8,
                     stake=stake_t if self.gsc else None, basis="times shown a month x (the usual click rate at each page's position - its click rate now)" if self.gsc else "",
                     extra={"change": "title"})
        if t_long or t_short:
            self.add("R10", f"{plural(len(t_long) + len(t_short), 'Title')} Too Long Or Too Short", first_upper(joined([
                         f"{pv(len(t_long), 'title', 'will', 'will')} likely be cut off in Google" if t_long else "",
                         f"{pv(len(t_short), 'title', 'says', 'say')} very little" if t_short else ""])) + ".",
                     "Keep each title clear and under about 60 characters.", t_long + t_short, 3, extra={"change": "title"})
        self.mark("R10", len(bad_t) + len(t_long) + len(t_short), len(live) or 1)
        bad_d = d_missing + d_dup
        if bad_d:
            self.add("R11", f"{pv(len(bad_d), 'Page', 'Has', 'Have')} No Summary Of Its Own For Google" if len(bad_d) == 1 else f"{len(bad_d)} Pages Have No Summary Of Their Own For Google",
                     first_upper(joined([f"{pv(len(d_missing), 'page', 'has', 'have')} no description" if d_missing else "",
                                         f"{pv(len(d_dup), 'page', 'shares', 'share')} one with another page" if d_dup else ""])) + ". "
                     "Google then picks a line from the page, often one that does not sell the click.",
                     "Write one or two plain sentences for each page: what it offers and why choose you. About 150 characters.", bad_d, 6,
                     stake=stake_d if self.gsc else None, basis="as for titles" if self.gsc else "", extra={"change": "description"})
        if d_long or d_short:
            self.add("R11", f"{plural(len(d_long) + len(d_short), 'Summary', 'Summaries')} Too Long Or Too Short", "Too long gets cut off, and too short says little.",
                     "Aim for about 150 characters.", d_long + d_short, 2, extra={"change": "description"})
        self.mark("R11", len(bad_d) + len(d_long) + len(d_short), len(live) or 1)
        # R12
        home_page = next((p for p in live if self.is_home(p)), None)
        if home_page is not None:
            types = (home_page.get("code") or {}).get("structured_data", [])
            if not any(BUSINESS_TYPES.search(t) for t in types):
                self.add("R12", "Google Has No Business Details In A Form It Reads", "Your home page does not describe the business in structured data: name, address, phone, hours. Google uses this for business details in results and maps.",
                         "Add business details in structured data, from facts you confirm. The rebuilt site includes them.", [home_page["url"]], 5)
                self.mark("R12", 1, 1)
            else:
                self.mark("R12", 0, 1)
        # R13
        coded = [p["url"] for p in live if re.search(r"(/|=)[0-9a-f]{8,}|[?&](p|page_id|id)=\d+", p["url"], re.I)]
        if coded:
            self.add("R13", f"{pv(len(coded), 'Page Address', 'Is A Code', 'Are Codes', 'Page Addresses')}, Not Words", "Google can show the address in results. Words tell a searcher what the page is; numbers and codes do not.",
                     "Use short addresses with words, and redirect the old ones.", coded, 2)
        self.mark("R13", len(coded), len(live) or 1)

        # R20
        no_vp = [p["url"] for p in live if not p.get("content_only") and (p.get("code") or {}).get("viewport") is None]
        wide = [u for u, r in self.local.items() if not r.get("fits_phone")]
        phone_bad = list(dict.fromkeys(no_vp + [p["url"] for p in live if page_key(p["url"]) in wide]))
        if phone_bad:
            why = ("These pages are not built for phones: they have no viewport line, so a phone shows a shrunken desktop page that people have to pinch and zoom. "
                   if no_vp else "These pages are wider than a phone screen, so people scroll sideways. ")
            self.add("R20", f"{plural(len(phone_bad), 'Page')} Not Built For Phones", ("This page is" if len(phone_bad) == 1 else "These pages are") + why[len("These pages are"):] + "Most searches happen on phones, and Google looks at the phone version of a page.",
                     "Rebuild the pages to fit any screen. The rebuilt site does.", phone_bad, 9)
        self.mark("R20", len(phone_bad), len(live) or 1)
        # R21
        insecure = [p["url"] for p in live if not (p.get("code") or {}).get("https", str(p["url"]).startswith("https"))]
        mixed = [p["url"] for p in live if (p.get("code") or {}).get("mixed_content")]
        local_host = urlsplit(c.get("home_url", "")).hostname in ("127.0.0.1", "localhost")
        if insecure and not local_host:
            self.add("R21", "Your Site Is Not Served Securely", "Pages load over http, not https. Browsers mark them Not Secure, and Google counts security as part of page experience.",
                     "Turn on https at your web host (usually a free setting), then send http to https. Free hosting for the rebuilt site is https.", insecure, 8)
        if mixed:
            self.add("R21", f"{pv(len(mixed), 'Page', 'Loads', 'Load')} Pictures Or Scripts Insecurely", "A secure page that pulls in files over plain http shows a warning or loses those files.",
                     "Load every file over https.", mixed, 5)
        self.mark("R21", len(set(insecure if not local_host else []) | set(mixed)), len(live) or 1)
        # R22, R23, R24, R25 from measurements
        slow, jumpy, blocked_ms, heavy, heavy_pics = [], [], [], [], []
        for key, r in self.local.items():
            if r.get("lcp_ms") and r["lcp_ms"] > 2500:
                slow.append((r["url"], r["lcp_ms"]))
            if r.get("cls", 0) > 0.1:
                jumpy.append((r["url"], r["cls"]))
            page = next((p for p in live if page_key(p.get("final_url") or p["url"]) == key), None)
            if r.get("blocking_ms", 0) > 600 and (page is None or (page.get("code") or {}).get("scripts", 0) > 0):
                blocked_ms.append((r["url"], r["blocking_ms"]))
            if r.get("bytes", 0) > 3_000_000:
                heavy.append((r["url"], r["bytes"]))
            if (r.get("bytes_by_kind") or {}).get("image", 0) > 1_000_000:
                heavy_pics.append((r["url"], r["bytes_by_kind"]["image"]))
        field_slow = [(u, r["field"]["largest_contentful_paint_ms"]["p75"]) for u, r in ((r["url"], r) for r in self.google.values())
                      if (r.get("field") or {}).get("largest_contentful_paint_ms", {}).get("rating") in ("AVERAGE", "SLOW")]
        measured = len(self.local) or len(self.google)
        if slow or field_slow:
            worst = max([ms for _, ms in slow] + [ms for _, ms in field_slow] or [0])
            rows = slow or field_slow
            self.add("R22", f"{pv(len(rows), 'Page', 'Takes', 'Take')} Too Long To Show {'Its' if len(rows) == 1 else 'Their'} Main Content", f"On a phone with an ordinary connection, the main content took up to {worst / 1000:.1f} seconds to appear. Google's line for good is 2.5 seconds, and many people leave before then.",
                     "Shrink the pictures, load the main picture first, and drop scripts that hold the page up. The rebuilt site is built light.", [u for u, _ in rows], 8,
                     extra={"measured": [{"url": u, "seconds": round(ms / 1000, 1)} for u, ms in rows]})
        self.mark("R22", len(slow) + len(field_slow), measured) if measured else None
        no_size = [p["url"] for p in live if (p.get("code") or {}).get("images_no_size", 0) > 0]
        if jumpy or no_size:
            why = (f"Measured on a phone: the page moved by up to {max(v for _, v in jumpy):.2f} while loading; Google's line for good is under 0.1. " if jumpy else "")
            why += (f"On {plural(len(no_size), 'page')}, pictures have no width and height set, so the page jumps as each one arrives and people tap the wrong thing." if no_size else "")
            self.add("R23", f"{pv(len(set([u for u, _ in jumpy] + no_size)), 'Page', 'Jumps', 'Jump')} Around While Loading", why.strip(),
                     "Give every picture its width and height, and keep space for anything that loads late.", [u for u, _ in jumpy] + no_size, 6)
        self.mark("R23", len(set([u for u, _ in jumpy] + no_size)), len(live) or 1)
        blocking = [p["url"] for p in live if (p.get("code") or {}).get("blocking_scripts")]
        if blocking or blocked_ms:
            names = sorted({Path(urlsplit(s).path).name for p in live for s in (p.get("code") or {}).get("blocking_scripts", [])})[:5]
            self.add("R24", f"{pv(len(set(blocking + [u for u, _ in blocked_ms])), 'Page', 'Waits', 'Wait')} On Scripts Before Showing Anything",
                     ("Scripts load first, before any words or pictures: " + ", ".join(names) + ". " if names else "")
                     + ("Measured on a phone, scripts kept the page busy for over 0.6 seconds, so taps feel slow. " if blocked_ms else "")
                     + "Google's speed measures count both.",
                     "Load scripts after the page, or drop the ones that are not needed. The rebuilt site needs no scripts.", blocking + [u for u, _ in blocked_ms], 5)
        self.mark("R24", len(set(blocking + [u for u, _ in blocked_ms])), len(live) or 1)
        old_fmt = [p["url"] for p in live if (p.get("code") or {}).get("images_old_format", 0) >= 3 and not (p.get("code") or {}).get("images_srcset")]
        lazy_first = [p["url"] for p in live if (p.get("code") or {}).get("first_image_lazy")]
        if heavy or heavy_pics or lazy_first:
            parts = []
            if heavy: parts.append(f"{plural(len(heavy), 'page')} download over 3 MB")
            if heavy_pics: parts.append(f"pictures alone weigh up to {max(b for _, b in heavy_pics) / 1_000_000:.1f} MB on a page")
            if lazy_first: parts.append(f"{plural(len(lazy_first), 'page')} hold back their first picture, which Google's guide says should load first")
            self.add("R25", "Pages And Pictures Are Too Heavy For A Phone", first_upper(joined(parts)) + ". On a phone connection that is seconds of waiting.",
                     "Resize pictures to the size they show at, save them as WebP, and load only the first one straight away. The rebuilt site does this.",
                     [u for u, _ in heavy] + [u for u, _ in heavy_pics] + lazy_first + old_fmt, 6)
        self.mark("R25", len(set([u for u, _ in heavy] + [u for u, _ in heavy_pics] + lazy_first)), measured or len(live) or 1)

        # R30
        no_h1 = [p["url"] for p in live if not p.get("h1s")]
        many_h1 = [p["url"] for p in live if len(p.get("h1s") or []) > 1]
        if no_h1 or many_h1:
            self.add("R30", f"{plural(len(no_h1) + len(many_h1), 'Page')} Without One Clear Main Heading", first_upper(joined([
                     f"{pv(len(no_h1), 'page', 'has', 'have')} no main heading" if no_h1 else "",
                     f"{pv(len(many_h1), 'page', 'has', 'have')} several" if many_h1 else ""])) + ". "
                     "Google's guide says to put the words people search in the title and the main heading.",
                     "One heading at the top of each page that says what it is.", no_h1 + many_h1, 4)
        self.mark("R30", len(no_h1) + len(many_h1), len(live) or 1)
        # R31
        thin = [p["url"] for p in live if p.get("word_count", 0) < THIN and not self.is_home(p) and not p.get("needs_javascript")
                and not re.search(r"contact|about|gallery|thank", p["url"], re.I)]
        if thin:
            self.add("R31", f"{pv(len(thin), 'Page', 'Barely Says', 'Barely Say')} Anything", "Google has no word count target, but a page that says almost nothing rarely helps anyone, and rarely shows up.",
                     "Say what a customer needs to know: what it is, who it is for, what it costs or how it works, and what to do next. Only facts you confirm; nothing made up.", thin, 4)
        self.mark("R31", len(thin), len(live) or 1)
        # R32
        alt = [(p["url"], len(p.get("images_missing_alt") or [])) for p in live if p.get("images_missing_alt")]
        if alt:
            self.add("R32", f"{plural(sum(n for _, n in alt), 'Picture')} With No Description", f"Across {plural(len(alt), 'page')}. Google cannot see a picture, and neither can someone using a screen reader.",
                     "Add a short plain description to each picture.", [u for u, _ in alt], 3)
        self.mark("R32", len(alt), len(live) or 1)
        # R33
        generic = [p["url"] for p in live if (p.get("code") or {}).get("generic_links", 0) > 0]
        if generic:
            self.add("R33", f"{pv(len(generic), 'Page', 'Uses', 'Use')} Link Words Like Click Here", "Google's guide says link words should say what the linked page is. Click here tells nobody anything.",
                     "Write the link as what it leads to, like See our whitening prices.", generic, 2)
        self.mark("R33", len(generic), len(live) or 1)
        # R34
        tiny = [r["url"] for r in self.local.values() if r.get("small_text", 0) >= 5 or (r.get("layout_width", 0) >= 600)]
        if tiny:
            self.add("R34", f"{pv(len(tiny), 'Page', 'Has', 'Have')} Text Too Small To Read On A Phone", "Measured at phone size: much of the text is under 12 pixels, or the whole page is shrunk to fit.",
                     "Body text of at least 16 pixels on phones. The rebuilt site uses that.", tiny, 4)
        self.mark("R34", len(tiny), len(self.local)) if self.local else None

        # R40 to R49: the code itself
        def code_rule(rule, test, title, why, fix, severity):
            hit = [p["url"] for p in live if test(p.get("code") or {})]
            if hit:
                n = len(hit)
                self.add(rule, title.format(n=plural(n, "Page"), s="s" if n == 1 else "", es="es" if n == 1 else "",
                                            does="Does" if n == 1 else "Do", has="Has" if n == 1 else "Have",
                                            y="ies" if n == 1 else "y", they="It Is" if n == 1 else "They Are"), why, fix, hit, severity)
            self.mark(rule, len(hit), len(live) or 1)
            return hit

        def old_jquery(cd):
            for v in cd.get("jquery", []):
                parts = [int(x) for x in v.split(".") if x.isdigit()]
                if parts and (parts[0] < 3 or (parts[0] == 3 and len(parts) > 1 and parts[1] < 5)):
                    return True
            return False
        versions = sorted({v for p in live for v in (p.get("code") or {}).get("jquery", [])})
        code_rule("R40", old_jquery, "{n} Load{s} A Script Library From Years Ago",
                  f"They load jQuery {', '.join(versions)}. Versions before 3.5 have known security fixes missing, and the browser now does most of what it was used for, with no download.",
                  "Remove it and use what the browser does natively, or update it. The rebuilt site needs no library.", 5)
        code_rule("R41", lambda cd: cd.get("document_write", 0) > 0, "{n} Use{s} document.write",
                  "An old way to add content while the page loads. It holds the page up, and Chrome may block it on slow connections.",
                  "Remove it. The rebuilt site does not use it.", 5)
        code_rule("R42", lambda cd: bool(cd.get("old_tags")) or (cd.get("tables", 0) > 0 and cd.get("viewport") is None),
                  "{n} Use{s} Retired HTML Tags Or Table Layouts",
                  "Tags like " + ", ".join(sorted({t for p in live for t in (p.get('code') or {}).get('old_tags', {})})[:5] or ["table layouts"]) + " were retired years ago. They do not resize for phones and screen readers stumble on them.",
                  "Rebuild the layout with current HTML and CSS. The rebuilt site does.", 4)
        code_rule("R43", lambda cd: cd.get("ua_compatible") or cd.get("ie_comments", 0) > 0 or any("html5shiv" in s.lower() or "respond.js" in s.lower() for s in cd.get("script_srcs", [])),
                  "{n} Carr{y} Workarounds For Internet Explorer",
                  "Code written for browsers retired years ago. It does nothing now except add weight.", "Remove it.", 2)
        code_rule("R44", lambda cd: cd.get("inline_handlers", 0) > 0, "{n} Put{s} Scripts Inside The Page's Tags",
                  "Code like onclick written into the page's tags. Google's guide moves this into separate files, which also lets the site turn on stronger security.",
                  "Move it into a script file, or drop it. The rebuilt site has none.", 2)
        code_rule("R45", lambda cd: cd.get("polyfill_io") or bool(cd.get("third_party_no_sri")), "{n} Run{s} Scripts From Other Sites Unchecked",
                  "Scripts from other companies' servers run with no check that they are what you expect"
                  + (", including polyfill.io, a service that was taken over in 2024 and used to send visitors to scam sites" if any((p.get('code') or {}).get('polyfill_io') for p in live) else "")
                  + ". If that server is ever changed, so is your site.",
                  "Remove the ones you do not need, and lock the rest with an integrity check.", 6 if any((p.get('code') or {}).get('polyfill_io') for p in live) else 3)
        code_rule("R46", lambda cd: cd.get("inputs_unlabelled", 0) > 0 or cd.get("inputs_no_autocomplete", 0) > 0, "{n} {has} Forms That Are Hard To Fill In",
                  "Boxes with no label, so screen readers cannot say what they are, or name, email and phone boxes that phones cannot fill in for people.",
                  "Label every box and add the autocomplete setting, so a phone fills in name, email and phone with one tap.", 3)
        css_text = ""
        for f in self.code_files({".css"}):
            try:
                css_text += f.read_text(encoding="utf-8", errors="replace")[:500000]
            except OSError:
                pass
        css_outline = bool(re.search(r"outline\s*:\s*(none|0)\b", css_text)) and ":focus-visible" not in css_text
        hit = [p["url"] for p in live if (p.get("code") or {}).get("outline_none")] or ([p["url"] for p in live] if css_outline else [])
        if hit:
            self.add("R47", "Keyboard Users Cannot See Where They Are", "The site's style hides the outline that shows which link or button is selected, so anyone using a keyboard is lost.",
                     "Keep a visible focus outline. The rebuilt site has one.", hit, 3)
        self.mark("R47", len(hit), len(live) or 1)
        code_rule("R48", lambda cd: cd.get("viewport_blocks_zoom"), "{n} Stop{s} People Zooming In",
                  "The phone setting blocks pinch to zoom, which people with poor eyesight rely on.", "Remove user-scalable=no and maximum-scale=1.", 3)
        code_rule("R49", lambda cd: not cd.get("lang"), "{n} {does} Not Say What Language {they} In",
                  "Screen readers and translation tools guess, and sometimes read the page in the wrong accent or language.", "Add the language to each page, like lang=\"en\". The rebuilt site does.", 2)
        # R50: Google's own scanner, verified by Claude, plus the patterns this file can see itself
        legacy = list(self.legacy or [])
        if re.search(r"max-height\s*:\s*\d{4,}px", css_text):
            legacy.append({"guide": "animate-to-intrinsic-sizes", "what": "An accordion opened with a max-height of thousands of pixels, a known old trick", "file": "style sheet"})
        js_text = ""
        for f in self.code_files({".js", ".html", ".htm"}):
            try:
                js_text += f.read_text(encoding="utf-8", errors="replace")[:300000]
            except OSError:
                pass
        if re.search(r"scrollHeight", js_text) and re.search(r"style\.height", js_text):
            legacy.append({"guide": "form-fields-automatically-fit-contents", "what": "A text box resized by a script on every key press; CSS now does this by itself", "file": "script"})
        if legacy:
            self.add("R50", f"{plural(len(legacy), 'Old Pattern')} Google's Guide Would Replace", "Patterns from Modern Web Guidance's list of old code with a modern replacement: "
                     + "; ".join(x.get("what", x.get("guide", "")) for x in legacy[:6]) + ".",
                     "Replace each with its modern version. The rebuilt site uses none of them.", [], 3, extra={"patterns": legacy[:40]})
        self.mark("R50", len(legacy), max(1, len(legacy)) if legacy else 1)
        if self.legacy is None:
            self.status["R50"]["note"] = "partly: Google's own scanner needs Node.js; the patterns this file reads itself were checked"
        return self

    def limit_to_what_was_read(self):
        """After a site turned the reader away: keep only the rules the pages actually read can show."""
        away = self.crawl.get("turned_away") or {}
        if not away:
            return
        host = self.crawl.get("host", "the site")
        allowed = (set(FROM_WORDS) if self.live else set()) | (set(FROM_BROWSER) if self.local else set())
        why_code = (f"not checked: {host} turned this skill's reader away ({away.get('how', 'it refused')}), so the page code was not read")
        why_speed = f"not checked: {host} turned the browser away too, or no browser was found"
        for rid, *_ in RULES:
            if rid in allowed:
                continue
            self.status[rid] = {"failing": None, "of": None, "state": "not checked",
                                "note": why_speed if rid in FROM_BROWSER else why_code}
        self.findings = [f for f in self.findings if f["rule"] in allowed]

    def result(self):
        self.limit_to_what_was_read()
        order = sorted(self.findings, key=lambda f: (not f["blocker"], -f["impact"]))
        if self.gsc:
            order.sort(key=lambda f: (not f["blocker"], -(f["clicks_at_stake"] or 0) - (f["traffic"] or 0) * 0.2, GROUP_ORDER[f["group"]], -f["impact"]))
        for i, f in enumerate(order, 1):
            f["id"] = f"F{i}"
        rules = []
        for rid, group, name, source, url, rebuilt in RULES:
            st = self.status.get(rid)
            rules.append({"id": rid, "group": group, "group_name": GROUP_NAME[group], "rule": name, "source": source, "source_url": url,
                          "state": st["state"] if st else "not checked", "failing": st["failing"] if st else None, "of": st["of"] if st else None,
                          "note": (st or {}).get("note", "")})
        checked = [r for r in rules if r["state"] != "not checked"]
        return {
            "site": self.crawl.get("home_url", ""), "host": self.crawl.get("host", ""), "read_at": self.crawl.get("crawled_at", ""),
            "pages_read": len(self.all), "pages_checked": len(self.live), "capped": bool(self.crawl.get("capped")),
            "platform_guess": self.crawl.get("platform_guess", "unknown"),
            "with_search_console": bool(self.gsc), "with_google_speed": bool(self.google), "with_local_speed": bool(self.local),
            "with_google_scan": self.legacy is not None,
            "turned_away": self.crawl.get("turned_away") or {}, "content_only": bool(self.crawl.get("content_only")),
            "rules": rules, "passed": sum(1 for r in checked if r["state"] == "pass"), "checked": len(checked),
            "findings": order, "speed": self.speed, "notes": list(self.crawl.get("notes", [])) + list(self.speed.get("notes", [])) + self.notes,
        }


def main() -> int:
    ap = argparse.ArgumentParser(description="Check every page against Google's rules.")
    ap.add_argument("--crawl", required=True)
    ap.add_argument("--speed", default="")
    ap.add_argument("--gsc", default="")
    ap.add_argument("--legacy", default="", help="Google's scanner findings, after Claude has checked each one")
    ap.add_argument("--rules", default="", help="the live check of Google's pages from rules.py")
    ap.add_argument("--code", default="", help="the code folder the crawl kept; default: code/ beside the crawl file")
    ap.add_argument("--out", default="web-work/findings.json")
    args = ap.parse_args()
    crawl = load_json(args.crawl, "site read")
    speed = load_json(args.speed, "speed results") if args.speed and Path(args.speed).is_file() else None
    gsc = load_json(args.gsc, "Search Console file") if args.gsc and Path(args.gsc).is_file() else None
    legacy = None
    if args.legacy and Path(args.legacy).is_file():
        raw = load_json(args.legacy, "scan file")
        legacy = raw.get("findings", []) if isinstance(raw, dict) else raw
    code = Path(args.code) if args.code else Path(args.crawl).resolve().parent / "code"
    if crawl.get("folder"):
        code = Path(crawl["folder"])
    data = Audit(crawl, speed, gsc, legacy, code).run().result()
    if args.rules and Path(args.rules).is_file():
        data["rules_check"] = load_json(args.rules, "rules check")
    save_json(args.out, data)
    print(f"Checked {data['pages_checked']} pages against {data['checked']} of Google's rules: {data['passed']} passed, {data['checked'] - data['passed']} did not.")
    for f in data["findings"][:10]:
        extra = f", about {f['clicks_at_stake']} clicks a month at stake (estimate)" if f.get("clicks_at_stake") else ""
        print(f"  {f['id']}. [{f['group_name']}] {f['title']}{extra}")
    if len(data["findings"]) > 10:
        print(f"  ...and {len(data['findings']) - 10} more in the file.")
    print(f"Saved to {args.out}")
    return 0


if __name__ == "__main__":
    run_main(main)
