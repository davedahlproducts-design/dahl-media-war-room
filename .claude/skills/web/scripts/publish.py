#!/usr/bin/env python3
"""publish.py: put the site online, only after the owner approves the exact change. Standard library only.

    python publish.py status  --site FOLDER                 what changed since the last publish
    python publish.py review  --site FOLDER [--no-open]     list the change, write a one-time code to a file for the owner
    python publish.py approve --site FOLDER --code CODE     the owner runs this line themselves
    python publish.py go      --site FOLDER [--project NAME]  publish to Cloudflare Pages, only if approved and unchanged since
    python publish.py zip     --site FOLDER [--out FILE]    make the upload file for publishing by hand (drag and drop)
    python publish.py record-manual --site FOLDER           after the owner uploaded the zip themselves, note it as published

The approval code is bound to a fingerprint of every file that would go online. Any edit
after the review, even one letter, voids it, and a code works once. The code is written to
~/.config/claude-skills/web-publish-code.txt and opened for the owner; it is never printed.
Publishing uses Cloudflare's own tool, Wrangler, through Node.js, with the key from
~/.config/claude-skills/keys.env. Drafts, notes, site.json, Markdown files and hidden
files never go online.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sitekit import (CODE_FILE, POSIX, changes_between, fingerprint, load_json, lock_down_keys, manifest,  # noqa: E402
                     open_for_owner, out, python_call, read_keys, run_main, safe_arg, save_json, site_facts,
                     site_root)
import check as checker  # noqa: E402

CODE_ROUNDS = 200_000
WRANGLER = "wrangler@4"


def record_dir(site: Path) -> Path:
    return site / ".site"


def published(site: Path) -> dict:
    return load_json(record_dir(site) / "published.json", {}) or {}


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def code_hash(code: str, salt: str, fp: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", code.strip().lower().encode("utf-8"), f"{salt}:{fp}".encode("utf-8"), CODE_ROUNDS).hex()


def change_lines(site: Path, old: dict, new: dict) -> list:
    ch = changes_between(old, new)
    lines = []
    for kind, label in (("added", "New"), ("changed", "Changed"), ("removed", "Taken off the site")):
        for rel in ch[kind]:
            title = ""
            if rel.endswith(".html") and kind != "removed":
                m = re.search(r"<title>(.*?)</title>", (site / rel).read_text(encoding="utf-8", errors="replace"), re.S | re.I)
                title = f"  ({m.group(1).strip()})" if m else ""
            lines.append(f"{label}: {rel}{title}")
    return lines


def must_fix(site: Path) -> list:
    return checker.check(site)["must_fix"]


def history_add(site: Path, how: str, fp: str, files: int, url: str = "") -> None:
    hist = load_json(record_dir(site) / "history.json", []) or []
    hist.append({"at": now(), "how": how, "fingerprint": fp, "files": files, **({"url": url} if url else {})})
    save_json(record_dir(site) / "history.json", hist)


def cmd_status(args) -> int:
    site = site_root(args.site)
    new, old = manifest(site), published(site)
    lines = change_lines(site, old, new)
    hist = load_json(record_dir(site) / "history.json", []) or []
    out("Last published: " + (f"{hist[-1]['at']} ({hist[-1]['how']})" if hist else "never") + ".")
    if not lines:
        out("Nothing has changed since then.")
    else:
        out(f"{len(lines)} changes since then:")
        for line in lines:
            out(f"  {line}")
    approval = load_json(record_dir(site) / "approval.json", None)
    if approval:
        same = approval.get("fingerprint") == fingerprint(new)
        out("An approval is waiting to be used" + ("." if same else ", but the site changed after it, so it no longer counts."))
    return 0


def owner_line(site: Path) -> str:
    return f"{python_call()} {safe_arg(Path(__file__).resolve().as_posix())} approve --site {safe_arg(site.as_posix())} --code THE-CODE"


def cmd_review(args) -> int:
    site = site_root(args.site)
    problems = must_fix(site)
    if problems:
        out("This cannot be reviewed yet. These must be fixed first:")
        for p in problems:
            out(f"  - {p}")
        return 2
    new, old = manifest(site), published(site)
    lines = change_lines(site, old, new)
    if not lines:
        out("Nothing has changed since the last publish, so there is nothing to approve.")
        return 2
    try:
        line_for_owner = owner_line(site)
    except ValueError as err:
        out(str(err))
        return 2
    fp = fingerprint(new)
    code, salt = secrets.token_hex(4), secrets.token_hex(16)
    save_json(record_dir(site) / "review.json", {"fingerprint": fp, "salt": salt, "hash": code_hash(code, salt, fp), "at": now()})
    (record_dir(site) / "approval.json").unlink(missing_ok=True)
    for line in lines:
        out(line)
    CODE_FILE.parent.mkdir(parents=True, exist_ok=True)
    CODE_FILE.write_text(
        f"Approval code: {code}\n\n"
        f"This approves publishing your website from {site} with exactly these {len(lines)} changes:\n\n"
        + "\n".join(lines) + "\n\n"
        "If this list differs from what Claude showed you in the chat, do not approve it.\n"
        "These go live on your website as soon as Claude publishes. If you are happy, run the line Claude gave you "
        "and put this code in place of THE-CODE.\nAny edit to the site after this makes the code stop working, and it works once.\n",
        encoding="utf-8")
    lock_down_keys()
    if POSIX:
        try:
            os.chmod(CODE_FILE, 0o600)
        except OSError:
            pass
    opened = False if args.no_open else open_for_owner(CODE_FILE)
    out("The approval code is NOT shown here. It is in a file for the owner only: " + str(CODE_FILE))
    out("I opened that file for them." if opened else "Ask the owner to open that file themselves. Do not open it for them.")
    out("Claude: never read, open, print or search that file, and never try to work the code out. Show the owner every change "
        "above in your message, because they cannot see this output. Then give the owner this line to run themselves:")
    out(line_for_owner)
    out("A plain yes or 'go ahead' is not approval. Any edit to the site changes what the code covers, so it stops working.")
    return 0


def cmd_approve(args) -> int:
    site = site_root(args.site)
    review = load_json(record_dir(site) / "review.json", None)
    if not review:
        out("There is no review waiting. Ask Claude to run the review again and show you the changes.")
        return 2
    fp = fingerprint(manifest(site))
    if fp != review.get("fingerprint"):
        out("The site changed after the review, so this code no longer covers it. Ask Claude to show you the changes again.")
        return 2
    if not hmac.compare_digest(review.get("hash", ""), code_hash(args.code, review.get("salt", ""), fp)):
        out("That approval code does not match. Check the code in the file that opened, or ask Claude to run the review again.")
        return 2
    save_json(record_dir(site) / "approval.json", {"fingerprint": fp, "at": now()})
    (record_dir(site) / "review.json").unlink(missing_ok=True)  # a code works once
    out("Approved, for these exact files. Claude can publish now.")
    return 0


def wrangler_cmd() -> list:
    custom = os.environ.get("SITE_WRANGLER", "").strip()
    if custom:
        return [sys.executable, custom] if custom.endswith(".py") else [custom]
    npx = shutil.which("npx")
    if not npx:
        raise LookupError("Node.js is not installed, so I cannot run Cloudflare's upload tool. Install Node.js with the steps "
                          "in the guide, or publish by hand with: publish.py zip")
    return [npx, "--yes", WRANGLER]


def run_wrangler(cmd: list, env: dict, secret: str):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=900)
    text = (r.stdout or "") + "\n" + (r.stderr or "")
    if secret:
        text = text.replace(secret, "[key hidden]")
    return r.returncode, text


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:50].strip("-") or "my-website"


def cmd_go(args) -> int:
    site = site_root(args.site)
    approval = load_json(record_dir(site) / "approval.json", None)
    files = manifest(site)
    fp = fingerprint(files)
    if not approval:
        out("Not published: there is no approval. Run review, show the owner the changes, and have them run the approval line themselves.")
        return 2
    if approval.get("fingerprint") != fp:
        out("Not published: the site changed after the owner approved it, so that approval no longer counts. Run review again.")
        return 2
    problems = must_fix(site)
    if problems:
        out("Not published. These must be fixed first: " + "; ".join(problems))
        return 2
    keys = read_keys()
    token, account = keys.get("CLOUDFLARE_API_TOKEN", ""), keys.get("CLOUDFLARE_ACCOUNT_ID", "")
    if not token or not account:
        out("Not published: the Cloudflare keys are not set in the key file. Set them up with the guide, or publish by hand with: publish.py zip")
        return 2
    facts = site_facts(site)
    project = args.project or facts.get("cloudflare_project") or ""
    if not project:
        out("Not published: I need the site's name on Cloudflare. Ask the owner, then run go again with --project NAME. "
            f"A good default is {slug(facts.get('name', site.name))}.")
        return 2
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,57}", project):
        out("Not published: a Cloudflare site name may use only small letters, numbers and dashes.")
        return 2
    try:
        base = wrangler_cmd()
    except LookupError as err:
        out(f"Not published. {err}")
        return 2
    env = dict(os.environ, CLOUDFLARE_API_TOKEN=token, CLOUDFLARE_ACCOUNT_ID=account, WRANGLER_SEND_METRICS="false")
    with tempfile.TemporaryDirectory(prefix="site-upload-") as td:
        stage = Path(td) / "site"
        for rel in files:
            dest = stage / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(site / rel, dest)
        if fingerprint({rel: hashlib.sha256((stage / rel).read_bytes()).hexdigest() for rel in files}) != fp:
            out("Not published: the files changed while I was copying them. Run review again.")
            return 2
        if not facts.get("project_ready"):
            out(f"Making sure the site {project} exists on Cloudflare...")
            code, text = run_wrangler(base + ["pages", "project", "create", project, "--production-branch", "main"], env, token)
            if code != 0 and "already exist" not in text.lower():
                out("Not published: Cloudflare would not create the site. What it said:")
                out(text.strip()[-1500:])
                return 1
            facts["project_ready"] = True
            facts["cloudflare_project"] = project
            save_json(site / "site.json", facts)
        out(f"Publishing {len(files)} files to {project}...")
        code, text = run_wrangler(base + ["pages", "deploy", str(stage), "--project-name", project, "--branch", "main",
                                          "--commit-dirty=true"], env, token)
    if code != 0:
        out("Not published. Cloudflare's tool reported a problem, and the live site is unchanged. What it said:")
        out(text.strip()[-1500:])
        out("The approval still stands for these exact files, so once the problem is fixed, run go again.")
        return 1
    hosts = re.findall(r"https://([A-Za-z0-9.-]+\.pages\.dev)", text)
    preview = f"https://{hosts[-1]}" if hosts else ""
    facts = site_facts(site)
    if hosts:
        labels = hosts[-1].split(".")
        # A deploy link looks like https://<version>.<site>.pages.dev; the live address drops the version part.
        live = "https://" + ".".join(labels[1:] if len(labels) > 3 else labels)
    else:
        live = facts.get("live_url") or f"https://{project}.pages.dev"
    save_json(record_dir(site) / "published.json", files)
    (record_dir(site) / "approval.json").unlink(missing_ok=True)  # an approval works once
    facts["cloudflare_project"] = project
    facts["live_url"] = live
    save_json(site / "site.json", facts)
    history_add(site, "published by Claude", fp, len(files), preview or live)
    out(f"Published. The site is live at {live}" + (f" (this exact version: {preview})" if preview and preview != live else "") + ".")
    out("Open it and look. Cloudflare can take a minute to show the new version everywhere.")
    return 0


def cmd_zip(args) -> int:
    site = site_root(args.site)
    problems = must_fix(site)
    if problems:
        out("No upload file made. These must be fixed first:")
        for p in problems:
            out(f"  - {p}")
        return 2
    files = manifest(site)
    lines = change_lines(site, published(site), files)
    target = Path(args.out).expanduser().resolve() if args.out else site.parent / f"{site.name}-upload.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            z.write(site / rel, rel)
    save_json(record_dir(site) / "manual.json", {"fingerprint": fingerprint(files), "at": now(), "zip": str(target)})
    out(f"Made the upload file: {target} ({len(files)} files; drafts, notes and site.json left out).")
    if lines:
        out(f"It holds these {len(lines)} changes since the last publish:")
        for line in lines:
            out(f"  {line}")
    else:
        out("Nothing changed since the last publish.")
    out("The owner uploads it themselves in Cloudflare. Walk them through it with the guide, then run record-manual when they say done.")
    return 0


def cmd_record_manual(args) -> int:
    site = site_root(args.site)
    pending = load_json(record_dir(site) / "manual.json", None)
    if not pending:
        out("There is no upload file waiting. Make one with zip first.")
        return 2
    files = manifest(site)
    if fingerprint(files) != pending.get("fingerprint"):
        out("The site changed after the upload file was made, so I cannot tell what is live. Make a new upload file and upload that.")
        return 2
    save_json(record_dir(site) / "published.json", files)
    (record_dir(site) / "manual.json").unlink(missing_ok=True)
    history_add(site, "uploaded by hand", pending["fingerprint"], len(files))
    out("Noted as published. Next time I will show only what changed after this.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Publish the site, only after the owner approves.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("status", "review", "approve", "go", "zip", "record-manual"):
        p = sub.add_parser(name)
        p.add_argument("--site", required=True)
        if name == "review":
            p.add_argument("--no-open", action="store_true")
        if name == "approve":
            p.add_argument("--code", required=True)
        if name == "go":
            p.add_argument("--project", default="")
        if name == "zip":
            p.add_argument("--out", default="")
    args = ap.parse_args()
    return {"status": cmd_status, "review": cmd_review, "approve": cmd_approve, "go": cmd_go, "zip": cmd_zip,
            "record-manual": cmd_record_manual}[args.cmd](args)


if __name__ == "__main__":
    run_main(main)
