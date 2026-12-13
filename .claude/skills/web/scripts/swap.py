#!/usr/bin/env python3
"""swap.py: put rebuilt pages into a site that lives as files (a folder, a Git repo, a static host's
upload folder), one approved file at a time. Standard library only.

    python swap.py plan    --site <their site folder> --rebuilt web-work/rebuilt --out web-work/swap.json
    python swap.py approve --plan web-work/swap.json --id S1 [S2 ...] --said "their exact words"
    python swap.py apply   --plan web-work/swap.json --id S1 [S2 ...]
    python swap.py undo    --plan web-work/swap.json --id S1 --said "their exact words"

`plan` lists every file the rebuild would add or replace, with what changes, and touches nothing.
A yes is recorded against one id and bound to the exact file contents, so a file changed after the
yes needs a new yes. `apply` refuses any id without a matching yes, copies the replaced file into a
backup folder beside the site first, and never deletes an old page: old addresses are kept, and
the rebuilt _redirects file says where each one now goes. It never commits, pushes or publishes:
nothing is live until the owner publishes their usual way, which Claude walks them through.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seolib import die, load_json, run_main, save_json  # noqa: E402

SKIP_DIRS = {"notes", "drafts", ".site", "brain"}
SKIP_FILES = {"site.json"}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files_of(rebuilt: Path) -> list:
    out = []
    for f in sorted(rebuilt.rglob("*")):
        rel = f.relative_to(rebuilt)
        if not f.is_file() or rel.parts[0] in SKIP_DIRS or rel.name in SKIP_FILES or any(p.startswith(".") for p in rel.parts):
            continue
        out.append(rel)
    return out


def cmd_plan(args) -> int:
    site, rebuilt = Path(args.site).expanduser().resolve(), Path(args.rebuilt).expanduser().resolve()
    if not site.is_dir():
        die(f"There is no folder at {site}. Ask where their site's files are.")
    if not (rebuilt / "index.html").is_file():
        die(f"There is no rebuilt site at {rebuilt}. Build it first.")
    if rebuilt == site or site in rebuilt.parents:
        die("The rebuilt folder is inside their site folder. Keep them apart, then plan again.")
    rows = []
    for i, rel in enumerate(files_of(rebuilt), 1):
        new = rebuilt / rel
        old = site / rel
        kind = "replace" if old.is_file() else "add"
        if kind == "replace" and sha(old) == sha(new):
            continue
        rows.append({"id": f"S{len(rows) + 1}", "file": rel.as_posix(), "action": kind, "sha": sha(new),
                     "bytes": new.stat().st_size, "old_sha": sha(old) if old.is_file() else ""})
    git = (site / ".git").exists()
    save_json(args.out, {"site": str(site), "rebuilt": str(rebuilt), "git": git, "changes": rows})
    print(f"{len(rows)} file changes for {site} ({'a Git repo' if git else 'a folder'}). Nothing was changed.")
    for r in rows:
        print(f"  {r['id']}: {r['action']} {r['file']}")
    kept = sorted(p.relative_to(site).as_posix() for p in site.rglob("*.htm*") if p.is_file() and not (rebuilt / p.relative_to(site)).exists()
                  and ".git" not in p.relative_to(site).parts)[:30]
    if kept:
        print("Old pages left where they are (never deleted here; the rebuilt _redirects file says where each address goes now): " + ", ".join(kept))
    print(f"Saved to {args.out}. Show the owner each change and record each yes with approve.")
    return 0


def approvals_path(plan: Path) -> Path:
    return plan.with_name(plan.stem + "-approvals.json")


def cmd_approve(args) -> int:
    plan_path = Path(args.plan)
    plan = load_json(plan_path, "swap plan")
    rows = {r["id"]: r for r in plan["changes"]}
    approvals = load_json(approvals_path(plan_path), "approvals") if approvals_path(plan_path).is_file() else {}
    if not args.said.strip():
        die("Record the owner's own words with --said.")
    for cid in args.id:
        if cid not in rows:
            print(f"{cid}: there is no such change in the plan.")
            continue
        new = Path(plan["rebuilt"]) / rows[cid]["file"]
        if not new.is_file() or sha(new) != rows[cid]["sha"]:
            print(f"{cid}: the rebuilt file changed since the plan was made. Plan again and show it again. Not recorded.")
            continue
        approvals[cid] = {"sha": rows[cid]["sha"], "said": args.said, "at": datetime.now().isoformat(timespec="seconds")}
        print(f"{cid}: yes recorded for {rows[cid]['action']} {rows[cid]['file']}.")
    save_json(approvals_path(plan_path), approvals)
    return 0


def cmd_apply(args) -> int:
    plan_path = Path(args.plan)
    plan = load_json(plan_path, "swap plan")
    rows = {r["id"]: r for r in plan["changes"]}
    approvals = load_json(approvals_path(plan_path), "approvals") if approvals_path(plan_path).is_file() else {}
    site, rebuilt = Path(plan["site"]), Path(plan["rebuilt"])
    backup = site.parent / f"{site.name}-web-backup-{datetime.now():%Y%m%d-%H%M%S}"
    done, refused = [], []
    for cid in args.id:
        row = rows.get(cid)
        if not row:
            refused.append(f"{cid}: not in the plan")
            continue
        new = rebuilt / row["file"]
        yes = approvals.get(cid)
        if not yes:
            refused.append(f"{cid}: nobody has said yes to this one")
            continue
        if not new.is_file() or sha(new) != yes["sha"] or yes["sha"] != row["sha"]:
            refused.append(f"{cid}: the file changed after the yes, so the yes no longer counts")
            continue
        target = site / row["file"]
        if target.is_file():
            if row["old_sha"] and sha(target) != row["old_sha"]:
                refused.append(f"{cid}: {row['file']} in the site changed since the plan; plan again so the owner sees the current file")
                continue
            (backup / row["file"]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, backup / row["file"])
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(new, target)
        done.append(f"{cid}: {row['action']} {row['file']}")
    for line in done:
        print("Changed " + line)
    for line in refused:
        print("NOT changed " + line)
    if done and backup.exists():
        print(f"The files it replaced are kept in {backup}")
    if done:
        print("Nothing is live yet. " + ("It is a Git repo: show them git status and git diff, then walk them through committing and pushing. "
                                         "Pushing is what publishes on most hosts, so that step is theirs." if plan.get("git") else
                                         "Publish the folder the owner's usual way; walk them through it."))
    return 1 if refused and not done else 0


def cmd_undo(args) -> int:
    plan = load_json(Path(args.plan), "swap plan")
    site = Path(plan["site"])
    rows = {r["id"]: r for r in plan["changes"]}
    backups = sorted(site.parent.glob(f"{site.name}-web-backup-*"), reverse=True)
    for cid in args.id:
        row = rows.get(cid)
        if not row:
            print(f"{cid}: not in the plan.")
            continue
        target = site / row["file"]
        if row["action"] == "add":
            if target.is_file() and sha(target) == row["sha"]:
                target.unlink()
                print(f"Removed {row['file']}, which the rebuild had added.")
            else:
                print(f"{row['file']} is not the rebuilt version, so I left it.")
            continue
        src = next((b / row["file"] for b in backups if (b / row["file"]).is_file()), None)
        if not src:
            print(f"NOT put back {row['file']}: no backup found.")
            continue
        shutil.copy2(src, target)
        print(f"Put back {row['file']} from {src.parent}.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Put rebuilt pages into a site kept as files, one approved file at a time.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--site", required=True)
    p.add_argument("--rebuilt", default="web-work/rebuilt")
    p.add_argument("--out", default="web-work/swap.json")
    for name in ("approve", "apply", "undo"):
        q = sub.add_parser(name)
        q.add_argument("--plan", default="web-work/swap.json")
        q.add_argument("--id", nargs="+", required=True)
        if name in ("approve", "undo"):
            q.add_argument("--said", required=True)
    args = ap.parse_args()
    return {"plan": cmd_plan, "approve": cmd_approve, "apply": cmd_apply, "undo": cmd_undo}[args.cmd](args)


if __name__ == "__main__":
    run_main(main)
