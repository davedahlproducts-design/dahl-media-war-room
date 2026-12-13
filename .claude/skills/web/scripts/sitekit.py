"""sitekit.py: small helpers shared by the site scripts. Standard library only."""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

CONFIG = Path.home() / ".config" / "claude-skills"
KEYS_FILE = CONFIG / "keys.env"
STATE_DIR = CONFIG / "web"
CODE_FILE = CONFIG / "web-publish-code.txt"
BUSINESS_POINTER = CONFIG / "business-folder.txt"
CF_API = os.environ.get("SITE_CF_API", "https://api.cloudflare.com/client/v4")

# What never goes online: hidden files and folders (the .site record, .git), drafts,
# notes, the facts file, any Markdown, and a brain folder if one is ever inside the site.
# Everything else in the folder is the website.
SKIP_DIRS = {"drafts", "notes", "brain"}
SKIP_FILES = {"site.json", "thumbs.db", "desktop.ini"}
SKIP_SUFFIXES = {".md"}

POSIX = os.name != "nt"


def setup_output() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def out(message: str = "") -> None:
    print(message, flush=True)


def die(message: str, code: int = 1) -> None:
    """Stop with one plain sentence and no stack trace."""
    print(message, flush=True)
    sys.exit(code)


def run_main(main) -> None:
    """Run a script's main so any surprise ends in a plain sentence."""
    setup_output()
    try:
        sys.exit(main() or 0)
    except KeyboardInterrupt:
        die("Stopped.")
    except SystemExit:
        raise
    except Exception as exc:  # the promise is: never a stack trace
        die(f"This step failed: {type(exc).__name__}: {exc}. Nothing was published. Try it once more; if it fails "
            "again, tell Claude what you were doing and it can look into this step by hand.")


def lock_down_keys() -> None:
    """Folder 700 and file 600 where the system has such modes. Never stops a run."""
    if not POSIX:
        return
    for path, mode in ((CONFIG, 0o700), (KEYS_FILE, 0o600), (CODE_FILE, 0o600)):
        try:
            if path.exists():
                os.chmod(path, mode)
        except OSError:
            pass


def read_keys() -> dict:
    """Read ~/.config/claude-skills/keys.env. Values are never printed."""
    lock_down_keys()
    found = {}
    try:
        text = KEYS_FILE.read_text(encoding="utf-8-sig")
    except OSError:
        return found
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[7:]
        key, _, value = line.partition("=")
        value = value.strip().strip('"').strip("'")
        if value:
            found[key.strip()] = value
    return found


def save_json(path, data) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


def load_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def site_root(arg) -> Path:
    site = Path(arg).expanduser().resolve()
    if not site.is_dir():
        die(f"There is no folder at {site}. Check the path, or make the site first with new_site.py.")
    return site


def site_facts(site: Path) -> dict:
    return load_json(site / "site.json", {}) or {}


def is_publishable(rel: Path) -> bool:
    parts = rel.parts
    if any(p.startswith(".") for p in parts):
        return False
    if len(parts) > 1 and parts[0].lower() in SKIP_DIRS:
        return False
    if rel.name.lower() in SKIP_FILES and len(parts) == 1:
        return False
    if rel.name.lower() in ("thumbs.db", "desktop.ini"):
        return False
    if rel.suffix.lower() in SKIP_SUFFIXES:
        return False
    return True


def publishable(site: Path) -> list[str]:
    """Every file that would go online, as sorted paths relative to the site folder."""
    found = []
    for f in site.rglob("*"):
        if f.is_file() and not f.is_symlink():
            rel = f.relative_to(site)
            if is_publishable(rel):
                found.append(rel.as_posix())
    return sorted(found)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def manifest(site: Path) -> dict:
    return {rel: sha256_file(site / rel) for rel in publishable(site)}


def fingerprint(files: dict) -> str:
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode("utf-8")).hexdigest()


def changes_between(old: dict, new: dict) -> dict:
    return {
        "added": sorted(k for k in new if k not in old),
        "changed": sorted(k for k in new if k in old and old[k] != new[k]),
        "removed": sorted(k for k in old if k not in new),
    }


def how_to_open(path: Path) -> str:
    if os.name == "nt":
        return f"Press the Windows key and R together, paste this, and press Enter:  notepad \"{path}\""
    if sys.platform == "darwin":
        return f"Open the Terminal app, paste this, and press Return:  open -e \"{path}\""
    return f"Open this file in any text editor: {path}"


def open_for_owner(path: Path) -> bool:
    try:
        if os.name == "nt":
            subprocess.Popen(["notepad", str(path)])
        elif sys.platform == "darwin":
            subprocess.Popen(["open", "-e", str(path)])
        else:
            return False
    except OSError:
        return False
    return True


def safe_arg(text: str) -> str:
    """A value for a line the owner pastes into a shell. Git Bash and PowerShell read this the same way, or it is refused."""
    if not re.fullmatch(r"[\w :/.\-()'+,@~]+", text):
        raise ValueError(f"This path has characters that are not safe in a line you paste into a shell: {text}. "
                         "Move the site to a plainly named folder and run this again.")
    return f'"{text}"'


def python_call() -> str:
    """Starts Python the same way in Git Bash and PowerShell, because a ! line on Windows can land in either."""
    exe = Path(sys.executable).as_posix()
    if not POSIX:
        if re.fullmatch(r"[\w:/.\-()]+", exe) and os.path.lexists(exe):
            return exe
        for name in ("py", "python", "python3"):
            if shutil.which(name):
                return name
    return safe_arg(exe)


def settings_file() -> Path:
    folder = os.environ.get("CLAUDE_CONFIG_DIR")
    return (Path(folder).expanduser() if folder else Path.home() / ".claude") / "settings.json"


# ---------------------------------------------------------------- the business folder and its brain

SYNC_WORDS = ("onedrive", "dropbox", "google drive", "googledrive", "my drive", "shared drives", "icloud",
              "mobile documents", "cloudstorage", "sharepoint", "box sync")


def too_wide(folder: Path) -> str:
    """Why a folder cannot be the business folder (a home folder or a whole drive), or ''."""
    folder = folder.resolve()
    if folder.parent == folder:
        return f"{folder} is a whole drive"
    try:
        if folder == Path.home().resolve():
            return f"{folder} is your home folder"
    except OSError:
        pass
    return ""


SKILLS_REFUSED = "run from inside the skills folder"


def skills_folders() -> list:
    """The skills folders: the one this skill sits in, and the user's own (~/.claude/skills or $CLAUDE_CONFIG_DIR/skills)."""
    found = [Path(__file__).resolve().parents[2]]
    folder = os.environ.get("CLAUDE_CONFIG_DIR")
    for base in ([Path(folder).expanduser()] if folder else []) + [Path.home() / ".claude"]:
        try:
            found.append((base / "skills").resolve())
        except OSError:
            pass
    return found


def in_skills_folder(folder) -> bool:
    """True when the folder is a skills folder or inside one, where no business folder can be."""
    folder = Path(folder).expanduser().resolve()
    for root in skills_folders():
        try:
            folder.relative_to(root)
            return True
        except ValueError:
            pass
    return False


def skills_refusal(here) -> str:
    return (f"{SKILLS_REFUSED} ({here}), so nothing was searched. Run the command from the folder Claude Code was "
            "opened in, never after a cd into the skill folder, or add --start with the folder they opened. "
            "If you do not know that folder, ask: \"Which folder holds your business?\"")


def find_business(start=None):
    """The business folder, found the one way every skill finds it, as (folder, how) or (None, why).

    In order: the start folder if it holds brain/, a parent up to 3 levels up that holds brain/,
    then the path in ~/.config/claude-skills/business-folder.txt. It never searches the computer,
    and it never searches from inside a skills folder: run from there, it finds nothing and says why."""
    here = Path(start or Path.cwd()).expanduser().resolve()
    while not here.exists() and here.parent != here:
        here = here.parent
    if in_skills_folder(here):
        return None, skills_refusal(here)
    for depth, folder in enumerate([here] + list(here.parents)[:3]):
        if (folder / "brain").is_dir() and not too_wide(folder):
            return folder, "this folder" if depth == 0 else f"{depth} folder(s) up from {here}"
    try:
        saved = BUSINESS_POINTER.read_text(encoding="utf-8-sig").strip().strip('"')
    except OSError:
        saved = ""
    if saved:
        folder = Path(saved).expanduser()
        if (folder / "brain").is_dir() and not too_wide(folder):
            return folder.resolve(), f"saved in {BUSINESS_POINTER}"
        return None, f"the saved business folder {folder} is gone or has no brain folder"
    return None, "no folder with a brain folder in it was found here or up to 3 levels up, and none is saved"


def set_business(path) -> Path:
    """Make brain/ in the folder the owner named and save the pointer. Refuses a home folder or a whole drive."""
    folder = Path(path).expanduser().resolve()
    why = too_wide(folder)
    if why:
        raise ValueError(f"{why}. It needs to be the one folder that holds the business. Ask which folder that is.")
    if not folder.is_dir():
        raise ValueError(f"There is no folder at {folder}. Check the path with the owner.")
    (folder / "brain").mkdir(exist_ok=True)
    BUSINESS_POINTER.parent.mkdir(parents=True, exist_ok=True)
    BUSINESS_POINTER.write_text(str(folder) + "\n", encoding="utf-8")
    return folder


def shared_or_synced(folder: Path) -> list:
    """Reasons the business folder may be seen by other people: a git remote, or a synced or shared folder."""
    found = []
    for d in [folder] + list(folder.parents):
        config = d / ".git" / "config"
        if config.is_file():
            try:
                if "[remote " in config.read_text(encoding="utf-8", errors="replace"):
                    found.append("it is a git folder with a remote, so a push sends it to another computer")
            except OSError:
                pass
            break
    low = str(folder).lower()
    hit = next((w for w in SYNC_WORDS if w in low), "")
    if hit:
        found.append(f"its path has {hit} in it, so it is a synced or shared folder")
    return found


FACT_HEADINGS = ("The Basics", "What We Sell And What It Costs", "Who We Serve", "Proof And Numbers",
                 "Guarantees And Policies", "What We Never Claim", "History")
PRICE_RX = re.compile("[$" + chr(0xA3) + chr(0x20AC) + r"]\s?\d[\d,]*(?:\.\d{1,2})?")
PHONE_RX = re.compile(r"\+?\(?\d[\d ().-]{6,}\d")
EMAIL_RX = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def norm_price(text: str) -> str:
    t = re.sub(r"[\s,]", "", text)
    return re.sub(r"\.0+$", "", t)


def read_facts(business: Path) -> dict:
    """brain/facts.md in the format facts-and-voice.md writes, as a dict. {} if there is none."""
    path = business / "brain" / "facts.md"
    try:
        text = path.read_text(encoding="utf-8-sig")
    except OSError:
        return {}
    sections, current = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1)
            sections[current] = []
        elif current and line.lstrip().startswith("- "):
            item = re.sub(r"\s*\(Source:[^)]*\)\s*\.?\s*$", "", line.strip()[2:]).strip()
            if item and item.lower() != "nothing confirmed yet.":
                sections[current].append(item)
    title = re.search(r"^#\s+Facts:\s*(.+?)\s*$", text, re.M)
    basics = sections.get("The Basics", [])

    def value_of(item: str) -> str:
        return item.split(":", 1)[1].strip().rstrip(".") if ":" in item else item.rstrip(".")

    def pick(words, rx=None):
        for item in basics:
            low = item.lower()
            if any(w in low for w in words):
                if rx:
                    m = rx.search(item)
                    if m:
                        return m.group(0).strip()
                else:
                    return value_of(item)
        return ""

    return {
        "path": str(path), "text": text, "sections": sections,
        "name": title.group(1) if title else "",
        "phone": pick(("phone", "call", "text us"), PHONE_RX),
        "email": pick(("email", "e-mail"), EMAIL_RX),
        "address": pick(("address", "located", "find us", "we are at", "shop is at")),
        "hours": pick(("hours", "open ")),
        "prices": {norm_price(p) for p in PRICE_RX.findall(text)},
    }


def voice_files(business: Path) -> list:
    return [n for n in ("voice-brand.md", "voice-me.md") if (business / "brain" / n).is_file()]


def image_size(path) -> tuple:
    """(width, height) of a JPEG, PNG, GIF, WebP or SVG file read from its header, or (0, 0)."""
    try:
        data = Path(path).read_bytes()[:262144]
    except OSError:
        return 0, 0
    try:
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
        if data[:6] in (b"GIF87a", b"GIF89a"):
            return int.from_bytes(data[6:8], "little"), int.from_bytes(data[8:10], "little")
        if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
            kind = data[12:16]
            if kind == b"VP8X":
                return 1 + int.from_bytes(data[24:27], "little"), 1 + int.from_bytes(data[27:30], "little")
            if kind == b"VP8 ":
                return int.from_bytes(data[26:28], "little") & 0x3FFF, int.from_bytes(data[28:30], "little") & 0x3FFF
            if kind == b"VP8L":
                b = data[21:25]
                return 1 + (((b[1] & 0x3F) << 8) | b[0]), 1 + (((b[3] & 0xF) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
        if data[:2] == b"\xff\xd8":
            i = 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    i += 1
                    continue
                marker = data[i + 1]
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
                if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                    i += 2
                    continue
                i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
        text = data.decode("utf-8", "ignore")
        if "<svg" in text:
            m = re.search(r"<svg\b[^>]*>", text, re.S)
            tag = m.group(0) if m else ""
            w = re.search(r"\bwidth=\"([\d.]+)(?:px)?\"", tag)
            h = re.search(r"\bheight=\"([\d.]+)(?:px)?\"", tag)
            if w and h:
                return int(float(w.group(1))), int(float(h.group(1)))
            vb = re.search(r"viewBox=\"[\d.\s-]*?([\d.]+)\s+([\d.]+)\"", tag)
            if vb:
                return int(float(vb.group(1))), int(float(vb.group(2)))
    except (IndexError, ValueError):
        pass
    return 0, 0
