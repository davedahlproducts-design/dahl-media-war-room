#!/usr/bin/env python3
"""setup_state.py: what is set up so far, and where to pick up. Standard library only.

    python setup_state.py status [--work web-work]        what is there now; key values are never shown
    python setup_state.py keys-file                       make the key file if missing and say how to open it
    python setup_state.py tier <basic|full|pick> [--work web-work]
    python setup_state.py mark <tool> <done|skipped|later> [--note "..."] [--days 3] [--work web-work]
    python setup_state.py platform <folder|git|wordpress|webflow|shopify|squarespace|wix|static|other> [--path ...] [--work web-work]
    python setup_state.py check-cloudflare                only reads: does the Cloudflare key work
    python setup_state.py deny-rule [--add]               show the rule that keeps Claude's file tools out of the key file; --add only after a yes

Tools: browser, pagespeed, node, modern_web_guidance, search_console, site_access, cloudflare

Copied from the seo skill's setup_state.py and changed for this skill's tools.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import KEYS_FILE, lock_down_keys, read_keys, run_main, save_json  # noqa: E402

CF_API = os.environ.get("SITE_CF_API", "https://api.cloudflare.com/client/v4")

TOOLS = {
    "browser": "Chrome or Edge",
    "pagespeed": "Google PageSpeed key",
    "node": "Node.js",
    "modern_web_guidance": "Modern Web Guidance",
    "search_console": "Google Search Console",
    "site_access": "Access to your site",
    "cloudflare": "Cloudflare, to put a rebuilt site online",
}
KEY_NAMES = {
    "pagespeed": ["PAGESPEED_API_KEY"],
    "site_access": ["WP_SITE_URL", "WP_USER", "WP_APP_PASSWORD"],
    "cloudflare": ["CLOUDFLARE_API_TOKEN", "CLOUDFLARE_ACCOUNT_ID"],
}
PLATFORMS = ["folder", "git", "wordpress", "webflow", "shopify", "squarespace", "wix", "static", "other"]
DENY_RULES = ["Read(~/.config/claude-skills/keys.env)", "Edit(~/.config/claude-skills/keys.env)",
              "Read(~/.config/claude-skills/web-live-code.txt)", "Read(~/.config/claude-skills/web-publish-code.txt)"]
TEMPLATE = """# Keys for your Claude skills. Fill in only what you use, after the = sign, then save.
# Never paste these into a chat. Remove the # at the start of a line to use it.

# Google PageSpeed (free)
# PAGESPEED_API_KEY=the key from Google Cloud

# WordPress
# WP_SITE_URL=https://your-website.com
# WP_USER=your WordPress username
# WP_APP_PASSWORD=the application password

# Cloudflare (to put a rebuilt site online)
# CLOUDFLARE_API_TOKEN=the token
# CLOUDFLARE_ACCOUNT_ID=the account id
"""


def state_file(work) -> Path:
    return Path(work) / "setup.json"


def read_state(work) -> dict:
    try:
        return json.loads(state_file(work).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"tier": None, "tools": {}}


def how_to_open(path: Path) -> str:
    if os.name == "nt":
        return f"Press the Windows key and R together, paste this, and press Enter:  notepad \"{path}\""
    if platform.system() == "Darwin":
        return f"Open the Terminal app, paste this, and press Return:  open -e \"{path}\""
    return f"Open this file in any text editor: {path}"


def node_version() -> str:
    exe = shutil.which("node")
    if not exe:
        return ""
    try:
        r = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=20)
        return r.stdout.strip()
    except Exception:
        return ""


def mwg_installed() -> bool:
    """The Modern Web Guidance plugin or skill, in Claude Code's own folders."""
    base = Path(os.environ.get("CLAUDE_CONFIG_DIR") or (Path.home() / ".claude")).expanduser()
    for folder in (base / "plugins", base / "skills", Path.cwd() / ".claude" / "skills", Path.cwd() / ".agents" / "skills"):
        try:
            if folder.is_dir() and any("modern-web-guidance" in str(p).lower() for p in folder.rglob("*") if p.is_dir()):
                return True
        except OSError:
            continue
    return False


def cmd_status(args) -> int:
    work = Path(args.work)
    state = read_state(work)
    keys = read_keys()
    print(f"Python {platform.python_version()} on {platform.system()}.")
    print(f"Work folder: {work.resolve()} ({'there' if work.is_dir() else 'not made yet'}).")
    print(f"Key file: {KEYS_FILE if KEYS_FILE.is_file() else 'none yet'}.")
    print("Rule keeping Claude's file tools out of the key file: " + ("set" if deny_rules_present() else "not set") + ".")
    try:
        from browser import find_browser
        found = find_browser()
    except Exception:
        found = ""
    print(f"Chrome or Edge: {'found' if found else 'not found'}.")
    nv = node_version()
    major = int(re.findall(r"\d+", nv)[0]) if re.findall(r"\d+", nv) else 0
    print(f"Node.js: {nv + (' (new enough)' if major >= 22 else ' (too old: Modern Web Guidance needs 22 or newer)') if nv else 'not installed'}.")
    print(f"Modern Web Guidance in Claude Code: {'installed' if mwg_installed() else 'not found'}.")
    for name in ("crawl.json", "findings.json", "gsc.json", "compare.html"):
        print(f"{name}: {'there' if (work / name).is_file() else 'not yet'}.")
    for tool, names in KEY_NAMES.items():
        print(f"{TOOLS[tool]} keys: " + ", ".join(f"{name} {'set' if keys.get(name) else 'not set'}" for name in names) + ".")
    if state.get("tier"):
        print(f"They chose: {state['tier']}.")
    if state.get("platform"):
        print(f"Their site runs on: {state['platform']}" + (f", at {state['platform_path']}" if state.get("platform_path") else "") + ".")
    for tool, name in TOOLS.items():
        row = state.get("tools", {}).get(tool)
        if row:
            line = f"Progress, {name}: {row['state']} on {row['date']}"
            if row.get("come_back"):
                due = date.fromisoformat(row["come_back"]) <= date.today()
                line += f", come back {row['come_back']}" + (" (that day has come, so ask for the export now)" if due else "")
            if row.get("note"):
                line += f". {row['note']}"
            print(line + ".")
    return 0


def settings_file() -> Path:
    folder = os.environ.get("CLAUDE_CONFIG_DIR")
    return (Path(folder).expanduser() if folder else Path.home() / ".claude") / "settings.json"


def deny_rules_present() -> bool:
    try:
        deny = json.loads(settings_file().read_text(encoding="utf-8")).get("permissions", {}).get("deny", [])
    except (OSError, ValueError, AttributeError):
        return False
    return all(rule in deny for rule in DENY_RULES)


def cmd_deny_rule(args) -> int:
    path = settings_file()
    if not args.add:
        print(f"This would add these lines to the deny list in {path}:")
        for rule in DENY_RULES:
            print(f"  {rule}")
        print("They stop Claude's own file tools, and commands like cat, from opening your key file or your approval codes. They do not stop a script that opens "
              "a file itself, and this skill's scripts need the key file. Nothing was changed. Add them only if the person says yes.")
        return 0
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        if not isinstance(data, dict) or not isinstance(data.get("permissions", {}), dict) or not isinstance(data.get("permissions", {}).get("deny", []), list):
            raise ValueError
    except (OSError, ValueError):
        print(f"{path} is not in a shape I can safely edit, so I changed nothing. Add these lines by hand: " + ", ".join(DENY_RULES))
        return 1
    deny = data.setdefault("permissions", {}).setdefault("deny", [])
    missing = [rule for rule in DENY_RULES if rule not in deny]
    if not missing:
        print("The rule is already there. Nothing was changed.")
        return 0
    deny.extend(missing)
    if path.is_file():
        path.with_name(path.name + ".before-web-skill").write_bytes(path.read_bytes())
    path.parent.mkdir(parents=True, exist_ok=True)
    save_json(path, data)
    print(f"Added the rule to {path}. It applies from the next session. Your old copy is beside it, ending in .before-web-skill.")
    return 0


def cmd_keys_file(args) -> int:
    path = KEYS_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_file():
        text = path.read_text(encoding="utf-8-sig")
        if "PAGESPEED_API_KEY" not in text:
            with path.open("a", encoding="utf-8", newline="\n") as fh:
                fh.write("\n# Google PageSpeed (free)\n# PAGESPEED_API_KEY=the key from Google Cloud\n")
            print(f"The key file is already there; I added a commented line for the PageSpeed key: {path}")
        else:
            print(f"The key file is already there: {path}")
    else:
        path.write_text(TEMPLATE, encoding="utf-8", newline="\n")
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass
        print(f"Made the key file: {path}")
    lock_down_keys()
    print(how_to_open(path))
    return 0


def cmd_mark(args) -> int:
    state = read_state(args.work)
    row = {"state": args.state, "date": date.today().isoformat()}
    if args.note:
        row["note"] = args.note
    if args.days:
        row["come_back"] = (date.today() + timedelta(days=args.days)).isoformat()
    state.setdefault("tools", {})[args.tool] = row
    save_json(state_file(args.work), state)
    print(f"Saved: {TOOLS[args.tool]} is {args.state}.")
    return 0


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # a key never follows a redirect to another address


def cf_get(path: str, token: str):
    req = urllib.request.Request(CF_API + path, headers={"Authorization": f"Bearer {token}", "User-Agent": "web-skill"})
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode("utf-8") or "{}")
        except ValueError:
            body = {}
        return e.code, body


def cmd_check_cloudflare(args) -> int:
    keys = read_keys()
    account, token = keys.get("CLOUDFLARE_ACCOUNT_ID", ""), keys.get("CLOUDFLARE_API_TOKEN", "")
    if not account or not token:
        missing = [k for k in KEY_NAMES["cloudflare"] if not keys.get(k)]
        print(f"Not set yet in the key file: {', '.join(missing)}. Open it with keys-file, fill them in, save, and run this again.")
        return 2
    if not re.fullmatch(r"[0-9a-fA-F]{32}", account):
        print("The account ID does not look right. It is 32 letters and numbers, copied from the Cloudflare dashboard. "
            "Copy it again with the steps in the guide, put it in the key file, save, and run this again.")
        return 2
    try:
        status, body = cf_get(f"/accounts/{account}/pages/projects", token)
    except (urllib.error.URLError, OSError) as e:
        print(f"Could not reach Cloudflare ({getattr(e, 'reason', e)}). Check the internet connection and run this again.")
        return 1
    if status == 200 and body.get("success"):
        names = [p.get("name", "?") for p in body.get("result") or []]
        print("Cloudflare key works. It can see your Pages sites" + (f": {', '.join(names)}." if names else ", and there are none yet. That is fine."))
        return 0
    if status in (401, 403):
        print("Cloudflare said no to this key. Either the token was copied wrong, it has expired, or it lacks the "
            "Cloudflare Pages Edit permission. Make a new one with the steps in the guide, put it in the key file, and run this again.")
        return 2
    if status == 404:
        print("Cloudflare did not find that account. The account ID is probably wrong. Copy it again and run this again.")
        return 2
    msgs = "; ".join(str(e.get("message", "")) for e in (body.get("errors") or [])) or "no reason given"
    print(f"Cloudflare answered {status}: {msgs}. Nothing was changed. Try again in a minute.")
    return 1


def cmd_tier(args) -> int:
    state = read_state(args.work)
    state["tier"] = args.tier
    save_json(state_file(args.work), state)
    print(f"Saved: {args.tier}.")
    return 0


def cmd_platform(args) -> int:
    state = read_state(args.work)
    state["platform"] = args.platform
    if args.path:
        state["platform_path"] = str(Path(args.path).expanduser().resolve())
    save_json(state_file(args.work), state)
    print(f"Saved: the site runs on {args.platform}.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="What is set up so far.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    one = sub.add_parser("status")
    one.add_argument("--work", default="web-work")
    sub.add_parser("keys-file")
    two = sub.add_parser("tier")
    two.add_argument("tier", choices=["basic", "full", "pick"])
    two.add_argument("--work", default="web-work")
    three = sub.add_parser("mark")
    three.add_argument("tool", choices=sorted(TOOLS))
    three.add_argument("state", choices=["done", "skipped", "later"])
    three.add_argument("--note", default="")
    three.add_argument("--days", type=int, default=0)
    three.add_argument("--work", default="web-work")
    four = sub.add_parser("platform")
    four.add_argument("platform", choices=PLATFORMS)
    four.add_argument("--path", default="")
    four.add_argument("--work", default="web-work")
    sub.add_parser("check-cloudflare")
    five = sub.add_parser("deny-rule")
    five.add_argument("--add", action="store_true", help="add it; only after the person says yes")
    args = ap.parse_args()
    return {"status": cmd_status, "keys-file": cmd_keys_file, "mark": cmd_mark, "tier": cmd_tier, "platform": cmd_platform, "check-cloudflare": cmd_check_cloudflare,
            "deny-rule": cmd_deny_rule}[args.cmd](args)


if __name__ == "__main__":
    run_main(main)
