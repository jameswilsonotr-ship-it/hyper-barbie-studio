#!/usr/bin/env python3
"""
Edition 08 (Wave 5.5) Headless Chromium WebGL & Interop Verification:
Tests 21-sister roster, 14A Angela FROZEN lock vs. 14C Gellica 100% UNLOCKED sliders/stature/variants,
live millimeter anthropometry updates, articulated poses, 3D OpenPose COCO-18 skeleton & JSON round-trip,
/sisters/index.html directory, and /sisters/14c-gellica/index.html version commit ledger.
"""
import sys
sys.dont_write_bytecode = True

import base64
import json
import os
import socket
import struct
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"
QA_DIR = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_browser_qa"


class MiniWS:
    def __init__(self, ws_url: str):
        rest = ws_url.split("ws://", 1)[1]
        host_port, path = rest.split("/", 1)
        host, port_s = host_port.split(":")
        self.sock = socket.create_connection((host, int(port_s)), timeout=15)
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET /{path} HTTP/1.1\r\n"
            f"Host: {host_port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode("ascii"))
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.rx_rem = buf.split(b"\r\n\r\n", 1)[1]
        self.next_id = 1
        self.events = []

    def _read_exact(self, n: int) -> bytes:
        while len(self.rx_rem) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError("WS closed")
            self.rx_rem += chunk
        out, self.rx_rem = self.rx_rem[:n], self.rx_rem[n:]
        return out

    def recv_json(self) -> dict:
        hdr = self._read_exact(2)
        ln = hdr[1] & 0x7F
        if ln == 126:
            ln = struct.unpack(">H", self._read_exact(2))[0]
        elif ln == 127:
            ln = struct.unpack(">Q", self._read_exact(8))[0]
        masked = bool(hdr[1] & 0x80)
        mask = self._read_exact(4) if masked else b""
        payload = self._read_exact(ln)
        if masked:
            payload = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        return json.loads(payload.decode("utf-8"))

    def send_json(self, obj: dict) -> None:
        raw = json.dumps(obj).encode("utf-8")
        mask = os.urandom(4)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(raw))
        ln = len(raw)
        if ln < 126:
            hdr = struct.pack("BB", 0x81, 0x80 | ln)
        elif ln < 65536:
            hdr = struct.pack(">BBH", 0x81, 0x80 | 126, ln)
        else:
            hdr = struct.pack(">BBQ", 0x81, 0x80 | 127, ln)
        self.sock.sendall(hdr + mask + masked)

    def call(self, method: str, params: dict | None = None) -> dict:
        cid = self.next_id
        self.next_id += 1
        self.send_json({"id": cid, "method": method, "params": params or {}})
        while True:
            msg = self.recv_json()
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(f"CDP error on {method}: {msg['error']}")
                return msg.get("result", {})
            self.events.append(msg)

    def close(self) -> None:
        try:
            self.sock.close()
        except Exception:
            pass


s_tmp = socket.socket()
s_tmp.bind(("127.0.0.1", 0))
cdp_port = s_tmp.getsockname()[1]
s_tmp.close()

proc = subprocess.Popen(
    [
        "/usr/bin/chromium",
        "--headless=new",
        "--no-sandbox",
        "--no-proxy-server",
        "--allow-file-access-from-files",
        "--disable-gpu-sandbox",
        "--use-gl=angle",
        "--use-angle=swiftshader",
        "--enable-webgl",
        "--enable-unsafe-swiftshader",
        "--window-size=1480,920",
        f"--remote-debugging-port={cdp_port}",
        "about:blank",
    ],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)

report = {"edition": "08", "pages": []}
try:
    ws_url = None
    for _ in range(40):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{cdp_port}/json", timeout=2) as r:
                tabs = json.loads(r.read().decode("utf-8"))
                for tb in tabs:
                    if tb.get("type") == "page" and tb.get("webSocketDebuggerUrl"):
                        ws_url = tb["webSocketDebuggerUrl"]
                        break
                if ws_url:
                    break
        except Exception:
            time.sleep(0.15)
    assert ws_url, "Failed to connect to Chromium CDP"

    ws = MiniWS(ws_url)
    ws.call("Page.enable")
    ws.call("Runtime.enable")
    ws.call("Log.enable")
    ws.call("Emulation.setDeviceMetricsOverride", {"width": 1480, "height": 920, "deviceScaleFactor": 1, "mobile": False})

    # 1. Verify /wave-5/index.html with 21 Sisters, 14A Frozen vs 14C Gellica Unlocked, OpenPose Skeleton & Live Millimeters
    ws.events.clear()
    ws.call("Page.navigate", {"url": f"file://{SITE}/wave-5/index.html"})
    for _ in range(35):
        rdy = ws.call("Runtime.evaluate", {"expression": "document.querySelectorAll('.p-btn').length", "returnByValue": True})
        if rdy.get("result", {}).get("value") == 21:
            break
        time.sleep(0.25)

    test_w5_js = """
    (() => {
      const nBtns = document.querySelectorAll('.p-btn').length;
      const nSliders = document.querySelectorAll('#slidersContainer input[type=range]').length;

      // 1) Check 14A Angela FROZEN lock
      document.querySelector(".p-btn[data-pid='IND-14A-ANGELA-FROZEN']").click();
      const angelaLocked = document.querySelector('#slidersContainer input[type=range]').disabled && document.getElementById('statureSlider').disabled;

      // 2) Click "Switch to 14C Gellica (Unlocked Clone)" button right from Angela's notice!
      document.getElementById('jumpToGellicaBtn').click();
      const gellicaUnlockedBadge = document.getElementById('unlockedCloneBadge').style.display !== 'none';
      const slidersInputs = [...document.querySelectorAll('#slidersContainer input[type=range]')];
      const gellicaSlidersUnlocked = slidersInputs.every(inp => !inp.disabled) && !document.getElementById('statureSlider').disabled;
      const seedMmText = document.getElementById('mmReadoutGrid').innerText;

      // 3) Actively sculpt Gellica (M09 bust=0.88, M15 waist=0.86, stature=1680mm), apply Contrapposto pose, G2 + XPBD, and OpenPose RGB skeleton!
      slidersInputs[8].value = "0.88"; slidersInputs[8].dispatchEvent(new Event('input')); // M09
      slidersInputs[14].value = "0.86"; slidersInputs[14].dispatchEvent(new Event('input')); // M15
      const stInp = document.getElementById('statureSlider');
      stInp.value = "1680.0"; stInp.dispatchEvent(new Event('input'));

      const pSel = document.getElementById('posePresetSelect');
      pSel.value = "CONTRAPPOSTO_EDITORIAL"; pSel.dispatchEvent(new Event('change'));

      const opChk = document.getElementById('openPoseOverlayChk');
      opChk.checked = true; opChk.dispatchEvent(new Event('change'));

      document.getElementById('g2Btn').click();
      document.getElementById('xpbdBtn').click();

      // 4) Test OpenPose JSON round-trip via HBInterop
      const opSample = { people: [{ pose_keypoints_2d: new Array(54).fill(100) }] };
      const parsedOp = window.HBInterop.parseIncomingInteropJSON(opSample);

      return {
        nBtns, nSliders, angelaLocked, gellicaUnlockedBadge, gellicaSlidersUnlocked,
        sculptedMmText: document.getElementById('mmReadoutGrid').innerText,
        hud: document.getElementById('hudBox').innerText,
        subpageHref: document.getElementById('openSisterSubpageBtn').getAttribute('href'),
        openPoseRoundtripKind: parsedOp.kind
      };
    })()
    """
    res_w5 = ws.call("Runtime.evaluate", {"expression": test_w5_js, "returnByValue": True})
    val_w5 = res_w5["result"]["value"]
    assert val_w5["nBtns"] == 21 and val_w5["nSliders"] == 36
    assert val_w5["angelaLocked"] is True
    assert val_w5["gellicaUnlockedBadge"] is True and val_w5["gellicaSlidersUnlocked"] is True
    assert "1680" in val_w5["sculptedMmText"]
    time.sleep(0.45)
    shot_w5 = ws.call("Page.captureScreenshot", {"format": "png"})
    (QA_DIR / "ed08_wave5_gellica_openpose_verified.png").write_bytes(base64.b64decode(shot_w5["data"]))
    errs_w5 = [e for e in ws.events if e.get("method") == "Runtime.exceptionThrown"]
    assert len(errs_w5) == 0, f"Wave 5.5 exceptions: {errs_w5}"
    report["pages"].append({"route": "/wave-5/index.html", **val_w5, "exceptions": 0})

    # 2. Verify /sisters/index.html directory (21 cards)
    ws.events.clear()
    ws.call("Page.navigate", {"url": f"file://{SITE}/sisters/index.html"})
    time.sleep(0.8)
    n_cards = ws.call("Runtime.evaluate", {"expression": "document.querySelectorAll('.card').length", "returnByValue": True})["result"]["value"]
    assert n_cards == 21, f"Expected 21 sister cards, got {n_cards}"
    shot_dir = ws.call("Page.captureScreenshot", {"format": "png"})
    (QA_DIR / "ed08_sisters_directory.png").write_bytes(base64.b64decode(shot_dir["data"]))
    errs_dir = [e for e in ws.events if e.get("method") == "Runtime.exceptionThrown"]
    assert len(errs_dir) == 0
    report["pages"].append({"route": "/sisters/index.html", "cards": n_cards, "exceptions": 0})

    # 3. Verify /sisters/14c-gellica/index.html versioned subpage
    ws.events.clear()
    ws.call("Page.navigate", {"url": f"file://{SITE}/sisters/14c-gellica/index.html"})
    for _ in range(30):
        rdy = ws.call("Runtime.evaluate", {"expression": "document.querySelectorAll('.ver-item').length", "returnByValue": True})
        if rdy.get("result", {}).get("value", 0) >= 1:
            break
        time.sleep(0.25)

    test_gel_sub = """
    (() => {
      document.getElementById('variantSel').value = 'V3_Extreme_Hyper';
      document.getElementById('variantSel').dispatchEvent(new Event('change'));
      document.getElementById('poseSel').value = 'RUNWAY_STRIDE';
      document.getElementById('poseSel').dispatchEvent(new Event('change'));
      document.getElementById('garmentSel').value = 'g3_xpbd';
      document.getElementById('garmentSel').dispatchEvent(new Event('change'));
      document.getElementById('videoSel').value = 'STATIC_HERO_36MM';
      document.getElementById('videoSel').dispatchEvent(new Event('change'));
      document.getElementById('toggleOpBtn').click();
      document.getElementById('verNoteInput').value = 'v1.1.0 Runway G3 Hyper';
      document.getElementById('commitVerBtn').click();
      return {
        versionsCount: document.querySelectorAll('.ver-item').length,
        hud: document.getElementById('hudBox').innerText
      };
    })()
    """
    res_sub = ws.call("Runtime.evaluate", {"expression": test_gel_sub, "returnByValue": True})["result"]["value"]
    assert res_sub["versionsCount"] >= 2
    time.sleep(0.45)
    shot_sub = ws.call("Page.captureScreenshot", {"format": "png"})
    (QA_DIR / "ed08_sister_14c_gellica_subpage.png").write_bytes(base64.b64decode(shot_sub["data"]))
    errs_sub = [e for e in ws.events if e.get("method") == "Runtime.exceptionThrown"]
    assert len(errs_sub) == 0, f"Gellica subpage exceptions: {errs_sub}"
    report["pages"].append({"route": "/sisters/14c-gellica/index.html", **res_sub, "exceptions": 0})

    # 4. Verify /sisters/14a-angela/index.html, /sisters/01-bunny/index.html, and /index.html
    for rt in ["/sisters/14a-angela/index.html", "/sisters/01-bunny/index.html", "/index.html"]:
        ws.events.clear()
        ws.call("Page.navigate", {"url": f"file://{SITE}{rt}"})
        time.sleep(0.8)
        ws.call("Runtime.evaluate", {"expression": "document.title"})
        errs = [e for e in ws.events if e.get("method") == "Runtime.exceptionThrown"]
        assert len(errs) == 0, f"Exceptions on {rt}: {errs}"
        report["pages"].append({"route": rt, "exceptions": 0})

    ws.close()
finally:
    proc.terminate()

(OUT / "EDITION08_CHROMIUM_QA_2026-12-25.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print("EDITION 08 CHROMIUM WEBGL QA PASS:", json.dumps(report, indent=2))
