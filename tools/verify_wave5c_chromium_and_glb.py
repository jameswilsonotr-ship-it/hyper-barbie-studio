#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True

import base64
import hashlib
import http.server
import json
import os
import socket
import socketserver
import struct
import subprocess
import threading
import time
import urllib.request
from pathlib import Path
import numpy as np

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"
QA_DIR = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_browser_qa"


def validate_glb_file(p: Path, expected_bones: int, expected_morphs: int) -> dict:
    raw = p.read_bytes()
    magic, ver, total_len = struct.unpack_from("<III", raw, 0)
    assert magic == 0x46546C67 and ver == 2 and total_len == len(raw)
    j_len, j_type = struct.unpack_from("<II", raw, 12)
    assert j_type == 0x4E4F534A and j_len % 4 == 0
    gltf = json.loads(raw[20:20 + j_len].decode("utf-8"))
    b_off = 20 + j_len
    b_len, b_type = struct.unpack_from("<II", raw, b_off)
    assert b_type == 0x004E4942
    bin_buf = raw[b_off + 8:b_off + 8 + b_len]
    assert len(bin_buf) == gltf["buffers"][0]["byteLength"]
    for idx, bv in enumerate(gltf["bufferViews"]):
        assert bv["byteOffset"] % 4 == 0 and bv["byteOffset"] + bv["byteLength"] <= len(bin_buf)
    assert len(gltf["skins"][0]["joints"]) == expected_bones
    targets = gltf["meshes"][0]["primitives"][0]["targets"]
    tnames = gltf["meshes"][0]["extras"]["targetNames"]
    assert len(targets) == expected_morphs and len(tnames) == expected_morphs
    for t in targets:
        acc = gltf["accessors"][t["POSITION"]]
        sp = acc["sparse"]
        ibv = gltf["bufferViews"][sp["indices"]["bufferView"]]
        idxs = np.frombuffer(bin_buf, dtype=np.uint16, count=sp["count"], offset=ibv["byteOffset"])
        assert sp["count"] > 0 and np.all(idxs[:-1] < idxs[1:]) and int(idxs[-1]) < acc["count"]
    return {"file": p.name, "bytes": len(raw), "bones": expected_bones, "morphs": expected_morphs, "valid": True}


class MiniWS:
    """Minimal RFC 6455 localhost WebSocket client for Chromium CDP."""
    def __init__(self, ws_url: str):
        # ws://127.0.0.1:PORT/devtools/page/...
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


glb_checks = [
    validate_glb_file(OUT / "mpfb2_hm08_36morph_53bone.glb", 53, 36),
    validate_glb_file(OUT / "mpfb2_hm08_36morph_55bone_vrm.glb", 55, 36),
    validate_glb_file(OUT / "hm08_intimate_overlay_def_m35.glb", 55, 24),
]

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE), **kwargs)
    def log_message(self, format, *args):
        pass

httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
http_port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()

# Find free port for CDP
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
        "--window-size=1440,900",
        f"--remote-debugging-port={cdp_port}",
        "about:blank",
    ],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)

qa_report = {"glb_checks": glb_checks, "pages": []}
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
    ws.call("Emulation.setDeviceMetricsOverride", {"width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False})

    # 1. Navigate to /wave-5/index.html and run interactive state checks
    ws.events.clear()
    ws.call("Page.navigate", {"url": f"file://{SITE}/wave-5/index.html"})
    for _ in range(30):
        rdy = ws.call("Runtime.evaluate", {"expression": "document.querySelectorAll('.p-btn').length", "returnByValue": True})
        if rdy.get("result", {}).get("value") == 20: break
        time.sleep(0.25)

    eval_js = """
    (() => {
      const rosterBtns = document.querySelectorAll('.p-btn').length;
      const sliders = document.querySelectorAll('#slidersContainer input[type=range]').length;
      // Test 14A Angela FROZEN lock
      document.querySelector(".p-btn[data-pid='IND-14A-ANGELA-FROZEN']").click();
      const angelaFrozenBadge = document.getElementById('frozenBadge').style.display !== 'none';
      const angelaSliderDisabled = document.querySelector('#slidersContainer input[type=range]').disabled;
      const angelaHud = document.getElementById('hudBox').innerText;

      // Test 02 Olivia Dual-Context + 55-Bone VRM Rig + G3 Corset + XPBD Drape + Landmark Piercing Anchors
      document.querySelector(".p-btn[data-pid='IND-02-OLIVIA']").click();
      document.getElementById('oliviaClothedChk').checked = true;
      document.getElementById('oliviaClothedChk').dispatchEvent(new Event('change'));
      document.querySelector("button[data-rig='55']").click();
      document.getElementById('g3Btn').click();
      document.getElementById('xpbdBtn').click();
      document.getElementById('piercingMarkersChk').checked = true;
      document.getElementById('piercingMarkersChk').dispatchEvent(new Event('change'));

      return {
        rosterBtns, sliders, angelaFrozenBadge, angelaSliderDisabled, angelaHud,
        oliviaHud: document.getElementById('hudBox').innerText,
        garmentStatus: document.getElementById('garmentStatus').innerText
      };
    })()
    """
    res_eval = ws.call("Runtime.evaluate", {"expression": eval_js, "returnByValue": True})
    if "value" not in res_eval.get("result", {}):
        diag = ws.call("Runtime.evaluate", {"expression": "JSON.stringify({href: location.href, three: typeof window.THREE, pack: typeof window.HM08_PACK, hb07: typeof window.HB07, pbtns: document.querySelectorAll('.p-btn').length, pids: [...document.querySelectorAll('.p-btn')].map(x=>x.dataset.pid)})", "returnByValue": True})
        print("DIAG:", diag, "EVAL_ERR:", res_eval, "EVENTS:", [e for e in ws.events if e.get("method") in ("Runtime.exceptionThrown", "Runtime.consoleAPICalled", "Log.entryAdded")]); raise SystemExit(1)
    val = res_eval["result"]["value"]
    assert val["rosterBtns"] == 20 and val["sliders"] == 36
    assert val["angelaFrozenBadge"] and val["angelaSliderDisabled"]
    time.sleep(0.4)

    shot = ws.call("Page.captureScreenshot", {"format": "png"})
    (QA_DIR / "wave5_studio_verified.png").write_bytes(base64.b64decode(shot["data"]))

    errs_w5 = [e for e in ws.events if e.get("method") == "Runtime.exceptionThrown"]
    qa_report["pages"].append({"route": "/wave-5/index.html", **val, "exceptions": len(errs_w5)})

    # 2. Verify /index.html & /coven-switcher/index.html have 0 exceptions
    for route in ["/index.html", "/coven-switcher/index.html"]:
        ws.events.clear()
        ws.call("Page.navigate", {"url": f"file://{SITE}{route}"})
        time.sleep(1.0)
        ws.call("Runtime.evaluate", {"expression": "1+1"})
        errs = [e for e in ws.events if e.get("method") == "Runtime.exceptionThrown"]
        assert len(errs) == 0, f"Exceptions on {route}: {errs}"
        qa_report["pages"].append({"route": route, "exceptions": 0})

    ws.close()
finally:
    proc.terminate()
    httpd.shutdown()

(OUT / "WAVE5C_CHROMIUM_AND_GLB_QA_2026-12-24.json").write_text(json.dumps(qa_report, indent=2), encoding="utf-8")
print("WAVE 5C CHROMIUM & GLB QA PASS:", json.dumps(qa_report, indent=2))
