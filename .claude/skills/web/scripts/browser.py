"""browser.py: drive Chrome or Edge with no window, using only the standard library.

Finds a Chrome, Edge or Chromium already on the computer, starts it headless with its own empty
profile in a temporary folder (never the person's own browser profile), talks to it over the
DevTools protocol, and closes it again. One browser at a time; it is always closed at the end,
by its own process only.
"""
from __future__ import annotations

import base64
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.parse import urlsplit


def find_browser() -> str:
    """The path of a Chrome, Edge or Chromium on this computer, or ''."""
    given = os.environ.get("SITE_BROWSER", "").strip()
    if given:
        return given if Path(given).is_file() else ""
    cands = []
    if os.name == "nt":
        for base in (os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramFiles"), os.environ.get("LOCALAPPDATA")):
            if base:
                cands += [Path(base) / "Microsoft/Edge/Application/msedge.exe",
                          Path(base) / "Google/Chrome/Application/chrome.exe"]
    elif sys.platform == "darwin":
        for root in (Path("/Applications"), Path.home() / "Applications"):
            cands += [root / "Google Chrome.app/Contents/MacOS/Google Chrome",
                      root / "Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                      root / "Chromium.app/Contents/MacOS/Chromium",
                      root / "Brave Browser.app/Contents/MacOS/Brave Browser"]
    for c in cands:
        if c.is_file():
            return str(c)
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"):
        hit = shutil.which(name)
        if hit:
            return hit
    return ""


class WebSocket:
    """Just enough of a websocket client for the DevTools protocol."""

    def __init__(self, url: str):
        u = urlsplit(url)
        self.sock = socket.create_connection((u.hostname, u.port), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall((f"GET {u.path} HTTP/1.1\r\nHost: {u.hostname}:{u.port}\r\nUpgrade: websocket\r\n"
                           f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        self.buf = bytearray()
        while b"\r\n\r\n" not in self.buf:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise ConnectionError("the browser closed the connection")
            self.buf += chunk
        head, _, rest = bytes(self.buf).partition(b"\r\n\r\n")
        if b" 101 " not in head.split(b"\r\n", 1)[0]:
            raise ConnectionError("the browser refused the connection")
        self.buf = bytearray(rest)

    def send(self, text: str) -> None:
        data = text.encode("utf-8")
        n = len(data)
        head = bytearray([0x81])
        if n < 126:
            head.append(0x80 | n)
        elif n < 65536:
            head.append(0x80 | 126)
            head += struct.pack(">H", n)
        else:
            head.append(0x80 | 127)
            head += struct.pack(">Q", n)
        mask = os.urandom(4)
        head += mask
        masked = (int.from_bytes(data, "big") ^ int.from_bytes((mask * (n // 4 + 1))[:n], "big")).to_bytes(n, "big") if n else b""
        self.sock.sendall(bytes(head) + masked)

    def _take(self, n: int) -> bytes:
        while len(self.buf) < n:
            chunk = self.sock.recv(1 << 20)
            if not chunk:
                raise ConnectionError("the browser closed the connection")
            self.buf += chunk
        part = bytes(self.buf[:n])
        del self.buf[:n]
        return part

    def recv(self) -> str:
        parts = []
        while True:
            b1, b2 = self._take(2)
            fin, op = b1 & 0x80, b1 & 0x0F
            n = b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._take(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._take(8))[0]
            mask = self._take(4) if b2 & 0x80 else b""
            data = self._take(n)
            if mask:
                data = bytes(c ^ mask[i % 4] for i, c in enumerate(data))
            if op == 0x8:
                raise ConnectionError("the browser closed the connection")
            if op == 0x9:
                continue
            if op in (0x1, 0x2, 0x0):
                parts.append(data)
                if fin:
                    return b"".join(parts).decode("utf-8", "replace")

    def close(self) -> None:
        try:
            self.sock.close()
        except OSError:
            pass


class Browser:
    """A headless Chrome or Edge with a throwaway profile. Use with `with`."""

    def __init__(self, exe: str):
        try:
            self._start(exe, 45)
        except RuntimeError:
            self._start(exe, 90)   # a first start on a new computer can be slow; try once more with longer

    def _start(self, exe: str, wait: int) -> None:
        self.exe = exe
        self.tmp = tempfile.mkdtemp(prefix="site-browser-")
        args = [exe, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={self.tmp}", "--no-first-run",
                "--no-default-browser-check", "--disable-extensions", "--disable-sync", "--hide-scrollbars",
                "--mute-audio", "--disable-gpu", "--allow-file-access-from-files", "about:blank"]
        flags = {"creationflags": getattr(subprocess, "CREATE_NO_WINDOW", 0)} if os.name == "nt" else {}
        self.proc = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **flags)
        port_file = Path(self.tmp) / "DevToolsActivePort"
        deadline = time.time() + wait
        while time.time() < deadline:
            if port_file.is_file():
                lines = port_file.read_text(encoding="utf-8", errors="replace").split()
                if len(lines) >= 2:
                    break
            if self.proc.poll() is not None:
                self.close()
                raise RuntimeError("the browser stopped as soon as it started")
            time.sleep(0.2)
        else:
            self.close()
            raise RuntimeError(f"the browser did not start within {wait} seconds")
        self.ws = WebSocket(f"ws://127.0.0.1:{lines[0]}{lines[1]}")
        self.next_id = 0
        self.events = []

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def call(self, method: str, params: dict | None = None, session: str = "", timeout: float = 90):
        self.next_id += 1
        msg = {"id": self.next_id, "method": method, "params": params or {}}
        if session:
            msg["sessionId"] = session
        self.ws.send(json.dumps(msg))
        self.ws.sock.settimeout(timeout)
        while True:
            reply = json.loads(self.ws.recv())
            if reply.get("id") == self.next_id:
                if "error" in reply:
                    raise RuntimeError(f"{method}: {reply['error'].get('message', reply['error'])}")
                return reply.get("result", {})
            if "method" in reply:
                self.events.append(reply)

    def wait_event(self, name: str, session: str, timeout: float = 45) -> bool:
        deadline = time.time() + timeout
        while time.time() < deadline:
            for i, ev in enumerate(self.events):
                if ev.get("method") == name and ev.get("sessionId") == session:
                    del self.events[: i + 1]
                    return True
            self.ws.sock.settimeout(max(0.5, deadline - time.time()))
            try:
                self.events.append(json.loads(self.ws.recv()))
            except (socket.timeout, TimeoutError):
                return False
        return False

    def page(self, width: int, height: int, mobile: bool = False, scale: float = 1) -> "Page":
        target = self.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        session = self.call("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
        p = Page(self, target, session)
        self.call("Page.enable", session=session)
        p.size(width, height, mobile, scale)
        return p

    def close(self) -> None:
        ws = getattr(self, "ws", None)
        if ws is not None:
            try:
                self.next_id += 1
                ws.send(json.dumps({"id": self.next_id, "method": "Browser.close", "params": {}}))
            except Exception:
                pass
            ws.close()
            self.ws = None
        try:
            self.proc.wait(timeout=15)
        except Exception:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=10)
            except Exception:
                pass
        for _ in range(10):
            try:
                shutil.rmtree(self.tmp)
                break
            except OSError:
                time.sleep(0.5)


class Page:
    def __init__(self, browser: Browser, target: str, session: str):
        self.b, self.target, self.session = browser, target, session
        self.width = 0

    def size(self, width: int, height: int, mobile: bool = False, scale: float = 1) -> None:
        self.width = width
        self.b.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": scale,
                                                           "mobile": mobile}, self.session)

    def go(self, url: str, settle: float = 0.4) -> None:
        self.b.events.clear()
        self.b.call("Page.navigate", {"url": url}, self.session)
        self.b.wait_event("Page.loadEventFired", self.session)
        cap = "new Promise(r => setTimeout(r, 10000))"
        self.eval(f"Promise.race([document.fonts ? document.fonts.ready : true, {cap}]).then(() => true)", wait=True)
        # Pictures set to load lazily wait for a scroll that never comes in a page with no window.
        self.eval("document.querySelectorAll('img[loading=\"lazy\"]').forEach(i => { i.loading = 'eager'; }); true")
        self.eval("Promise.race([Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => "
                  f"{{ i.onload = i.onerror = r; }}))), {cap}]).then(() => true)", wait=True)
        time.sleep(settle)

    def eval(self, expression: str, wait: bool = False):
        r = self.b.call("Runtime.evaluate", {"expression": expression, "awaitPromise": wait, "returnByValue": True}, self.session)
        if r.get("exceptionDetails"):
            raise RuntimeError("a page script failed: " + str(r["exceptionDetails"].get("text", ""))[:200])
        return r.get("result", {}).get("value")

    def shot(self, path: Path, y: int = 0, height: int = 0, fmt: str = "png") -> None:
        """A picture of the page from y down, height tall (0 means the whole page), at the page's width."""
        if not height:
            height = int(self.eval("Math.ceil(document.documentElement.scrollHeight)") or 800)
        params = {"format": fmt, "captureBeyondViewport": True, "fromSurface": True,
                  "clip": {"x": 0, "y": y, "width": self.width, "height": height, "scale": 1}}
        data = self.b.call("Page.captureScreenshot", params, self.session, timeout=120)["data"]
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_bytes(base64.b64decode(data))

    def close(self) -> None:
        try:
            self.b.call("Target.closeTarget", {"targetId": self.target})
        except Exception:
            pass


def file_url(path: Path) -> str:
    return Path(path).resolve().as_uri()
